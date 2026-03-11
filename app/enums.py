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

class QueueType(Enum, str):
    standby = "standby"
    single_rider = "single_rider"
    return_time = "return_time"
    paid_return_time = "paid_return_time"
    boarding_group = "boarding_group"
    paid_standby = "paid_standby"
