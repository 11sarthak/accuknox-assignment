from django.urls import path, include

urlpatterns = [
    path('', include('signals_demo.urls')),
]
