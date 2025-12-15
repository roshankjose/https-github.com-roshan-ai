
from django.urls import path
from . import views

urlpatterns = [
    path('advice/', views.advice_view, name='advice'),
    path('', views.dashboard_view, name='dashboard'),
    path('api/history/', views.history_api, name='history_api'),
]
