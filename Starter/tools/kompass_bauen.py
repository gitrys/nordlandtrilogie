"""Zeichnet die Kompasse der beiden Beispiel-Mods und packt sie als COMPASS (NVF Typ 2, PowerPacker 2.0).

Aufruf im Ordner Starter: python3 tools/kompass_bauen.py
"""
import math
import struct
from pathlib import Path

EFF = (9, 10, 11, 11)  # Bits fuer die Entfernung bei Laenge 2, 3, 4 und ab 5


def pack(daten):
    """PowerPacker 2.0. Der Entpacker arbeitet von hinten nach vorne, deshalb wird umgedreht."""
    s, bits, literale, i = daten[::-1], [], [], 0

    def schreibe(wert, anzahl):
        bits.extend(wert >> k & 1 for k in reversed(range(anzahl)))

    def schreibe_literale():
        bits.append(0)
        rest = len(literale) - 1
        while rest >= 3:
            schreibe(3, 2)
            rest -= 3
        schreibe(rest, 2)
        for wert in literale:
            schreibe(wert, 8)
        literale.clear()

    while i < len(s):
        laenge, abstand = 0, 0
        for a in range(min(i, 512)):  # 512 passt in jede der Bitbreiten aus EFF
            n = 0
            while i + n < len(s) and s[i + n] == s[i + n - a - 1]:
                n += 1
            if n > laenge:
                laenge, abstand = n, a
        if laenge < 2:
            literale.append(s[i])
            i += 1
            continue
        if literale:
            schreibe_literale()
        else:
            bits.append(1)
        if laenge < 5:
            schreibe(laenge - 2, 2)
            schreibe(abstand, EFF[laenge - 2])
        else:
            schreibe(3, 2)
            kurz = abstand < 128
            schreibe(0 if kurz else 1, 1)
            schreibe(abstand, 7 if kurz else EFF[3])
            rest = laenge - 5
            while rest >= 7:
                schreibe(7, 3)
                rest -= 7
            schreibe(rest, 3)
        i += laenge
    if literale:
        schreibe_literale()

    fuell = -len(bits) % 32
    bits = [0] * fuell + bits
    gepackt = bytes(sum(bits[j + k] << k for k in range(8)) for j in range(0, len(bits), 8))
    return b"PP20" + bytes(EFF) + gepackt[::-1] + len(s).to_bytes(3, "big") + bytes([fuell])


W, H = 52, 22
HELL, GOLD, DUNKELGOLD, BRAUN = 0xDA, 0xDB, 0xDD, 0xDE
SCHWARZ, DUNKEL, ROT, WEISS, GRAU = 0xEF, 0xED, 0xC8, 0xFF, 0xE5
SCHRIFT = {
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", ".###."],
    "S": [".####", "#....", ".###.", "....#", "####."],
    "W": ["#...#", "#...#", "#.#.#", "##.##", "#...#"],
}
RICHTUNGEN = "NOSW"  # Reihenfolge der vier Bilder, gleich gs_viewdir


def buchstabe(bild, zeichen, x, y, farbe, gross=1):
    for zy, zeile in enumerate(SCHRIFT[zeichen]):
        for zx, p in enumerate(zeile):
            if p == "#":
                for a in range(gross):
                    for b in range(gross):
                        bild[y + zy * gross + b][x + zx * gross + a] = farbe


def windrose(blick):
    """Flach liegende Scheibe mit Nadel, die rote Haelfte zeigt nach Norden."""
    bild = [[0] * W for _ in range(H)]
    mx, my = 25.5, 10.5
    for y in range(H):
        for x in range(W):
            r = math.hypot((x - mx) / 23.5, (y - my) / 10.6)
            if r <= 1:
                bild[y][x] = SCHWARZ if r > 0.95 else HELL if r > 0.88 else GOLD if r > 0.80 else DUNKELGOLD if r > 0.74 else DUNKEL
    winkel = math.radians(-90 * blick)
    sx, sy = math.sin(winkel), -math.cos(winkel)
    for y in range(H):
        for x in range(W):
            u, v = (x - mx) / 23.5, (y - my) / 10.6
            laengs, quer = u * sx + v * sy, abs(-u * sy + v * sx)
            if abs(laengs) < 0.72 and quer < 0.20 * (1 - abs(laengs) / 0.72) + 0.02:
                bild[y][x] = ROT if laengs > 0 else WEISS
    return bild


def schild(blick):
    """Schild mit der Blickrichtung in der Mitte und den Nachbarrichtungen links und rechts."""
    bild = [[0] * W for _ in range(H)]
    for y in range(4, H):
        for x in range(1, W - 1):
            rand = x in (1, W - 2) or y in (4, H - 1)
            bild[y][x] = GOLD if rand else SCHWARZ
    for x, y in ((1, 4), (W - 2, 4), (1, H - 1), (W - 2, H - 1)):
        bild[y][x] = 0
    buchstabe(bild, RICHTUNGEN[blick], 21, 8, HELL, 2)
    buchstabe(bild, RICHTUNGEN[(blick - 1) % 4], 6, 10, GRAU)
    buchstabe(bild, RICHTUNGEN[(blick + 1) % 4], 41, 10, GRAU)
    return bild


def nvf(zeichne):
    teile = [pack(bytes(p for zeile in zeichne(b) for p in zeile)) for b in range(4)]
    return struct.pack("<bhhh4I", 2, 4, W, H, *map(len, teile)) + b"".join(teile)


if __name__ == "__main__":
    mods = Path(__file__).resolve().parent.parent / "mods"
    for name, zeichne in (("kompass_windrose", windrose), ("kompass_schild", schild)):
        daten = nvf(zeichne)
        assert len(daten) <= 2167, "groesser als das Original"
        (mods / name / "dateien" / "COMPASS").write_bytes(daten)
        print(name, len(daten), "Bytes")
