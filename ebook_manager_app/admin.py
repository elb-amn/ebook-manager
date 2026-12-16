from django.contrib import admin
from .models import Genre, Book


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'author',
        'genre',
        'user',
        'status',
        'is_favorite'
    )

    list_filter = ('status', 'genre', 'is_favorite')

    search_fields = ('title', 'author', 'user__username')

    ordering = ('-created_at',)
