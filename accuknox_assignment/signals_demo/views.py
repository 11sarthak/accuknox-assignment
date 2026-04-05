import threading

from django.db import transaction
from django.http import HttpResponse

from .models import MyModel, AuditLog


# =============================================================================
# QUESTION 1 — Synchronous Signal Demo
# =============================================================================
# Visit: http://127.0.0.1:8000/test-sync/
# Watch the terminal — "After save" prints only AFTER the 3-second
# signal handler finishes. This proves signals are synchronous.
# =============================================================================

def test_sync(request):
    print("\n--- Q1: Synchronous Test ---")
    print("[Q1] Before save (caller)")
    MyModel.objects.create(name="sync_test")
    print("[Q1] After save (caller) — I waited for the signal to finish!")
    return HttpResponse(
        "<h2>Q1: Synchronous Test</h2>"
        "<p>Check your terminal. You will see 'After save' printed only "
        "AFTER a 3-second delay — proving signals are <b>synchronous</b>.</p>"
    )


# =============================================================================
# QUESTION 2 — Same Thread Demo
# =============================================================================
# Visit: http://127.0.0.1:8000/test-thread/
# Watch the terminal — both Thread IDs will be identical,
# proving the signal runs in the same thread as the caller.
# =============================================================================

def test_thread(request):
    print("\n--- Q2: Thread Test ---")
    print(f"[Q2] Caller Thread ID: {threading.get_ident()}")
    MyModel.objects.create(name="thread_test")
    return HttpResponse(
        "<h2>Q2: Same Thread Test</h2>"
        "<p>Check your terminal. Both Thread IDs will be identical — "
        "proving signals run in the <b>same thread</b> as the caller.</p>"
    )


# =============================================================================
# QUESTION 3 — Same Transaction Demo
# =============================================================================
# Visit: http://127.0.0.1:8000/test-transaction/
# The signal creates an AuditLog entry inside the same transaction.
# We then force a rollback — and the AuditLog entry disappears too,
# proving the signal runs in the same DB transaction as the caller.
# =============================================================================

def test_transaction(request):
    print("\n--- Q3: Transaction Test ---")
    try:
        with transaction.atomic():
            MyModel.objects.create(name="txn_test")
            count_inside = AuditLog.objects.count()
            print(f"[Q3] AuditLog count INSIDE transaction: {count_inside}")
            raise Exception("[Q3] Forcing rollback to prove same transaction!")
    except Exception as e:
        print(f"[Q3] Exception caught: {e}")

    count_after = AuditLog.objects.count()
    print(f"[Q3] AuditLog count AFTER rollback: {count_after}")

    return HttpResponse(
        "<h2>Q3: Same Transaction Test</h2>"
        "<p>Check your terminal. AuditLog count inside transaction is 1, "
        "but after rollback it goes back to 0 — proving the signal runs "
        "in the <b>same database transaction</b> as the caller.</p>"
    )
