"""Daily ration for the crew, worked out by the cook."""

BISCUITS_PER_HEAD = 4
PORK_GRAMS_PER_HEAD = 220


def daily_ration(crew):
    biscuits = crew * BISCUITS_PER_HEAD
    pork = crew * PORK_GRAMS_PER_HEAD
    return {"biscuits": biscuits, "pork_grams": pork}
