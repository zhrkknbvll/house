from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PropertyViewSet, ReviewViewSet, UserProfileViewSet, FavoriteViewSet

router = DefaultRouter()
router.register(r'properties', PropertyViewSet, basename='property')
router.register(r'reviews', ReviewViewSet, basename='review')
router.register(r'users', UserProfileViewSet, basename='user')
router.register(r'favorites', FavoriteViewSet, basename='favorite')

urlpatterns = [
    path('', include(router.urls)),
]