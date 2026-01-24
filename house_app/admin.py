from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import UserProfile, Property, PropertyImage, Review, Favorite



class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 3
    fields = ['image']



@admin.register(Property)
class PropertyAdmin(TranslationAdmin):
    inlines = [PropertyImageInline]

    list_display = ('title', 'property_type', 'price', 'city', 'seller')
    list_filter = ('property_type', 'city', 'rooms')
    search_fields = ('title', 'address')

    class Media:
        js = (
            'https://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'https://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'all': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('username', 'role', 'phone_number')


admin.site.register(Review)
admin.site.register(Favorite)