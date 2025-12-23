from rest_framework_gis.serializers import GeoFeatureModelSerializer
from .models import PointOfInterest

class POISerializer(GeoFeatureModelSerializer):
    """
    Serializer that transforms the POI into a GeoJSON Feature.
    """
    class Meta:
        # GeoJSON Concept: 
        # GeoFeatureModelSerializer ensures that the geometry (geom) 
        # is placed in the "geometry" block and other fields in "properties".

        model = PointOfInterest
        geo_field = "geom" # Geometry field
        
        # Fields that will go inside "properties" in the GeoJSON
        fields = ('id', 'name', 'description', 'area_calc')