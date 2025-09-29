"""Vistas API para el módulo de empresas."""
from __future__ import annotations

from rest_framework import permissions, viewsets

from .models import Empresa
from .serializers import EmpresaSerializer


class EmpresaViewSet(viewsets.ModelViewSet):
    serializer_class = EmpresaSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Empresa.objects.all()

    def get_queryset(self):  # type: ignore[override]
        user = self.request.user
        if user.is_superuser:
            return self.queryset
        if hasattr(user, "empresa_id") and user.empresa_id:
            return self.queryset.filter(id=user.empresa_id)
        return self.queryset.none()
