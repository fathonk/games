from enum import Enum

class MissType(Enum):
    MISS_NONE  = 0
    MISS_LEFT  = 1
    MISS_RIGHT = 2

class Direction(Enum):
    DIRECTION_NONE = 0
    DIRECTION_UP   = 1
    DIRECTION_DOWN = 2