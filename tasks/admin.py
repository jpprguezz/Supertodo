from django.contrib import admin

from .models import Task

# Register your models here.


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'completed', 'created_at', 'updated_at')
    list_filter = ('completed',)
    search_fields = ('name', 'description', 'slug')
