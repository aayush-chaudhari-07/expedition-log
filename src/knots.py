"""A short list of the knots the apprentices have to learn."""

KNOTS = {
    "bowline": "a loop that will not slip",
    "clove hitch": "ties a line to a post",
    "reef knot": "joins two ends of the same line",
    "sheet bend": "joins two lines of different thickness",
    "figure eight": "stops a line running out through a block",
}


def describe(name):
    return KNOTS.get(name, "not in the book yet")
