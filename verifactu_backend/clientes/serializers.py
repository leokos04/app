"""Serializadores para clientes."""
from __future__ import annotations

from rest_framework import serializers

from .models import Cliente


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = (
            "id",
            "empresa",
            "nombre",
            "nif",
            "direccion",
            "email",
            "telefono",
        )
        read_only_fields = ("id",)
