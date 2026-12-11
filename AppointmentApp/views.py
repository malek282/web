from django.shortcuts import render
from django.views.generic import DetailView, ListView

from .models import Appointment

STATUS_FROM_URL = {
    'en-attente': Appointment.Status.PENDING,
    'confirme': Appointment.Status.CONFIRMED,
    'annule': Appointment.Status.CANCELLED,
}


def rdv_par_statut(request, status):
    statut = STATUS_FROM_URL[status]
    rdvs = (Appointment.objects.filter(status=statut)
            .select_related('doctor', 'patient'))
    context = {'rdvs': rdvs, 'status_label': statut.label}
    return render(request, 'Appointment/rdv_par_statut.html', context)


class ListRdv(ListView):
    model = Appointment
    template_name = 'Appointment/appointment_list.html'
    context_object_name = 'rdvs'

    def get_queryset(self):
        return Appointment.objects.select_related('doctor', 'patient')


class DetailRdvView(DetailView):
    model = Appointment
    template_name = 'Appointment/appointment_detail.html'
    context_object_name = 'rdv'