from django.contrib import admin

from .models import Pledge


@admin.register(Pledge)
class PledgeAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'target_date', 'created_at')
    list_filter = ('target_date', 'created_at')
    search_fields = ('title', 'promise', 'user__username')

# Register your models here.
