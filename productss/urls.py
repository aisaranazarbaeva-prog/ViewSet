from django.urls import path, include
from rest_framework.routers import DefaultRouter
from prod.views import CategoryViewSet, ProductViewSet

router = DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'productss', ProductViewSet)

urlpatterns = [
    path('', include(router.urls)),
]