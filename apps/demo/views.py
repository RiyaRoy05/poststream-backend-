from rest_framework.generics import ListAPIView
from rest_framework.pagination import LimitOffsetPagination
from .models import Post
from .serializers import PostSerializer

class PostPagination(LimitOffsetPagination):
    default_limit = 10
    max_limit = 50

class PostListView(ListAPIView):
    queryset = Post.objects.all().order_by('-timestamp')
    serializer_class = PostSerializer
    pagination_class = PostPagination
