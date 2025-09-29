"""Serializadores para usuarios y seguridad."""
from __future__ import annotations

from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from rest_framework.validators import UniqueValidator

from .models import LogEntry, Usuario


class UsuarioSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=False)
    email = serializers.EmailField(validators=[UniqueValidator(queryset=Usuario.objects.all())])

    class Meta:
        model = Usuario
        fields = (
            "id",
            "email",
            "password",
            "first_name",
            "last_name",
            "rol",
            "empresa",
            "activo",
            "is_staff",
            "is_superuser",
            "date_joined",
            "last_login",
        )
        read_only_fields = ("id", "is_staff", "is_superuser", "date_joined", "last_login")

    def validate_password(self, value: str) -> str:
        validate_password(value, self.instance or Usuario())
        return value

    def create(self, validated_data: dict) -> Usuario:
        password = validated_data.pop("password", None)
        usuario = Usuario(**validated_data)
        if password:
            usuario.set_password(password)
        if not usuario.username:
            usuario.username = usuario.email
        usuario.save()
        return usuario

    def update(self, instance: Usuario, validated_data: dict) -> Usuario:
        password = validated_data.pop("password", None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance


class LogEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = LogEntry
        fields = ("id", "usuario", "modulo", "accion", "fecha", "detalle")
        read_only_fields = ("id", "fecha")
