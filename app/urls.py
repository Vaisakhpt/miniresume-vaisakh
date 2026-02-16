from django.urls import path
from .views import health, add_candidate, list_candidates, get_candidate, delete_candidate

urlpatterns = [
    path('health/', health),
    path('add/', add_candidate),
    path('list/', list_candidates),
    path('candidate/<int:id>/', get_candidate),
    path('delete/<int:id>/', delete_candidate),
]