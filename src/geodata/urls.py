from django.urls import path
from .views import POIList, POIProximityList, FileUploadView

urlpatterns = [
    path('pois/', POIList.as_view(), name='poi-list'),
    path('pois/proximity/', POIProximityList.as_view(), name='poi-proximity-list'),
    path('pois/upload/', FileUploadView.as_view(), name='poi-upload'),
]