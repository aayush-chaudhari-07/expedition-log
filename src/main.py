"""Daily summary printed at the end of each watch."""

from knots import KNOTS
from ration_calc import daily_ration


def main():
    print("Kittiwake daily summary")
    for name in KNOTS:
        print("  knot:", name)
    print("  ration for 18:", daily_ration(18))


if __name__ == "__main__":
    main()
