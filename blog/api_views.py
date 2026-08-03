import logging

from django.http import JsonResponse
from rest_framework import viewsets

from .models import Post, User
from .serializers import PostSerializer, UserSerializer

logger = logging.getLogger("blog")


def healthcheck(request):
    logger.debug("Healthcheck ping received")
    return JsonResponse({"status": "ok"})


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    def list(self, request, *args, **kwargs):
        logger.info("Listing users")
        return super().list(request, *args, **kwargs)

    def retrieve(self, request, *args, **kwargs):
        logger.info("Retrieving user id=%s", kwargs.get("pk"))
        return super().retrieve(request, *args, **kwargs)

    def perform_create(self, serializer):
        instance = serializer.save()
        logger.info("Created user id=%s username=%s", instance.id, instance.username)

    def perform_update(self, serializer):
        instance = serializer.save()
        logger.info("Updated user id=%s username=%s", instance.id, instance.username)

    def perform_destroy(self, instance):
        logger.warning("Deleting user id=%s username=%s", instance.id, instance.username)
        instance.delete()


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.select_related("user").all()
    serializer_class = PostSerializer

    def list(self, request, *args, **kwargs):
        logger.info("Listing posts")
        return super().list(request, *args, **kwargs)

    def retrieve(self, request, *args, **kwargs):
        logger.info("Retrieving post id=%s", kwargs.get("pk"))
        return super().retrieve(request, *args, **kwargs)

    def perform_create(self, serializer):
        instance = serializer.save()
        logger.info("Created post id=%s title=%r for user_id=%s", instance.id, instance.title, instance.user_id)

    def perform_update(self, serializer):
        instance = serializer.save()
        logger.info("Updated post id=%s", instance.id)

    def perform_destroy(self, instance):
        logger.warning("Deleting post id=%s title=%r", instance.id, instance.title)
        instance.delete()
