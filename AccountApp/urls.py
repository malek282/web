from django.urls import path

from . import views

urlpatterns = [
    path('bonjour/<str:classe>/', views.bonjour, name='bonjour'),
    path('medecins/<int:doctor_id>/', views.DetailMedecin, name='detail_medecin'),
    path('medecins/', views.ListMedecin.as_view(), name='liste_medecins'),
]