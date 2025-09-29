"""Admin para los ajustes y temas."""
from __future__ import annotations

from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin

from .models import Ajuste, Tema


@admin.register(Ajuste)
class AjusteAdmin(SimpleHistoryAdmin):
    list_display = ("empresa", "clave", "valor")
    list_filter = ("empresa",)
    search_fields = ("clave", "valor")


@admin.register(Tema)
class TemaAdmin(SimpleHistoryAdmin):
    list_display = ("empresa", "nombre", "activo")
    list_filter = ("empresa", "activo")
    search_fields = ("nombre",)
