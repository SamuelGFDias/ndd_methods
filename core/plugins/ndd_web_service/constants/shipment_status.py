
from enum import Enum


class ShipmentStatus(int, Enum):
    REQUESTED = 1
    RESERVED = 5
    SENT = 7
    RECEIVING = 8