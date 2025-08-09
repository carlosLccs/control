from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views

urlpatterns = [
path('', views.inicio, name='inicio'),    
path('registro/', views.registro_visitante, name='registro_visitante'),
path('busqueda/', views.busqueda_visitantes, name='busqueda_visitantes'),
path('signup/', views.signup, name='signup'),
path('signin/', views.signin, name='signin'),
path('logout/', views.signout, name='logout'),
   
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)