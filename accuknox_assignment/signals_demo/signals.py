import time
import threading

from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import MyModel, AuditLog


# =============================================================================
# QUESTION 1 — Prove signals are SYNCHRONOUS
# =============================================================================
# We sleep for 3 seconds inside the handler.
# If signals were async, the caller would continue immediately.
# But the caller WAITS — proving signals are synchronous.
# =============================================================================

@receiver(post_save, sender=MyModel)
def q1_synchronous_handler(sender, instance, **kwargs):
    print("[Q1] Signal handler START")
    time.sleep(3)   # Simulate a slow operation
    print("[Q1] Signal handler END")


# =============================================================================
# QUESTION 2 — Prove signals run in the SAME THREAD as the caller
# =============================================================================
# threading.get_ident() returns the current thread's unique ID.
# We print it in both the caller (views.py) and here in the signal.
# If both IDs match → same thread.
# =============================================================================

@receiver(post_save, sender=MyModel)
def q2_thread_handler(sender, instance, **kwargs):
    print(f"[Q2] Signal Thread ID : {threading.get_ident()}")


# =============================================================================
# QUESTION 3 — Prove signals run in the SAME DB TRANSACTION as the caller
# =============================================================================
# We create an AuditLog entry inside the signal.
# In the view, we wrap everything in transaction.atomic() and then
# force an exception to trigger a rollback.
# After rollback, AuditLog count goes back to 0 — proving the signal's
# DB write was part of the same transaction.
# =============================================================================

@receiver(post_save, sender=MyModel)
def q3_transaction_handler(sender, instance, **kwargs):
    AuditLog.objects.create(message=f"Log for: {instance.name}")
    print(f"[Q3] AuditLog created inside signal (inside same transaction)")
