from django.urls import path
from .views import VideoInfoAPIView, DownloadAPIView

urlpatterns = [
    path('info/', VideoInfoAPIView.as_view(), name='video-info'),
    path('download/', DownloadAPIView.as_view(), name='video-download'),
]
