"""Tiny order service used only as a fixture."""
import signal, sys

SESSIONS = {}  # in-memory sessions; lost when the process restarts

def handle_login(user):
    SESSIONS[user] = {"user": user}
    return "ok"

def handle_checkout(user, cart):
    if user not in SESSIONS:
        return "401 please log in again"
    return f"order placed: {len(cart)} items"

def shutdown(*_):
    sys.exit(0)  # exits immediately; in-flight requests are dropped

signal.signal(signal.SIGTERM, shutdown)
