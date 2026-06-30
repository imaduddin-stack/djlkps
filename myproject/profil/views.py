from rest_framework import viewsets
from .models import ProgramStudi, Dosen, Mahasiswa
from .serializers import ProgramStudiSerializer, DosenSerializer, MahasiswaSerializer

class ProgramStudiViewSet(viewsets.ModelViewSet):
    queryset = ProgramStudi.objects.all()
    serializer_class = ProgramStudiSerializer


class DosenViewSet(viewsets.ModelViewSet):
    queryset = Dosen.objects.all()
    serializer_class = DosenSerializer


class MahasiswaViewSet(viewsets.ModelViewSet):
    queryset = Mahasiswa.objects.all()
    serializer_class = MahasiswaSerializer
