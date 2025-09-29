"""Admin para el módulo de empresas."""
from __future__ import annotations

from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin

from .models import Empresa


@admin.register(Empresa)
class EmpresaAdmin(SimpleHistoryAdmin):
    list_display = ("nombre", "nif", "email_contacto", "telefono", "activo")
    list_filter = ("activo",)
    search_fields = ("nombre", "nif")
