"""Vistas API para facturas y sincronización AEAT."""
from __future__ import annotations

from rest_framework import permissions, response, status, viewsets
from rest_framework.decorators import action

from .models import Factura, FacturaError, FacturaLinea
from .serializers import (
    FacturaErrorSerializer,
    FacturaLineaSerializer,
    FacturaSerializer,
)


class FacturaViewSet(viewsets.ModelViewSet):
    serializer_class = FacturaSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Factura.objects.select_related("empresa", "cliente").prefetch_related("lineas", "errores")

    def get_queryset(self):  # type: ignore[override]
        user = self.request.user
        if user.is_superuser:
            return self.queryset
        if hasattr(user, "empresa_id") and user.empresa_id:
            return self.queryset.filter(empresa_id=user.empresa_id)
        return self.queryset.none()

    def perform_create(self, serializer):  # type: ignore[override]
        user = self.request.user
        if not user.is_superuser and getattr(user, "empresa_id", None):
            serializer.save(empresa_id=user.empresa_id)
        else:
            serializer.save()

    @action(detail=True, methods=["post"], permission_classes=[permissions.IsAuthenticated])
    def sincronizar(self, request, pk=None):  # pragma: no cover - integración externa
        """Punto de entrada para sincronizar la factura con la AEAT."""

        factura = self.get_object()
        # Placeholder para integración SOAP con la AEAT usando zeep.
        # Aquí se registraría la factura y se almacenaría la respuesta en xml_respuesta.
        factura.estado_aeat = Factura.EstadoAEAT.PENDIENTE
        factura.save(update_fields=["estado_aeat"])
        return response.Response({"detail": "Sincronización encolada"}, status=status.HTTP_202_ACCEPTED)


class FacturaLineaViewSet(viewsets.ModelViewSet):
    serializer_class = FacturaLineaSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = FacturaLinea.objects.select_related("factura", "factura__empresa")

    def get_queryset(self):  # type: ignore[override]
        user = self.request.user
        if user.is_superuser:
            return self.queryset
        if hasattr(user, "empresa_id") and user.empresa_id:
            return self.queryset.filter(factura__empresa_id=user.empresa_id)
        return self.queryset.none()


class FacturaErrorViewSet(viewsets.ModelViewSet):
    serializer_class = FacturaErrorSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = FacturaError.objects.select_related("factura", "factura__empresa")

    def get_queryset(self):  # type: ignore[override]
        user = self.request.user
        if user.is_superuser:
            return self.queryset
        if hasattr(user, "empresa_id") and user.empresa_id:
            return self.queryset.filter(factura__empresa_id=user.empresa_id)
        return self.queryset.none()
