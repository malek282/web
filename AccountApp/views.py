from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.utils.html import escape
from django.views.generic import ListView

from .models import Doctor


def bonjour(request, classe):
    return HttpResponse(f"Bonjour {escape(classe)}")


def DetailMedecin(request, doctor_id):
    doctor = get_object_or_404(Doctor, pk=doctor_id)
    rdvs = doctor.appointments.select_related('patient')
    context = {
        'doctor': doctor,
        'specialties': doctor.specialties.all(),
        'rdvs': rdvs,
    }
    return render(request, 'Account/doctor_detail.html', context)


class ListMedecin(ListView):
    model = Doctor
    template_name = 'Account/doctor_list.html'
    context_object_name = 'doctors'
    ordering = ['username']