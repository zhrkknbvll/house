from django.contrib.auth import authenticate
from rest_framework import serializers
from .models import UserProfile, Property, PropertyImage, Review, Favorite
from django.db.models import Avg
from rest_framework_simplejwt.tokens import RefreshToken


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email','first_name', 'last_name', )
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'role', 'phone_number']

class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = ['id', 'image']

class ReviewSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username')

    class Meta:
        model = Review
        fields = ['id', 'author', 'stars', 'comment', 'created_date']

class PropertyListSerializer(serializers.ModelSerializer):
    main_image = serializers.SerializerMethodField()
    average_rating = serializers.SerializerMethodField()

    class Meta:
        model = Property
        fields = [
            'id', 'title', 'property_type', 'price',
            'city', 'address', 'rooms', 'area',
            'main_image', 'average_rating'
        ]

    def get_main_image(self, obj):
        first_image = obj.images.first() # Берем через related_name='images'
        if first_image:
            return first_image.image.url
        return None

    def get_average_rating(self, obj):
        return obj.reviews.aggregate(Avg('stars'))['stars__avg'] or 0

class PropertyDetailSerializer(serializers.ModelSerializer):
    images = PropertyImageSerializer(many=True, read_only=True)
    seller = UserProfileSerializer(read_only=True)
    reviews = ReviewSerializer(many=True, read_only=True)
    average_rating = serializers.SerializerMethodField()

    class Meta:
        model = Property
        fields = [
            'id', 'seller', 'title', 'description', 'property_type',
            'price', 'area', 'rooms', 'floor', 'total_floors',
            'region', 'city', 'address', 'condition', 'has_documents',
            'created_date', 'images', 'reviews', 'average_rating'
        ]

    def get_average_rating(self, obj):
        return obj.reviews.aggregate(Avg('stars'))['stars__avg'] or 0

class FavoriteSerializer(serializers.ModelSerializer):
    property_details = PropertyListSerializer(source='property', read_only=True)

    class Meta:
        model = Favorite
        fields = ['id', 'user', 'property', 'property_details']