"""Compass error table for the chart room.

The binnacle sits close to the stove, so the needle pulls a little.
The mate checks it against the sun every clear noon.
"""

ERROR_BY_HEADING = {
    0: 2,
    45: 3,
    90: 1,
    135: -1,
    180: -2,
    225: -3,
    270: -1,
    315: 1,
}


def corrected(heading):
    nearest = 0
    for h in ERROR_BY_HEADING:
        if abs(h - heading) < abs(nearest - heading):
            nearest = h
    return heading - ERROR_BY_HEADING[nearest]
