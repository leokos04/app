"""Configuración del panel de administración para usuarios."""
from __future__ import annotations

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import LogEntry, Usuario


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    list_display = ("email", "rol", "empresa", "activo", "is_active")
    list_filter = ("rol", "empresa", "activo", "is_active")
    ordering = ("email",)
    search_fields = ("email", "first_name", "last_name")
    fieldsets = (
        (None, {"fields": ("email", "password", "empresa", "rol", "activo", "is_active")}),
        ("Información personal", {"fields": ("first_name", "last_name", "username")} ),
        ("Permisos", {"fields": ("is_staff", "is_superuser", "groups", "user_permissions")} ),
        ("Fechas importantes", {"fields": ("last_login", "date_joined")} ),
    )
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "email",
                    "password1",
                    "password2",
                    "empresa",
                    "rol",
                    "activo",
                    "is_active",
                    "is_staff",
                    "is_superuser",
                ),
            },
        ),
    )
    filter_horizontal = ("groups", "user_permissions")


@admin.register(LogEntry)
class LogEntryAdmin(admin.ModelAdmin):
    list_display = ("fecha", "modulo", "accion", "usuario")
    list_filter = ("modulo", "usuario")
    search_fields = ("accion", "detalle")
    readonly_fields = ("fecha",)
