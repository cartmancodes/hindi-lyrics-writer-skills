"""Importing this module puts the skill's scripts folder first on sys.path."""
from __future__ import annotations

import os
import sys

SCRIPTS = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "skills",
    "hindi-lyrics-writer",
    "scripts",
)

if sys.path[:1] != [SCRIPTS]:
    sys.path.insert(0, SCRIPTS)
