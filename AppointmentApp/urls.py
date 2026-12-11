from django.urls import path, re_path

from . import views

urlpatterns = [
    path('', views.ListRdv.as_view(), name='liste_rdv'),
    re_path(r"^rendez-vous/(?P<status>en-attente|confirme|annule)/$",
            views.rdv_par_statut, name='rdv_par_statut'),
    path('detail/<int:pk>/', views.DetailRdvView.as_view(), name='rdv_detail'),
]