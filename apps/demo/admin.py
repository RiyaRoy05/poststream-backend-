from django.contrib import admin
from .models import Post, Comment

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['id', 'text', 'user', 'timestamp']
    list_filter = ['timestamp', 'user']
    search_fields = ['text', 'user__username']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['id', 'text', 'user', 'post', 'timestamp']
    list_filter = ['timestamp', 'user']
    search_fields = ['text', 'user__username', 'post__text']
