"""Draait de bestaande overdrachtstests met een Omnipod 5-podtype (alleen in de CI-kopie)."""
from pathlib import Path
p = Path("OmnipodKit/OmniTests/DeviceHandoffTests.swift")
s = p.read_text()
OLD = 'bleIdentifier: "0B1D2C3E-0000-4000-8000-00000000A001")'
assert "dashType" in s and OLD in s
s = s.replace("dashType", "omnipod5Type")
s = s.replace(OLD, OLD[:-1] + ", signingKey: Data(repeating: 0x11, count: 32))", 1)
p.write_text(s)
