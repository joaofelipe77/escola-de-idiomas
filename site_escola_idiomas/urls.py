
from django.contrib import admin
from django.urls import path
from escola_idiomas.views import calcular_cursos, listar_cursos, cadastro


urlpatterns = [
    path('admin/', admin.site.urls),
    path('calcular_cursos', calcular_cursos, name='calcular_cursos'),
    path('listar_cursos', listar_cursos, name='listar_cursos'),
    path('cadastro', cadastro, name='cadastro'),
]
