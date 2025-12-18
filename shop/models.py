from django.db import models

class Category(models.Model):
    """
    Категория
    """
    name = models.CharField(max_length=50, verbose_name="Name")
    slug = models.SlugField(
        max_length=200,
        unique=True,
        blank=True,
        verbose_name="Slug"
    )
    image = models.ImageField(upload_to="categories/", blank=True, verbose_name="Image")

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name

class SubCategory(models.Model):
    """
    Подкатегория
    """
    name = models.CharField(max_length=50, verbose_name="Name")
    slug = models.SlugField(
        max_length=200,
        unique=True,
        blank=True,
        verbose_name="Slug"
    )
    image = models.ImageField(upload_to="subcategories/", blank=True, verbose_name="Image")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="subcategories")

    class Meta:
        verbose_name = "Подкатегория"
        verbose_name_plural = "Подкатегории"

    def __str__(self):
        return self.name
