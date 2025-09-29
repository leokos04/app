"""Configuración del admin para clientes."""
from __future__ import annotations

from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin

from .models import Cliente


@admin.register(Cliente)
class ClienteAdmin(SimpleHistoryAdmin):
    list_display = ("nombre", "empresa", "nif", "email")
    list_filter = ("empresa",)
    search_fields = ("nombre", "nif", "email")
