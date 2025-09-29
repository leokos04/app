"""Vistas API para la gestión de suscripciones."""
from __future__ import annotations

from rest_framework import permissions, viewsets

from .models import Suscripcion
from .serializers import SuscripcionSerializer


class SuscripcionViewSet(viewsets.ModelViewSet):
    serializer_class = SuscripcionSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Suscripcion.objects.select_related("empresa").all()

    def get_queryset(self):  # type: ignore[override]
        user = self.request.user
        if user.is_superuser:
            return self.queryset
        if hasattr(user, "empresa_id") and user.empresa_id:
            return self.queryset.filter(empresa_id=user.empresa_id)
        return self.queryset.none()
