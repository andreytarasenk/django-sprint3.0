from django.contrib import admin

from .models import Category, Location, Post


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'is_published')
    search_fields = ('title',)
    list_filter = ('is_published',)
    fieldsets = (
        ('Основное', {'fields': ('title', 'slug', 'description')}),
        ('Публикация', {'fields': ('is_published',)}),
        ('Даты', {'fields': ('created_at',), 'classes': ('collapse',)}),
    )
    prepopulated_fields = {'slug': ('title',)}


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_published')
    search_fields = ('name',)
    list_filter = ('is_published',)
    fieldsets = (
        ('Основное', {'fields': ('name',)}),
        ('Публикация', {'fields': ('is_published',)}),
        ('Даты', {'fields': ('created_at',), 'classes': ('collapse',)}),
    )


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'pub_date', 'is_published', 'category')
    search_fields = ('title', 'text')
    list_filter = ('is_published', 'category', 'location')
    date_hierarchy = 'pub_date'
    fieldsets = (
        ('Основное', {'fields': ('title', 'text')}),
        ('Публикация', {'fields': ('is_published', 'pub_date')}),
        ('Связи', {'fields': ('author', 'category', 'location')}),
        ('Даты', {'fields': ('created_at',), 'classes': ('collapse',)}),
    )
