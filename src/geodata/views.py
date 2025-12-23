from .models import PointOfInterest
from .serializers import POISerializer
from django.contrib.gis.measure import D  
from django.contrib.gis.geos import Point
from django.contrib.gis.db.models.functions import Transform
from django.contrib.gis.utils import LayerMapping
from django.contrib.gis.gdal import DataSource
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework import viewsets
from rest_framework import generics
from rest_framework.decorators import action


class POIList(generics.ListCreateAPIView):

    queryset = PointOfInterest.objects.all()
    serializer_class = POISerializer
    
    # Optional: To simulate the Geo-Python/QGIS concept when creating a POI
    def perform_create(self, serializer):
        """
        Executes calculations before saving the POI.
        """
        instance = serializer.save()
        print(f"DEBUG: POI '{instance.name}' created. Calculated area: {instance.area_calc}")


class POIProximityList(generics.ListAPIView):
    """
    View that filters POIs within a given radius from a coordinate (lat/lng).
    Uses PostGIS ST_DWithin function.
    """
    serializer_class = POISerializer

    def get_queryset(self):
        try:
            lat = self.request.query_params.get('lat', None)
            lng = self.request.query_params.get('lng', None)
            # Radius in meters (default: 1000 meters = 1 km)
            radius_m = int(self.request.query_params.get('radius', 1000))

            if not lat or not lng:
                return PointOfInterest.objects.none()

            # Create the Origin Point
            # We create a GEOS Point object from the URL parameters.
            # Note: PostGIS assumes (lng, lat) for Point.
            pnt = Point(float(lng), float(lat), srid=4326)
            transformed_pnt = pnt.transform(3857, clone=True)

            # PostGIS Concept: Execute Spatial Query (DWithin)
            # .filter() with DWithin finds all POIs whose geometry (geom) 
            # is within a distance (D) from the point (pnt).
            queryset = PointOfInterest.objects.alias(
                geom_3857=Transform('geom', 3857)
            ).filter(
                # Now we filter using the temporary transformed 'geom_3857' field
                geom_3857__dwithin=(transformed_pnt, D(m=radius_m))
            )
            
            print(f"DEBUG: Searching for POIs near ({lat}, {lng}) within {radius_m}m. Found: {queryset.count()}")
            
            return queryset

        except ValueError:
            return PointOfInterest.objects.none()
        except Exception as e:
            print(f"Error in proximity query: {e}")
            return PointOfInterest.objects.none()


class FileUploadView(APIView):
    """
    Allows uploading a GeoJSON file and mapping its features to the PointOfInterest model.
    """
    def post(self, request, *args, **kwargs):
        if 'file' not in request.FILES:
            return Response({"error": "File 'file' not found."}, status=status.HTTP_400_BAD_REQUEST)

        uploaded_file = request.FILES['file']

        # 1. Temporarily save the file
        # It's necessary to save the file to disk so GeoDjango can read it
        import tempfile
        import os

        with tempfile.NamedTemporaryFile(suffix=os.path.splitext(uploaded_file.name)[1], delete=False) as tmp:
            tmp.write(uploaded_file.read())
            temp_path = tmp.name

        try:
            # 2. Load data source (GeoJSON, Shapefile, etc.)
            data_source = DataSource(temp_path)
            layer = data_source[0] # Always use the first layer

            # 3. Define field mapping (GeoJSON Property -> Model Field)
            # POI_MAPPING = {model_field: geojson_property_name}
            mapping = {
                'geom': 'geometry', # The geometric field
                'name': 'name',   # Assumes GeoJSON has a 'name' property
                'description': 'description', # Assumes GeoJSON has a 'description' property
            }

            # 4. Execute mapping and import
            lm = LayerMapping(
                PointOfInterest,                    # Our target model
                temp_path,              # Uploaded file path
                mapping,                # Field mapping
                transform=True,         # Transform SRID if necessary
                encoding='utf-8',
                unique='name'         # Avoid duplicates by name (optional)
            )

            lm.save(strict=True, verbose=True)

            return Response({
                "success": f"File {uploaded_file.name} imported. {layer.num_feat} features processed."
            }, status=status.HTTP_201_CREATED)

        except Exception as e:
            return Response({"error": f"Error processing file: {e}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        finally:
            # 5. Clean up: Delete temporary file
            os.unlink(temp_path)


class POIAnalysisViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for spatial analysis operations (Read-Only).
    """
    queryset = PointOfInterest.objects.all()
    serializer_class = POISerializer

    @action(detail=True, methods=['get'])
    def count_within(self, request, pk=None):
        """
        Calculates how many POIs are fully contained within the Polygon POI with ID=pk.
        Uses the geom__within lookup (PostGIS ST_Within).
        """
        try:
            # 1. Get the reference Polygon (Container)
            container_poi = self.get_object() 
            
            # Check if the feature is suitable for containment analysis
            if container_poi.geom.geom_type not in ['Polygon', 'MultiPolygon']:
                return Response(
                    {"error": "The reference POI must be a Polygon for containment analysis."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # 2. Spatial Join Query (ST_Within)
            # We filter all other POIs (excluding the container itself) 
            # whose geometry is entirely contained within the container's geometry.
            
            # geom__within is the GeoDjango lookup for ST_Within(A, B)
            count = PointOfInterest.objects.exclude(pk=pk).filter(
                geom__within=container_poi.geom
            ).count()
            
            return Response({
                "container_id": pk,
                "container_name": container_poi.nombre,
                "contained_features_count": count
            })

        except PointOfInterest.DoesNotExist:
            return Response({"error": "POI not found."}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            # Catch unexpected errors during the query
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)