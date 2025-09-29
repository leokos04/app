"""Modelos para las suscripciones y pagos del SaaS."""
from __future__ import annotations

from django.db import models
from simple_history.models import HistoricalRecords


class Suscripcion(models.Model):
    class Estados(models.TextChoices):
        ACTIVA = "activa", "Activa"
        PENDIENTE = "pendiente", "Pendiente"
        CANCELADA = "cancelada", "Cancelada"

    empresa = models.ForeignKey(
        "empresas.Empresa",
        on_delete=models.CASCADE,
        related_name="suscripciones",
    )
    estado = models.CharField(max_length=50, choices=Estados.choices)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField(null=True, blank=True)
    metodo_pago = models.CharField(max_length=50, blank=True)
    transaccion_id = models.CharField(max_length=255, blank=True)
    importe = models.DecimalField(max_digits=10, decimal_places=2, default=10.00)

    history = HistoricalRecords()

    class Meta:
        ordering = ["-fecha_inicio"]

    def __str__(self) -> str:
        return f"{self.empresa} - {self.estado}"
