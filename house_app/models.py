from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField



class UserProfile(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Администратор'),
        ('seller', 'Продавец'),
        ('buyer', 'Покупатель'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='buyer')
    phone_number = PhoneNumberField(null=True, blank=True)
    preferred_language = models.CharField(
        max_length=5,
        choices=[('ru', 'Русский'), ('en', 'English'), ('ky', 'Кыргызча')],
        default='ru'
    )

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"



class Property(models.Model):
    TYPES = (
        ('apartment', 'Квартира'),
        ('house', 'Дом'),
        ('lot', 'Участок'),
        ('commercial', 'Коммерческая'),
    )

    seller = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='properties')

    # Поля для перевода (title/description)
    title = models.CharField(max_length=200)
    description = models.TextField()

    property_type = models.CharField(max_length=20, choices=TYPES)
    price = models.PositiveIntegerField()
    area = models.DecimalField(max_digits=10, decimal_places=2)  # Площадь
    rooms = models.PositiveSmallIntegerField(null=True, blank=True)
    floor = models.IntegerField(null=True, blank=True)
    total_floors = models.IntegerField(null=True, blank=True)

    # География
    region = models.CharField(max_length=100)  # Например: Чуйская обл.
    city = models.CharField(max_length=100)
    address = models.CharField(max_length=255)

    condition = models.CharField(max_length=100, null=True, blank=True)
    has_documents = models.BooleanField(default=True, verbose_name="Юридические документы")

    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.price} $)"



class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='property_photos/')

    def __str__(self):
        return f"Фото для {self.property.title}"



class Review(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='reviews')
    author = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='left_reviews')
    stars = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Отзыв от {self.author.username} на {self.property.title}"



class Favorite(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='favorites')
    property = models.ForeignKey(Property, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('user', 'property')