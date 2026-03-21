from enum import Enum

from pydantic import BaseModel


class TypeEnum(str, Enum):
    destination = "DESTINATION"
    park = "PARK"
    attraction = "ATTRACTION"
    restaurant = "RESTAURANT"
    hotel = "HOTEL"
    show = "SHOW"


class Entity(BaseModel):
    id: str
    name: str
    entity_type: TypeEnum
