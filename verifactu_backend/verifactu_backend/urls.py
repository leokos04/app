"""URL configuration for the verifactu_backend project."""
from __future__ import annotations

from django.contrib import admin
from django.urls import include, path
from rest_framework import routers
from rest_framework_simplejwt.views import TokenRefreshView

from usuarios.views import LogEntryViewSet, TokenObtainPairPatchedView, UsuarioViewSet
from empresas.views import EmpresaViewSet
from clientes.views import ClienteViewSet
from facturas.views import FacturaViewSet, FacturaLineaViewSet, FacturaErrorViewSet
from suscripciones.views import SuscripcionViewSet
from configuracion.views import AjusteViewSet, TemaViewSet

router = routers.DefaultRouter()
router.register(r"usuarios", UsuarioViewSet, basename="usuario")
router.register(r"logs", LogEntryViewSet, basename="log")
router.register(r"empresas", EmpresaViewSet, basename="empresa")
router.register(r"clientes", ClienteViewSet, basename="cliente")
router.register(r"facturas", FacturaViewSet, basename="factura")
router.register(r"factura-lineas", FacturaLineaViewSet, basename="facturalinea")
router.register(r"factura-errores", FacturaErrorViewSet, basename="facturaerror")
router.register(r"suscripciones", SuscripcionViewSet, basename="suscripcion")
router.register(r"ajustes", AjusteViewSet, basename="ajuste")
router.register(r"temas", TemaViewSet, basename="tema")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/token/", TokenObtainPairPatchedView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/", include(router.urls)),
]
