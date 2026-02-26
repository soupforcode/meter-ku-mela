from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ["username", "register_number", "email", "is_active"]
    search_fields = ["username", "register_number", "email"]
    fieldsets = BaseUserAdmin.fieldsets + (
        ("College info", {"fields": ("register_number",)}),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ("College info", {"fields": ("register_number",)}),
    )
