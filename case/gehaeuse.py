"""
AIOC-Gehaeuse fuer die Variante k1-aioc-sgm2036 (Platine 26,0 x 31,5 mm, 1,6 mm dick)
=====================================================================================
Parametrisches FreeCAD-Skript. Aufruf:

    "C:/Program Files/FreeCAD 1.1/bin/FreeCADCmd.exe" gehaeuse.py

Erzeugt im gleichen Ordner:
    AIOC_CASE_BOTTOM.stl   Unterschale (Boden unten, druckfertig)
    AIOC_CASE_TOP.stl      Deckel (Deckflaeche unten, druckfertig)
    AIOC_CASE.FCStd        FreeCAD-Datei zum Weiterbearbeiten

Koordinaten: u = X - 98.5, v = Y - 80.0 aus der KiCad-Platine, gespiegelt in Y
(Modell-Y = -v), Z = 0 ist die Unterseite des Gehaeuses.

Oeffnungen: USB-C an der Stirnseite (J1), Kabelschlitz hinten fuer die
RADIO-*-Loetpads, Fenster im Deckel ueber den LEDs D1/D2.
Der Programmierstecker J2 bleibt geschlossen - zum Flashen Deckel abnehmen
(oder DFU ueber USB benutzen).
"""

import math

import FreeCAD as App
import Part
from FreeCAD import Vector

# ---------------------------------------------------------------- Parameter ---
BOARD_U = 26.0          # Platinenbreite (breiter Teil)
BOARD_V = 31.5          # Platinenlaenge
WALL = 1.5              # Wandstaerke
CLR = 0.30              # Spiel Platine -> Wand
LEDGE = 0.8             # Auflagekante unter der Platine
FLOOR_T = 1.4           # Bodenplatte
GAP_UNDER = 0.6         # Luft unter der Platine (Loetstellen unten)
PCB_T = 1.6             # Platinendicke
TOP_CLEAR_MIN = 4.4     # Luft ueber der Platine ohne Stecker (USB-C braucht 3,4)
LID_T = 1.4             # Deckelstaerke
RIM_T = 1.2             # Dicke des Deckelrands
RIM_H = 1.6             # Hoehe des Deckelrands
RIM_CLR = 0.10          # Spiel Deckelrand -> Wand
RIB_PROT = 0.10         # Ueberstand der Rastrippen (Presssitz)

# --- Klinkenstecker (TRS, direkt auf die RADIO-*-Pads geloetet) --------------
# Die Stecker stehen aus der rechten Laengsseite (u = 26) heraus. Pro Stecker:
#   (v_Mitte in mm ab USB-Kante, Bohrungsdurchmesser in mm)
# v wird von der Stirnseite (USB, v = 0) nach hinten gemessen.
JACKS = [
    (12.0, 6.2),        # hinterer Stecker (Pads R8/R9/C14, v ~ 12)
    (28.0, 6.2),        # vorderer Stecker (Pads C13/R12/R13, v ~ 28)
]
JACK_AXIS = 2.5         # Hoehe der Steckerachse ueber der Platinenoberkante
JACK_BODY_D = 8.0       # groesster Durchmesser des Steinkoerpers (Platzbedarf)
JACK_WEB_TOP = 1.5      # Wand bleibt ueber der oberen Bohrungskante stehen
CABLE_SLOT = False      # Kabelschlitz in der Rueckwand (bei TRS-Steckern unnoetig)

# Hoehe: das Gehaeuse muss die Steckoerper aufnehmen und ueber der oberen
# Bohrungskante noch Wand stehen lassen.
if JACKS:
    _jack_top = JACK_AXIS + max(d for _, d in JACKS) / 2.0
    TOP_CLEAR = max(TOP_CLEAR_MIN, JACK_AXIS + JACK_BODY_D / 2.0 + 0.5,
                    _jack_top + JACK_WEB_TOP)
else:
    TOP_CLEAR = TOP_CLEAR_MIN

H_WALL = FLOOR_T + GAP_UNDER + PCB_T + TOP_CLEAR
Z_BOARD = FLOOR_T + GAP_UNDER + PCB_T                   # Platinenoberkante
H_TOTAL = H_WALL + LID_T

OUT_W = BOARD_U + 2 * WALL                              # 29.0
OUT_V = BOARD_V + 2 * WALL                              # 34.5

# Offsets relativ zum Platinenumriss
OFF_OUT = WALL              # Aussenwand
OFF_CAV = CLR               # Innenwand / Deckelrand-Aussenkante - RIM_CLR
OFF_RIM = CLR - RIM_CLR     # Deckelrand aussen
OFF_LEDGE = CLR - LEDGE     # Auflagekante innen (untergreift die Platine)


# ------------------------------------------------------------------ Umriss ---
def board_wire():
    """Platinenumriss aus Edge.Cuts, (u,v) -> (X, -Y)."""
    def P(u, v):
        return Vector(u, -v, 0)

    e = [
        Part.LineSegment(P(0, 0), P(6.25, 0)).toShape(),          # Stirnseite links
        Part.LineSegment(P(6.25, 0), P(7.5, 0)).toShape(),        # doppeltes Segment aus DRC
        Part.LineSegment(P(7.5, 0), P(19.75, 0)).toShape(),       # Stirnseite rechts
        Part.Arc(P(19.75, 0), P(20.63, 0.37), P(21.0, 1.25)).toShape(),   # r 1,25
        Part.LineSegment(P(21.0, 1.25), P(21.0, 9.0)).toShape(),  # schmale Flanke
        Part.LineSegment(P(21.0, 9.0), P(23.25, 11.25)).toShape(),  # 45-Grad-Schraege
        Part.LineSegment(P(23.25, 11.25), P(25.5, 11.25)).toShape(),
        Part.Arc(P(25.5, 11.25), P(25.85, 11.40), P(26.0, 11.75)).toShape(),  # r 0,5
        Part.LineSegment(P(26.0, 11.75), P(26.0, 31.0)).toShape(),
        Part.Arc(P(26.0, 31.0), P(25.85, 31.35), P(25.5, 31.5)).toShape(),    # r 0,5
        Part.LineSegment(P(25.5, 31.5), P(0, 31.5)).toShape(),     # Rueckseite
        Part.LineSegment(P(0, 31.5), P(0, 0)).toShape(),           # linke Flanke
    ]
    return Part.Wire(e)


WIRE = board_wire()


def face_at(offset):
    """Flaeche = Platinenumriss, um `offset` nach aussen versetzt."""
    if abs(offset) < 1e-9:
        return Part.Face(WIRE)
    return Part.Face(WIRE.makeOffset2D(offset, 0, False, False))


def ring(off_out, off_in):
    return face_at(off_out).cut(face_at(off_in))


def prism(face, z0, h):
    return face.extrude(Vector(0, 0, h)).translate(Vector(0, 0, z0))


def box(x0, x1, y0, y1, z0, z1):
    """Box in Modellkoordinaten (X = u, Y = -v)."""
    return Part.makeBox(x1 - x0, y1 - y0, z1 - z0,
                        Vector(min(x0, x1), min(y0, y1), z0))


def ubox(u0, u1, v0, v1, z0, z1):
    """Box in (u,v)-Koordinaten."""
    return box(u0, u1, -v1, -v0, z0, z1)


# --------------------------------------------------------------- Unterschale ---
def make_bottom():
    body = prism(face_at(OFF_OUT), 0, H_WALL)

    # Innenraum ausraeumen (ab Bodenplatte nach oben)
    cavity = prism(face_at(OFF_CAV), FLOOR_T, H_WALL - FLOOR_T)
    body = body.cut(cavity)

    # Auflagekante, auf der die Platine liegt
    ledge = prism(ring(OFF_CAV, OFF_LEDGE), FLOOR_T, GAP_UNDER)
    body = body.fuse(ledge)

    # USB-C-Fenster an der Stirnseite (J1: u 8,53..17,47, Oberkante 3,4 mm ueber Platine).
    # Nach oben offen, damit die bestueckte Platine von oben eingelegt werden kann.
    body = body.cut(ubox(8.30, 17.70, -2.0, 0.8, Z_BOARD + 0.45, H_WALL + 1.0))

    # Klinkenstecker: runde Bohrung + Schlitz nach oben (Montage von oben).
    for v_mitte, d in JACKS:
        z_achse = Z_BOARD + JACK_AXIS
        body = body.cut(Part.makeCylinder(
            d / 2.0, WALL + 1.2,
            Vector(BOARD_U + CLR - 0.4, -v_mitte, z_achse), Vector(1, 0, 0)))
        body = body.cut(ubox(BOARD_U + CLR - 0.4, BOARD_U + WALL + 0.6,
                             v_mitte - d / 2.0, v_mitte + d / 2.0,
                             z_achse, H_WALL + 1.0))

    # optional: Kabelschlitz hinten (bei TRS-Steckern nicht noetig)
    if CABLE_SLOT:
        body = body.cut(ubox(17.0, 25.0, 31.0, 33.5, FLOOR_T, FLOOR_T + 2.8))

    return body


# -------------------------------------------------------------------- Deckel ---
def make_top():
    plate = prism(face_at(OFF_OUT), H_WALL, LID_T)
    rim = prism(ring(OFF_RIM, OFF_RIM - RIM_T), H_WALL - RIM_H, RIM_H)
    lid = plate.fuse(rim)

    # Rastrippen (Presssitz) je 3 mm breit, in der Mitte jeder Wand
    rib_z0, rib_z1 = H_WALL - RIM_H + 0.5, H_WALL - 0.3
    ribs = [
        ubox(-0.20 - RIB_PROT, -0.20, 14.25, 17.25, rib_z0, rib_z1),   # links
        ubox(26.20, 26.20 + RIB_PROT, 18.0, 21.0, rib_z0, rib_z1),     # rechts
        ubox(11.5, 14.5, -0.20 - RIB_PROT, -0.20, rib_z0, rib_z1),     # Stirnseite
        ubox(11.5, 14.5, 31.70, 31.70 + RIB_PROT, rib_z0, rib_z1),     # Rueckseite
    ]
    for r in ribs:
        lid = lid.fuse(r)

    # Sichtfenster ueber den LEDs D1 (gruen, v 23,55) und D2 (rot, v 25,05)
    lid = lid.cut(ubox(6.05, 7.95, 22.75, 25.55, H_WALL, H_TOTAL + 1))

    # Aussparung auf der Unterseite fuer eine Diffusorscheibe
    lid = lid.cut(ubox(4.90, 9.10, 22.05, 26.25, H_WALL - 0.7, H_WALL + 0.01))

    return lid


# ------------------------------------------------------------------- Ausgabe ---
def report(name, shape):
    bb = shape.BoundBox
    print("%-10s Solids=%d  gueltig=%s  Volumen=%.0f mm3" %
          (name, len(shape.Solids), shape.isValid(), shape.Volume))
    print("           X %.2f..%.2f   Y %.2f..%.2f   Z %.2f..%.2f" %
          (bb.XMin, bb.XMax, bb.YMin, bb.YMax, bb.ZMin, bb.ZMax))


def to_binary_stl(path, decimals=4):
    """FreeCAD schreibt ASCII-STL; hier in binaeres STL umwandeln (kleiner, ueberall lesbar)."""
    import struct

    txt = open(path, "r", encoding="latin1").read()
    verts = []
    for line in txt.splitlines():
        parts = line.split()
        if parts and parts[0] == "vertex":
            verts.append(tuple(round(float(x), decimals) for x in parts[1:4]))
    if not verts or len(verts) % 3:
        raise ValueError("STL nicht lesbar: %s" % path)

    out = bytearray(b"AIOC case, generated by gehaeuse.py".ljust(80, b" "))
    out += struct.pack("<I", len(verts) // 3)
    for i in range(0, len(verts), 3):
        a, b, c = verts[i], verts[i + 1], verts[i + 2]
        u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]]
        v = [c[0] - a[0], c[1] - a[1], c[2] - a[2]]
        n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
        ln = (n[0] ** 2 + n[1] ** 2 + n[2] ** 2) ** 0.5 or 1.0
        out += struct.pack("<3f", n[0] / ln, n[1] / ln, n[2] / ln)
        for p in (a, b, c):
            out += struct.pack("<3f", *p)
        out += b"\x00\x00"
    open(path, "wb").write(out)


def main():
    print("Platine %.1f x %.1f mm, Gehaeuse %.1f x %.1f x %.1f mm" %
          (BOARD_U, BOARD_V, OUT_W, OUT_V, H_TOTAL))
    bottom = make_bottom()
    top = make_top()
    report("BOTTOM", bottom)
    report("TOP", top)

    bottom.exportStl("AIOC_CASE_BOTTOM.stl")
    top.exportStl("AIOC_CASE_TOP.stl")
    to_binary_stl("AIOC_CASE_BOTTOM.stl")
    to_binary_stl("AIOC_CASE_TOP.stl")

    doc = App.newDocument("AIOC_CASE")
    doc.addObject("Part::Feature", "Bottom").Shape = bottom
    doc.addObject("Part::Feature", "Top").Shape = top
    doc.recompute()
    doc.saveAs("AIOC_CASE.FCStd")
    print("geschrieben: AIOC_CASE_BOTTOM.stl, AIOC_CASE_TOP.stl, AIOC_CASE.FCStd")


import os

# Beim Import als Bibliothek (Pruefskript) nicht bauen
if os.environ.get("AIOC_CASE_LIB") != "1":
    main()
