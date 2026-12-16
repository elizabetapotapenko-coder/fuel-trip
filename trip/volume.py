"""Класс Volume — объём топлива в литрах и миллилитрах без ошибок округления."""
from decimal import Decimal
from functools import total_ordering

ML_IN_LITER = 1000


@total_ordering
class Volume:
    """Объём топлива. Внутри хранится ОДНО целое число — миллилитры (self._ml)."""

    def __init__(self, liters: int = 0, milliliters: int = 0):
        if not isinstance(liters, int) or not isinstance(milliliters, int):
            raise TypeError("литры и мл — целые числа")
        total = liters * ML_IN_LITER + milliliters
        if total < 0:
            raise ValueError("объём < 0")
        self._ml = total

    @classmethod
    def from_text(cls, text: str) -> "Volume":
        t = text.replace(" ", "").replace(",", ".")
        whole, _, frac = t.partition(".")
        if not whole.isdigit() or len(frac) > 3 \
                or (frac and not frac.isdigit()):
            raise ValueError(f"не объём: {text!r}")
        return cls(int(whole),
                   int(frac.ljust(3, "0")) if frac else 0)

    @property
    def liters(self) -> int:
        return self._ml // ML_IN_LITER

    @property
    def milliliters(self) -> int:
        return self._ml % ML_IN_LITER

    @property
    def total_ml(self) -> int:
        return self._ml

    def to_decimal(self) -> Decimal:
        return Decimal(self._ml) / Decimal(ML_IN_LITER)

    def __add__(self, other):
        if not isinstance(other, Volume):
            return NotImplemented
        return Volume(milliliters=self._ml + other._ml)

    def __radd__(self, other):
        return self if other == 0 else NotImplemented

    def __sub__(self, other):
        if not isinstance(other, Volume):
            return NotImplemented
        return Volume(milliliters=self._ml - other._ml)

    def __eq__(self, other):
        if not isinstance(other, Volume):
            return NotImplemented
        return self._ml == other._ml

    def __lt__(self, other):
        if not isinstance(other, Volume):
            return NotImplemented
        return self._ml < other._ml

    def __hash__(self):
        return hash(self._ml)

    def __str__(self) -> str:
        return f"{self.liters} л {self.milliliters} мл"

    def __repr__(self) -> str:
        return f"Volume({self.liters}, {self.milliliters})"