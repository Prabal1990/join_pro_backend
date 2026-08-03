from rest_framework.routers import DefaultRouter

from .api_views import PostViewSet, UserViewSet

router = DefaultRouter()
router.register("users", UserViewSet, basename="user")
router.register("posts", PostViewSet, basename="post")

urlpatterns = router.urls
