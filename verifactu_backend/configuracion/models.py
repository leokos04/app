"""Modelos para la configuración y personalización del sistema."""
from __future__ import annotations

from django.db import models
from simple_history.models import HistoricalRecords


class Ajuste(models.Model):
    empresa = models.ForeignKey(
        "empresas.Empresa",
        on_delete=models.CASCADE,
        related_name="ajustes",
    )
    clave = models.CharField(max_length=100)
    valor = models.TextField()

    history = HistoricalRecords()

    class Meta:
        unique_together = ("empresa", "clave")
        verbose_name = "Ajuste"
        verbose_name_plural = "Ajustes"

    def __str__(self) -> str:
        return f"{self.empresa}: {self.clave}"


class Tema(models.Model):
    empresa = models.ForeignKey(
        "empresas.Empresa",
        on_delete=models.CASCADE,
        related_name="temas",
    )
    nombre = models.CharField(max_length=100)
    css_personalizado = models.TextField(blank=True)
    activo = models.BooleanField(default=False)

    history = HistoricalRecords()

    class Meta:
        verbose_name = "Tema"
        verbose_name_plural = "Temas"

    def __str__(self) -> str:
        return self.nombre
