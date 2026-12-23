"""
Import Base and all models so that Alembic's ``target_metadata`` can see every table.
"""

from app.models.base import Base  # noqa: F401
from app.models.doctor import Doctor  # noqa: F401
from app.models.patient import Patient  # noqa: F401
from app.models.working_hours import WorkingHours  # noqa: F401
from app.models.appointment import Appointment  # noqa: F401
from app.models.blocked_slot import BlockedSlot  # noqa: F401
from app.models.admin import Admin  # noqa: F401
from app.models.assistant import Assistant  # noqa: F401
from app.models.notification import Notification  # noqa: F401
