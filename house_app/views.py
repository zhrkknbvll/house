from rest_framework import viewsets, filters, status
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import UserProfile, Property, Review, Favorite
from .serializers import (
    UserProfileSerializer, PropertyListSerializer,
    PropertyDetailSerializer, ReviewSerializer, FavoriteSerializer
)
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated
from .permissions import IsOwnerOrReadOnly,IsReviewAuthor

class PropertyPagination(PageNumberPagination):
    page_size = 9
    page_size_query_param = 'page_size'
    max_page_size = 100


class PropertyViewSet(viewsets.ModelViewSet):
    queryset = Property.objects.all().select_related('seller').prefetch_related('images', 'reviews')
    pagination_class = PropertyPagination
    permission_classes = [IsOwnerOrReadOnly]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['property_type', 'city', 'rooms', 'has_documents']  # Фильтрация
    search_fields = ['title', 'address', 'description']  # Поиск
    ordering_fields = ['price', 'created_date']  # Сортировка

    def get_serializer_class(self):
        if self.action == 'list':
            return PropertyListSerializer
        return PropertyDetailSerializer

    def perform_create(self, serializer):
        serializer.save(seller=self.request.user)


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [IsReviewAuthor]


    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer

class FavoriteViewSet(viewsets.ModelViewSet):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializer
    permission_classes = [IsAuthenticated]


    def get_queryset(self):
        return Favorite.objects.filter(user=self.request.user)