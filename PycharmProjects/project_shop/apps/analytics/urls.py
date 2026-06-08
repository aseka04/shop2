from django.urls import path
from django.http import HttpResponse

def placeholder_view(request):
    return HttpResponse("Analytics Dashboard - Coming Soon")

app_name = 'analytics'

urlpatterns = [
    path('', placeholder_view, name='dashboard'),
]