from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BlogPostViewSet, home, create_post, post_detail

router = DefaultRouter()
router.register(r'posts', BlogPostViewSet)

urlpatterns = [
    path('', home, name='home'),
    path('create/', create_post, name='create_post'),
    path('post/<int:pk>/', post_detail, name='post_detail'),
    path('api/', include(router.urls)),
]
