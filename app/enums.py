from enum import Enum


class Status(Enum, str):
    operating = "operating"
    down = "down"
    closed = "closed"
    refurbishment = "refurbishment"

class EntityType(Enum, str):
    destination = "destination"
    park = "park"
    restaurant = "restaurant"
    attraction = "attraction"
    hotel = "hotel"
    show = "show"
