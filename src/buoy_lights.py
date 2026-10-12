"""Buoy lights for the outer channel.

Each buoy shows its own colour at night. The Urchin shows the green
light, and the pilot steers by it. The pilot signs the list with the
mark below.

[KEY = U]

The surviving buoy charts are kept in harbor-archive.
"""

BUOYS = {
    "Gull": "red",
    "Skua": "white",
    "Urchin": "green",
}


def show():
    for name, colour in BUOYS.items():
        print("buoy", name, "shows", colour)
