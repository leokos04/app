"""Modelos principales para la gestión de facturas."""
from __future__ import annotations

from django.db import models
from simple_history.models import HistoricalRecords


class Factura(models.Model):
    """Cabecera de factura electrónica compatible con Veri*factu."""

    class EstadoAEAT(models.TextChoices):
        PENDIENTE = "pendiente", "Pendiente"
        CORRECTO = "correcto", "Correcto"
        PARCIAL = "parcial", "Parcial"
        INCORRECTO = "incorrecto", "Incorrecto"

    empresa = models.ForeignKey(
        "empresas.Empresa",
        on_delete=models.CASCADE,
        related_name="facturas",
    )
    cliente = models.ForeignKey(
        "clientes.Cliente",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="facturas",
    )
    num_serie = models.CharField(max_length=50)
    fecha_expedicion = models.DateField()
    descripcion = models.TextField(blank=True)
    base_imponible = models.DecimalField(max_digits=12, decimal_places=2)
    iva = models.DecimalField(max_digits=5, decimal_places=2)
    total = models.DecimalField(max_digits=12, decimal_places=2)
    estado_aeat = models.CharField(
        max_length=50,
        choices=EstadoAEAT.choices,
        default=EstadoAEAT.PENDIENTE,
    )
    csv_aeat = models.CharField(max_length=255, blank=True)
    xml_enviado = models.TextField(blank=True)
    xml_respuesta = models.TextField(blank=True)
    fecha_envio = models.DateTimeField(null=True, blank=True)

    history = HistoricalRecords()

    class Meta:
        ordering = ["-fecha_expedicion", "num_serie"]
        unique_together = ("empresa", "num_serie")

    def __str__(self) -> str:
        return f"{self.num_serie} - {self.total}€"


class FacturaLinea(models.Model):
    factura = models.ForeignKey(
        "facturas.Factura",
        on_delete=models.CASCADE,
        related_name="lineas",
    )
    concepto = models.TextField()
    cantidad = models.PositiveIntegerField()
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    base = models.DecimalField(max_digits=12, decimal_places=2)
    iva = models.DecimalField(max_digits=5, decimal_places=2)
    total = models.DecimalField(max_digits=12, decimal_places=2)

    history = HistoricalRecords()

    class Meta:
        verbose_name = "Línea de factura"
        verbose_name_plural = "Líneas de factura"

    def __str__(self) -> str:
        return f"{self.concepto} ({self.total}€)"


class FacturaError(models.Model):
    factura = models.ForeignKey(
        "facturas.Factura",
        on_delete=models.CASCADE,
        related_name="errores",
    )
    codigo_error = models.CharField(max_length=50, blank=True)
    descripcion_error = models.TextField()

    history = HistoricalRecords()

    class Meta:
        verbose_name = "Error de factura"
        verbose_name_plural = "Errores de factura"

    def __str__(self) -> str:
        return f"{self.codigo_error}: {self.descripcion_error[:50]}"
