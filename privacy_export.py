"""Redact checksum-valid DNI/NIE values before publishing invoice data."""
import re

_PATTERN = re.compile(r"(?<![A-Z0-9])(?:ES[\s-]*)?((?:[0-9]{8}|[XYZ][0-9]{7})[\s.-]?[A-Z])(?![A-Z0-9])", re.I | re.ASCII)
_LETTERS = "TRWAGMYFPDXBNJZSQVHLCKE"


def redact_dni_nie(value):
    if not isinstance(value, str):
        return value

    def replace(match):
        compact = re.sub(r"[\s.-]", "", match[1]).upper()
        number = compact[:-1]
        if number[0] in "XYZ":
            number = str("XYZ".index(number[0])) + number[1:]
        return "[ocult]" if _LETTERS[int(number) % 23] == compact[-1] else match[0]

    return _PATTERN.sub(replace, value)


def redact_dataframe(dataframe):
    return dataframe.apply(lambda column: column.map(redact_dni_nie))
