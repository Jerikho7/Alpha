from rest_framework.routers import DefaultRouter

from .apps import ShopConfig
from .views import CategoryListViewSet, SubCategoryListViewSet

app_name = ShopConfig.name

router = DefaultRouter()
router.register(r"categories", CategoryListViewSet, basename="categories")
router.register(r"subcategories", SubCategoryListViewSet, basename="subcategories")

urlpatterns = [] + router.urls
