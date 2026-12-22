"""A houseplant that has given up files its final grievance."""

from pathlib import Path

# The monstera has a name and a humidifier. This plant has an ice cube.
PLANT_LINE = (
    "The new monstera gets the west window, the humidifier, and a name; "
    "I got an ice cube and a shrug."
)
CAP = 160


def wilt() -> None:
    assert 1 <= len(PLANT_LINE) <= CAP, len(PLANT_LINE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(PLANT_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    wilt()
