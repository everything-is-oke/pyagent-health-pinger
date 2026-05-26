"""HTTP health check service that monitors endpoints, tracks uptime SLAs, and sends alerts via webhooks and email"""

from .core import HealthPinger

__all__ = ["HealthPinger"]
__version__ = "1.0.0"
