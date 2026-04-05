from django.urls import path
from . import views

urlpatterns = [
    path('test-sync/',        views.test_sync,        name='test_sync'),
    path('test-thread/',      views.test_thread,      name='test_thread'),
    path('test-transaction/', views.test_transaction, name='test_transaction'),
]
