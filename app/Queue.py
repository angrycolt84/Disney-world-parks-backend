from pydantic import BaseModel
from enums import QueueType

class Queue(BaseModel):
    wait_time: int | None = None
    # create enum for types of queues
    queue_type: QueueType
