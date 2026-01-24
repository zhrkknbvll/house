from django.urls import path, include
from rest_framework.routers import  SimpleRouter
from .views import (PropertyViewSet, ReviewViewSet, UserProfileViewSet, FavoriteViewSet,RegisterView,LoginView,LogoutView)

router = SimpleRouter()
router.register(r'properties', PropertyViewSet, basename='property')
router.register(r'reviews', ReviewViewSet, basename='review')
router.register(r'users', UserProfileViewSet, basename='user')
router.register(r'favorites', FavoriteViewSet, basename='favorite')

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]