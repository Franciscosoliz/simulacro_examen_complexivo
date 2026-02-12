from rest_framework import serializers
from .models import Shows, Reservation

class MarcaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shows
        fields = ["id", "nombre"]

class VehiculoSerializer(serializers.ModelSerializer):
    marca_nombre = serializers.CharField(source="marca.nombre", read_only=True)

    class Meta:
        model = Reservation
        fields = ["id", "marca", "marca_nombre", "modelo", "anio", "placa", "color", "creado_en"]