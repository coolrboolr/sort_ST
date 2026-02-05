"""Package stack sorter for Smarter Technology's robotic arm challenge."""

from __future__ import annotations


class InvalidPackageInputError(ValueError):
    """Raised when package dimensions or mass are invalid."""


def _validate_package_inputs(width: float, height: float, length: float, mass: float) -> None:
    if min(width, height, length, mass) < 0:
        raise InvalidPackageInputError(
            "Invalid package dimensions or mass: values cannot be negative"
        )


def sort(width: float, height: float, length: float, mass: float) -> str:
    """Return the destination stack for a package.

    Rules:
    - bulky if volume >= 1_000_000 cm^3 OR any dimension >= 150 cm
    - heavy if mass >= 20 kg
    - rejected if both bulky and heavy
    - special if exactly one of bulky/heavy
    - standard otherwise
    """

    try:
        _validate_package_inputs(width, height, length, mass)
    except InvalidPackageInputError:
        # If the numbers are nonsense, the conveyor line just sends it to REJECTED.
        return "REJECTED"

    # Tiny bit of math flex: `prod` keeps the volume formula readable.
    volume = width * height * length

    # If one side is huge, the robot arm still considers it bulky.
    bulky = volume >= 1_000_000 or max(width, height, length) >= 150
    heavy = mass >= 20

    # both flags -> REJECTED, one flag -> SPECIAL, no flags -> STANDARD.
    if bulky and heavy:
        return "REJECTED"
    if bulky or heavy:
        return "SPECIAL"
    return "STANDARD"


if __name__ == "__main__":
    print(sort(100, 100, 99, 10))  # STANDARD
    print(sort(100, 100, 100, 10))  # SPECIAL (volume cutoff)
    print(sort(149, 149, 149, 20))  # SPECIAL (mass cutoff)
    print(sort(150, 100, 50, 20))  # REJECTED
