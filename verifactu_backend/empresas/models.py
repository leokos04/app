"""Modelos de datos para la gestión de empresas."""
from __future__ import annotations

from django.db import models
from simple_history.models import HistoricalRecords


class Empresa(models.Model):
    """Representa a una empresa adherida al sistema Veri*factu."""

    nombre = models.CharField(max_length=255)
    nif = models.CharField(max_length=20, unique=True)
    direccion = models.TextField(blank=True)
    telefono = models.CharField(max_length=50, blank=True)
    email_contacto = models.EmailField(max_length=255, blank=True)
    fecha_alta = models.DateField(auto_now_add=True)
    activo = models.BooleanField(default=True)

    history = HistoricalRecords()

    class Meta:
        ordering = ["nombre"]

    def __str__(self) -> str:
        return f"{self.nombre} ({self.nif})"
