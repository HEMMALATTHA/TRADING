from django.contrib import admin

# Register your models here.
from .models import MissionImage
from .models import StockSection
from .models import StockImage
from .models import MutualFundSection
from .models import MutualFundImage
from .models import PersonalSection
from .models import PersonalImage
from .models import PartnerBanner
from .models import HomeGallery
from django.utils.html import format_html


@admin.register(MissionImage)
class MissionImageAdmin(admin.ModelAdmin):
    list_display = ['id', 'image']
@admin.register(StockSection)
class StockSectionAdmin(admin.ModelAdmin):
    list_display = ("id", "main_image")
# Register StockImage
@admin.register(StockImage)
class StockImageAdmin(admin.ModelAdmin):
    list_display = ("id", "image")

@admin.register(MutualFundSection)
class MutualFundSectionAdmin(admin.ModelAdmin):
    list_display = ("id", "main_image")

@admin.register(MutualFundImage)
class MutualFundImageAdmin(admin.ModelAdmin):
    list_display = ("id", "image")
@admin.register(PersonalSection)
class PersonalSectionAdmin(admin.ModelAdmin):
    list_display = ("id", "main_image")

@admin.register(PersonalImage)
class PersonalImageAdmin(admin.ModelAdmin):
    list_display = ("id", "image")

@admin.register(PartnerBanner)
class PartnerBannerAdmin(admin.ModelAdmin):
    list_display = ("id", "image")

@admin.register(HomeGallery)
class HomeGalleryAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "image_tag", "uploaded_at")
    list_display_links = ("id", "title")
    search_fields = ("title",)
    list_filter = ("uploaded_at",)

    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width:80px; height:80px; border-radius:10px;" />', obj.image.url)
        return "No Image"
    image_tag.short_description = "Preview"

