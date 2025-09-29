"""Modelos relacionados con los clientes de cada empresa."""
from __future__ import annotations

from django.db import models
from simple_history.models import HistoricalRecords


class Cliente(models.Model):
    empresa = models.ForeignKey(
        "empresas.Empresa",
        on_delete=models.CASCADE,
        related_name="clientes",
    )
    nombre = models.CharField(max_length=255)
    nif = models.CharField(max_length=20, blank=True)
    direccion = models.TextField(blank=True)
    email = models.EmailField(max_length=255, blank=True)
    telefono = models.CharField(max_length=50, blank=True)

    history = HistoricalRecords()

    class Meta:
        ordering = ["nombre"]
        unique_together = ("empresa", "nif")

    def __str__(self) -> str:
        return self.nombre
