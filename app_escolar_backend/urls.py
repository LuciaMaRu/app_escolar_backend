from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from .views.bootstrap import VersionView
from app_escolar_backend.views import graficas, users
from app_escolar_backend.views import auth
from app_escolar_backend.views import alumnos
from app_escolar_backend.views import maestros

urlpatterns = [
    #Panel de administración de Django
        path('panel/', admin.site.urls),
    #Create Admin
        path('admin/', users.AdminView.as_view()),
    #Admin Data
        path('lista-admins/', users.AdminAll.as_view()),
    #Edit Admin
        # path('admins-edit/', users.AdminsViewEdit.as_view()),
    #Create Alumno
        path('alumnos/', alumnos.AlumnoView.as_view()),
    #Alumno Data
        path('lista-alumnos/', alumnos.AlumnosAll.as_view()),
    #Create Maestro
        path('maestros/', maestros.MaestroView.as_view()),
    #Maestro Data
        path('lista-maestros/', maestros.MaestrosAll.as_view()),
    #Estadísticas para las gráficas (solo administrador y maestro)
        path('estadisticas/', graficas.EstadisticasView.as_view()),
    # #Total Users
    #     path('total-usuarios/', administradores.TotalUsers.as_view()),
    #Login
        path('login/', auth.CustomAuthToken.as_view()),
     #Verificar sesión
        path('verificar-sesion/', auth.VerificarSesion.as_view()),
    #Logout
        path('logout/', auth.Logout.as_view())
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
