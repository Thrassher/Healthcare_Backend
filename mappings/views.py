from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import PatientDoctor
from .serializers import PatientDoctorSerializer

class MappingCreateView(generics.CreateAPIView):
    queryset = PatientDoctor.objects.all()
    serializer_class = PatientDoctorSerializer
    permission_classes = [IsAuthenticated]


class MappingListView(generics.ListAPIView):
    queryset = PatientDoctor.objects.all()
    serializer_class = PatientDoctorSerializer
    permission_classes = [IsAuthenticated]


class MappingByPatientView(generics.ListAPIView):
    serializer_class = PatientDoctorSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        patient_id = self.kwargs['patient_id']
        return PatientDoctor.objects.filter(patient_id=patient_id)


class MappingDeleteView(generics.DestroyAPIView):
    queryset = PatientDoctor.objects.all()
    serializer_class = PatientDoctorSerializer
    permission_classes = [IsAuthenticated]
