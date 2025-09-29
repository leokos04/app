"""Vistas API para clientes."""
from __future__ import annotations

from rest_framework import permissions, viewsets

from .models import Cliente
from .serializers import ClienteSerializer


class ClienteViewSet(viewsets.ModelViewSet):
    serializer_class = ClienteSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Cliente.objects.select_related("empresa").all()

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
