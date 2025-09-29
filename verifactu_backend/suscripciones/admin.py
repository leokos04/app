"""Admin para las suscripciones."""
from __future__ import annotations

from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin

from .models import Suscripcion


@admin.register(Suscripcion)
class SuscripcionAdmin(SimpleHistoryAdmin):
    list_display = ("empresa", "estado", "fecha_inicio", "fecha_fin", "importe")
    list_filter = ("estado", "empresa")
    search_fields = ("empresa__nombre", "transaccion_id")
