from rest_framework import generics
from .models import Sensor, Measurement
from .serializers import SensorSerializer, SensorDetailSerializer, MeasurementSerializer


class SensorListCreateView(generics.ListCreateAPIView):
    """
    Представление для получения списка датчиков (GET) и создания нового датчика (POST).
    """
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer


class SensorRetrieveUpdateView(generics.RetrieveUpdateAPIView):
    """
    Представление для просмотра деталей датчика (GET) и его обновления (PATCH/PUT).
    Включает список измерений этого датчика.
    """
    queryset = Sensor.objects.all()
    serializer_class = SensorDetailSerializer


class MeasurementCreateView(generics.CreateAPIView):
    """
    Представление только для добавления новых измерений (POST).
    GET запросы запрещены (возвращает 405).
    """
    queryset = Measurement.objects.all()
    serializer_class = MeasurementSerializer