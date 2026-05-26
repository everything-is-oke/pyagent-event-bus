"""Lightweight event-driven message bus with pub/sub, topic filtering, dead letter queues, and event replay capabilities"""

from .core import EventBus

__all__ = ["EventBus"]
__version__ = "1.0.0"
