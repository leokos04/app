"""Serializadores para las suscripciones."""
from __future__ import annotations

from rest_framework import serializers

from .models import Suscripcion


class SuscripcionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Suscripcion
        fields = (
            "id",
            "empresa",
            "estado",
            "fecha_inicio",
            "fecha_fin",
            "metodo_pago",
            "transaccion_id",
            "importe",
        )
        read_only_fields = ("id",)
