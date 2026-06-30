from rest_framework import serializers
from .models import ProgramStudi, Dosen, Mahasiswa, PersonType, MahasiswaStatus

class ProgramStudiSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProgramStudi
        fields = '__all__'


class DosenSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dosen
        fields = '__all__'
        read_only_fields = ('person_type',)

    def create(self, validated_data):
        validated_data['person_type'] = PersonType.FACULTY
        return super().create(validated_data)

    def update(self, instance, validated_data):
        validated_data['person_type'] = PersonType.FACULTY
        return super().update(instance, validated_data)


class MahasiswaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mahasiswa
        fields = '__all__'
        read_only_fields = ('person_type',)

    def create(self, validated_data):
        validated_data['person_type'] = PersonType.STUDENT
        return super().create(validated_data)

    def update(self, instance, validated_data):
        validated_data['person_type'] = PersonType.STUDENT
        return super().update(instance, validated_data)
