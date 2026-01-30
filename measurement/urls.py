from django.urls import path
from .views import SensorListCreateView, SensorRetrieveUpdateView, MeasurementCreateView

urlpatterns = [
    path('sensors/', SensorListCreateView.as_view(), name='sensors'),   # Список и создание датчиков
    path('sensors/<int:pk>/', SensorRetrieveUpdateView.as_view(), name='sensor_detail'),    # Детали и обновление датчика
    path('measurements/', MeasurementCreateView.as_view(), name='measurements'),    # Добавление измерений
]