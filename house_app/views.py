from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Property, Review, UserProfile
from .serializers import (
    PropertyListSerializer, PropertyDetailSerializer,
    ReviewSerializer, UserProfileSerializer
)


class PropertyViewSet(viewsets.ModelViewSet):
    queryset = Property.objects.all()
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['property_type', 'city', 'rooms', 'price']  
    search_fields = ['title', 'address', 'description']  
    ordering_fields = ['price', 'created_date']  

    def get_serializer_class(self):
        if self.action == 'list':
            return PropertyListSerializer
        return PropertyDetailSerializer


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer


class UserProfileViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer