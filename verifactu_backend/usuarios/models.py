"""Modelos de usuarios y roles del sistema."""
from __future__ import annotations

from django.contrib.auth.models import AbstractUser
from django.db import models
from simple_history.models import HistoricalRecords


class Usuario(AbstractUser):
    """Usuario autenticado en el sistema Veri*factu."""

    class Roles(models.TextChoices):
        ADMIN = "admin", "Administrador"
        EMPRESA = "empresa", "Gestor de empresa"
        USER = "user", "Usuario"

    email = models.EmailField("correo electrónico", unique=True)
    rol = models.CharField(max_length=50, choices=Roles.choices, default=Roles.USER)
    empresa = models.ForeignKey(
        "empresas.Empresa",
        on_delete=models.CASCADE,
        related_name="usuarios",
        null=True,
        blank=True,
    )
    activo = models.BooleanField(default=True)

    history = HistoricalRecords()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    class Meta:
        ordering = ["email"]

    def __str__(self) -> str:
        return self.email

    def save(self, *args, **kwargs):
        self.is_active = self.activo
        return super().save(*args, **kwargs)


class LogEntry(models.Model):
    """Registro de acciones relevantes para auditoría."""

    usuario = models.ForeignKey(
        "usuarios.Usuario",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="logs",
    )
    modulo = models.CharField(max_length=100)
    accion = models.CharField(max_length=255)
    fecha = models.DateTimeField(auto_now_add=True)
    detalle = models.TextField(blank=True)

    history = HistoricalRecords()

    class Meta:
        verbose_name_plural = "Logs"
        ordering = ["-fecha"]

    def __str__(self) -> str:
        return f"{self.fecha:%Y-%m-%d %H:%M:%S} - {self.modulo}: {self.accion}"
