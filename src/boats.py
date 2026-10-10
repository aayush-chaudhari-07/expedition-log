"""Boats that work the harbour at Saltmarsh Quay.

Every boat has a name painted on its bow. The pilot boat is the Otter.
The pilot signs the list with the mark below.

[KEY = O]

The clerk's records, tide books included, were moved to harbor-archive
when the quay office closed.
"""

BOATS = {
    "ferry": "Heron",
    "tug": "Puffin",
    "pilot boat": "Otter",
}


def show():
    for job, name in BOATS.items():
        print(job, "is called", name)
