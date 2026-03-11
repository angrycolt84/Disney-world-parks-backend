from pydantic import BaseModel
from enums import Status, EntityType

class Entity(BaseModel):
    id: int
    name: str
    # replace with enum
    status: Status
    # replace with enum
    entity_type: EntityType
    
