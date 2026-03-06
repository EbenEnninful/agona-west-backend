from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'settings', views.SiteSettingViewSet)
router.register(r'leadership', views.LeadershipViewSet)
router.register(r'departments', views.DepartmentViewSet)
router.register(r'services', views.ServiceViewSet)
router.register(r'projects', views.ProjectViewSet)
router.register(r'news', views.NewsArticleViewSet)
router.register(r'notices', views.PublicNoticeViewSet)
router.register(r'documents', views.DocumentViewSet)
router.register(r'gallery', views.GalleryImageViewSet)

urlpatterns = [
    path('', include(router.urls)),
]