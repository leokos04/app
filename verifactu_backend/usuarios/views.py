"""Vistas API para usuarios y autenticación."""
from __future__ import annotations

from django.contrib.auth import get_user_model
from rest_framework import permissions, response, viewsets
from rest_framework.decorators import action
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import LogEntry
from .serializers import LogEntrySerializer, UsuarioSerializer

Usuario = get_user_model()


class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.select_related("empresa").all()
    serializer_class = UsuarioSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):  # type: ignore[override]
        user = self.request.user
        if user.is_superuser:
            return self.queryset
        if hasattr(user, "empresa") and getattr(user, "empresa_id", None):
            return self.queryset.filter(empresa=user.empresa)
        return self.queryset.filter(id=user.id)

    @action(detail=False, methods=["get"], permission_classes=[permissions.IsAuthenticated])
    def me(self, request, *args, **kwargs):
        serializer = self.get_serializer(request.user)
        return response.Response(serializer.data)


class LogEntryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = LogEntry.objects.select_related("usuario").all()
    serializer_class = LogEntrySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):  # type: ignore[override]
        user = self.request.user
        if user.is_superuser:
            return self.queryset
        return self.queryset.filter(usuario=user)


class TokenObtainPairPatchedSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):  # type: ignore[override]
        token = super().get_token(user)
        token["rol"] = getattr(user, "rol", None)
        token["empresa_id"] = getattr(user, "empresa_id", None)
        return token

    def validate(self, attrs):  # type: ignore[override]
        data = super().validate(attrs)
        data["usuario"] = UsuarioSerializer(self.user).data
        return data


class TokenObtainPairPatchedView(TokenObtainPairView):
    serializer_class = TokenObtainPairPatchedSerializer
