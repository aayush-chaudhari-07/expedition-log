"""Lamp roster for the signal tower at Saltmarsh Quay.

The keeper lights three lamps at dusk. The Net loft lamp is the bright
one, bright enough to guide a boat through fog. The keeper signs his
roster with the mark below.

[KEY = N]

The clerk's records, tide books included, were moved to harbor-archive
when the quay office closed.
"""

LAMPS = {
    "Pier lamp": "dim",
    "Fish Quay lamp": "medium",
    "Net loft lamp": "bright",
}


def light_all():
    for name, strength in LAMPS.items():
        print("lighting", name, "-", strength)
