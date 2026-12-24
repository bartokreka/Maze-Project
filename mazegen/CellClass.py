#    N
#    |
# W --- E
#    |
#    S
import numpy as np
import numpy.typing as npt


class CellClass():
    def __init__(self):
        # start with all closed walls, bitmask = 1111
        self.hex = 14

    def hex_value(self):
        return self.hex

    def bit_value(self) -> str:
        return format(int(self.hex, 16), "04b")

    def bit_value_np(self) -> npt.NDArray[np.int_]:
        value = int(self.hex, 16)
        return np.array([
            (value >> 3) & 1,
            (value >> 2) & 1,
            (value >> 1) & 1,
            value & 1
        ], dtype=np.int_)
