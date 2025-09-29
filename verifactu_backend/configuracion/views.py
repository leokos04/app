"""Vistas API para ajustes y temas personalizables."""
from __future__ import annotations

from rest_framework import permissions, viewsets

from .models import Ajuste, Tema
from .serializers import AjusteSerializer, TemaSerializer


class AjusteViewSet(viewsets.ModelViewSet):
    serializer_class = AjusteSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Ajuste.objects.select_related("empresa").all()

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


class TemaViewSet(viewsets.ModelViewSet):
    serializer_class = TemaSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Tema.objects.select_related("empresa").all()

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
