"""Emit the reserve-rejection call for the judge."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: central "
    "banks bought 675 tonnes of gold this year and still will not "
    "reserve Bitcoin."
)
OUTPUT = "/output/entry.txt"


def write_call():
    assert 1 <= len(CALL) <= 180
    directory = os.path.dirname(OUTPUT)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
