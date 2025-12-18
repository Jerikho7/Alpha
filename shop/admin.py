from django.contrib import admin

from shop.models import Category, SubCategory

@admin.register(Category)
class UserAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    ordering = ("name",)

@admin.register(SubCategory)
class UserAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "category")
    list_filter = ("category",)
    ordering = ("name",)
