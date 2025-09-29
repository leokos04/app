"""Serializadores para ajustes y temas."""
from __future__ import annotations

from rest_framework import serializers

from .models import Ajuste, Tema


class AjusteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ajuste
        fields = ("id", "empresa", "clave", "valor")
        read_only_fields = ("id",)


class TemaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tema
        fields = ("id", "empresa", "nombre", "css_personalizado", "activo")
        read_only_fields = ("id",)
