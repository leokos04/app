"""Serializadores para facturas y entidades relacionadas."""
from __future__ import annotations

from rest_framework import serializers

from .models import Factura, FacturaError, FacturaLinea


class FacturaLineaSerializer(serializers.ModelSerializer):
    class Meta:
        model = FacturaLinea
        fields = (
            "id",
            "factura",
            "concepto",
            "cantidad",
            "precio_unitario",
            "base",
            "iva",
            "total",
        )
        read_only_fields = ("id",)


class FacturaErrorSerializer(serializers.ModelSerializer):
    class Meta:
        model = FacturaError
        fields = ("id", "factura", "codigo_error", "descripcion_error")
        read_only_fields = ("id",)


class FacturaSerializer(serializers.ModelSerializer):
    lineas = FacturaLineaSerializer(many=True, read_only=True)
    errores = FacturaErrorSerializer(many=True, read_only=True)

    class Meta:
        model = Factura
        fields = (
            "id",
            "empresa",
            "cliente",
            "num_serie",
            "fecha_expedicion",
            "descripcion",
            "base_imponible",
            "iva",
            "total",
            "estado_aeat",
            "csv_aeat",
            "xml_enviado",
            "xml_respuesta",
            "fecha_envio",
            "lineas",
            "errores",
        )
        read_only_fields = ("id", "csv_aeat", "xml_enviado", "xml_respuesta", "fecha_envio")
