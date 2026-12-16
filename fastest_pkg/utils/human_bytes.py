# SPDX-License-Identifier: BSD-3-Clause
"""Format byte counts for humans."""

from typing import Union

_METRIC = ("B", "kB", "MB", "GB", "TB", "PB", "EB", "ZB", "YB")
_BINARY = ("B", "KiB", "MiB", "GiB", "TiB", "PiB", "EiB", "ZiB", "YiB")


class HumanBytes:
    @staticmethod
    def format(num: Union[int, float], metric: bool = False, precision: int = 1) -> str:
        """Return num as a string such as "1.5 MB" (metric) or "1.4 MiB"."""
        if not 0 <= precision <= 3:
            raise ValueError("precision must be in the range 0-3")
        base = 1000.0 if metric else 1024.0
        units = _METRIC if metric else _BINARY
        sign = "-" if num < 0 else ""
        value = abs(float(num))
        for unit in units[:-1]:
            # Move to the next unit as soon as rounding would show "1000.0".
            if round(value, precision) < base:
                break
            value /= base
        else:
            unit = units[-1]
        return f"{sign}{value:.{precision}f} {unit}"
