import uuid
from datetime import datetime

class BaseModel:
    """
    Base class providing ID and timestamp functionality.
    """

    def __init__(self):
        self._id = str(uuid.uuid4())
        self.created_at = datetime.now().isoformat()

    @property
    def id(self):
        return self._id