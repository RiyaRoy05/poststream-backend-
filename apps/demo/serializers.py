from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Post, Comment
import random

class CommentSerializer(serializers.ModelSerializer):
    author_username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'text', 'timestamp', 'author_username']


class PostSerializer(serializers.ModelSerializer):
    author_username = serializers.CharField(source='user.username', read_only=True)
    comment_count = serializers.IntegerField(source='comments.count', read_only=True)
    comments = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = ['id', 'text', 'timestamp', 'author_username', 'comment_count', 'comments']

    def get_comments(self, obj):
        comment_ids = list(obj.comments.values_list('id', flat=True))
        random_ids = random.sample(comment_ids, min(len(comment_ids), 3))
        comments = obj.comments.filter(id__in=random_ids)
        return CommentSerializer(comments, many=True).data
