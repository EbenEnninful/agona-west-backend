from rest_framework import viewsets
from .models import SiteSetting, Leadership, Department, Service, Project, NewsArticle, PublicNotice, Document, GalleryImage
from .serializers import (
    SiteSettingSerializer, LeadershipSerializer, DepartmentSerializer, 
    ServiceSerializer, ProjectSerializer, NewsArticleSerializer, 
    PublicNoticeSerializer, DocumentSerializer, GalleryImageSerializer
)

class SiteSettingViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SiteSetting.objects.all()
    serializer_class = SiteSettingSerializer

class LeadershipViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Leadership.objects.all().order_by('order')
    serializer_class = LeadershipSerializer

class DepartmentViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    lookup_field = 'slug'

class ServiceViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    lookup_field = 'slug'

class ProjectViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    lookup_field = 'slug'

class NewsArticleViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = NewsArticle.objects.all()
    serializer_class = NewsArticleSerializer
    lookup_field = 'slug'

class PublicNoticeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = PublicNotice.objects.all()
    serializer_class = PublicNoticeSerializer

class DocumentViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer

class GalleryImageViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = GalleryImage.objects.all()
    serializer_class = GalleryImageSerializer