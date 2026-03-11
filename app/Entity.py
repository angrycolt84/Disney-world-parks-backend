from pydantic import BaseModel
from enums import Status, EntityType
import datetime as dt

class Entity(BaseModel):
    id: str
    name: str
    status: Status
    entity_type: EntityType
    last_update: dt.datetime
    
