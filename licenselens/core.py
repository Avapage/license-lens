"""License identification by fingerprint phrases from the license text.
Returns an SPDX identifier and a plain explanation of what it allows."""
from __future__ import annotations

import os
from dataclasses import dataclass

FINGERPRINTS = [
    ("Unlicense", ["this is free and unencumbered software released into the public domain"]),
    ("Apache-2.0", ["apache license", "version 2.0, january 2004"]),
    ("GPL-3.0", ["gnu general public license", "version 3, 29 june 2007"]),
    ("GPL-2.0", ["gnu general public license", "version 2, june 1991"]),
    ("LGPL-3.0", ["gnu lesser general public license", "version 3, 29 june 2007"]),
    ("MPL-2.0", ["mozilla public license version 2.0"]),
    ("BSD-3-Clause", ["redistribution and use in source and binary forms", "neither the name"]),
    ("BSD-2-Clause", ["redistribution and use in source and binary forms", "meet the following conditions"]),
    ("ISC", ["permission to use, copy, modify, and/or distribute this software for any purpose with or without fee"]),
    ("MIT", ["permission is hereby granted, free of charge", "the software is provided \"as is\""]),
]

SUMMARIES = {
    "MIT": "Permissive. Use, copy, modify, and sell freely; keep the copyright notice.",
    "BSD-2-Clause": "Permissive, like MIT, with a no endorsement by implication clause set.",
    "BSD-3-Clause": "Permissive; also forbids using the author's name to endorse derivatives.",
    "Apache-2.0": "Permissive, plus an express patent grant and a NOTICE file requirement.",
    "ISC": "Permissive, functionally equivalent to a simplified BSD or MIT license.",
    "GPL-3.0": "Strong copyleft. Derivatives must be shared under GPL-3.0 with source.",
    "GPL-2.0": "Strong copyleft, version 2. Derivatives must be shared under GPL with source.",
    "LGPL-3.0": "Weak copyleft. Libraries can be linked by non GPL code under conditions.",
    "MPL-2.0": "Weak copyleft at file level. Modified MPL files must stay MPL.",
    "Unlicense": "Public domain dedication. No conditions at all.",
    "UNKNOWN": "No known license fingerprint matched. Read the text before reusing anything.",
}


@dataclass
class Verdict:
    spdx: str
    summary: str
    matched: list[str]


def identify(text: str) -> Verdict:
    low = " ".join(text.lower().split())
    for spdx, phrases in FINGERPRINTS:
        if all(p in low for p in phrases):
            return Verdict(spdx, SUMMARIES[spdx], phrases)
    return Verdict("UNKNOWN", SUMMARIES["UNKNOWN"], [])


def identify_path(path: str) -> tuple[str, Verdict | None]:
    root = path
    if os.path.isfile(path):
        with open(path, encoding="utf-8", errors="ignore") as fh:
            return path, identify(fh.read())
    for name in ("LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "COPYING"):
        candidate = os.path.join(root, name)
        if os.path.isfile(candidate):
            with open(candidate, encoding="utf-8", errors="ignore") as fh:
                return candidate, identify(fh.read())
    return "", None
