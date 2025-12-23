from django.contrib.gis.db import models

class PointOfInterest(models.Model):
    """
    Model to store Points of Interest (POI), 
    which can be points, lines or polygons.
    """
    name = models.CharField(max_length=100, help_text="Name of the area of interest")
    description = models.TextField(blank=True, help_text="Description of the place")

    # Field to practice QGIS concept (area calculation)
    area_calc = models.FloatField(
        null=True, blank=True, 
        help_text="Calculated area (only for Polygons)"
    )

    # Geometry field (Vector Concept)
    # GeometryField allows storing any type of geometry (Point, LineString, Polygon).
    geom = models.GeometryField(srid=4326) 

    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        # Check if geometry exists and is a Polygon
        if self.geom and self.geom.geom_type == 'Polygon':
            self.area_calc = self.geom.area
            print(f"DEBUG (Model Save): Calculated and assigned area: {self.area_calc}")
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = "Point of Interest"
        verbose_name_plural = "Points of Interest"