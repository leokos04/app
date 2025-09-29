"""Configuración del admin para facturas."""
from __future__ import annotations

from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin

from .models import Factura, FacturaError, FacturaLinea


class FacturaLineaInline(admin.TabularInline):
    model = FacturaLinea
    extra = 0


@admin.register(Factura)
class FacturaAdmin(SimpleHistoryAdmin):
    list_display = (
        "num_serie",
        "empresa",
        "cliente",
        "fecha_expedicion",
        "total",
        "estado_aeat",
    )
    list_filter = ("empresa", "estado_aeat", "fecha_expedicion")
    search_fields = ("num_serie", "cliente__nombre", "cliente__nif")
    inlines = [FacturaLineaInline]


@admin.register(FacturaLinea)
class FacturaLineaAdmin(SimpleHistoryAdmin):
    list_display = ("factura", "concepto", "cantidad", "total")
    search_fields = ("concepto",)


@admin.register(FacturaError)
class FacturaErrorAdmin(SimpleHistoryAdmin):
    list_display = ("factura", "codigo_error", "descripcion_error")
    search_fields = ("codigo_error", "descripcion_error")
