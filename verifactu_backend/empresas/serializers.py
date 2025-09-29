"""Serializadores para el módulo de empresas."""
from __future__ import annotations

from rest_framework import serializers

from .models import Empresa


class EmpresaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Empresa
        fields = (
            "id",
            "nombre",
            "nif",
            "direccion",
            "telefono",
            "email_contacto",
            "fecha_alta",
            "activo",
        )
        read_only_fields = ("id", "fecha_alta")
