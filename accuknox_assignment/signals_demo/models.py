from django.db import models


class MyModel(models.Model):
    """Simple model used to trigger signals."""
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        app_label = 'signals_demo'


class AuditLog(models.Model):
    """
    Used in Question 3 to prove signals run in the same DB transaction.
    If the transaction rolls back, AuditLog entries created inside the
    signal will also be rolled back.
    """
    message = models.TextField()

    def __str__(self):
        return self.message

    class Meta:
        app_label = 'signals_demo'
