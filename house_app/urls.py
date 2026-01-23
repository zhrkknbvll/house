from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PropertyViewSet, ReviewViewSet, UserProfileViewSet

router = DefaultRouter()
router.register(r'properties', PropertyViewSet, basename='property')
router.register(r'reviews', ReviewViewSet, basename='review')
router.register(r'users', UserProfileViewSet, basename='user')

urlpatterns = [
    path('', include(router.urls)),
]