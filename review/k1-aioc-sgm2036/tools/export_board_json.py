"""Board-Geometrie als JSON fuer das interaktive Bestueckungs-Tool."""
import json
import math
import pcbnew

BRD = r"D:/Hamradio/AIOC/kicad/k1-aioc-sgm2036/k1-aioc-sgm2036.kicad_pcb"
OUT = r"D:/Hamradio/AIOC/review/k1-aioc-sgm2036/tools/board.json"
mm = lambda v: round(v / 1e6, 3)
b = pcbnew.LoadBoard(BRD)

W = lambda p: [mm(p.x), mm(p.y)]

# ---------- Platinenumriss
outline = []
for d in b.GetDrawings():
    if d.GetLayer() != pcbnew.Edge_Cuts or d.GetClass() != "PCB_SHAPE":
        continue
    st = d.GetShape()
    if st == pcbnew.SHAPE_T_SEGMENT:
        outline.append([W(d.GetStart()), W(d.GetEnd())])
    elif st == pcbnew.SHAPE_T_ARC:
        c, r = d.GetCenter(), d.GetRadius()
        a0 = d.GetArcAngleStart().AsDegrees()
        a1 = a0 + d.GetArcAngle().AsDegrees()
        pts = [[mm(c.x) + mm(r) * math.cos(math.radians(a)), mm(c.y) + mm(r) * math.sin(math.radians(a))]
               for a in [a0 + (a1 - a0) * i / 12 for i in range(13)]]
        outline += [[pts[i], pts[i + 1]] for i in range(12)]
    elif st == pcbnew.SHAPE_T_POLY:
        pts = [W(p) for p in d.GetPolyShape().Outline(0).CPoints()]
        outline += [[pts[i], pts[(i + 1) % len(pts)]] for i in range(len(pts))]


def ringe(segs):
    """Segmente zu geschlossenen Konturen verketten (fuer die Flaechenfuellung)."""
    def k(p):
        return (round(p[0], 3), round(p[1], 3))
    rest = list(segs)
    out = []
    while rest:
        start = rest.pop(0)
        ring = [start[0], start[1]]
        while True:
            cur = k(ring[-1])
            if cur == k(ring[0]) and len(ring) > 2:
                break
            hit = None
            for i, s2 in enumerate(rest):
                if k(s2[0]) == cur:
                    hit = (i, s2[1]); break
                if k(s2[1]) == cur:
                    hit = (i, s2[0]); break
            if hit is None:
                break
            rest.pop(hit[0])
            ring.append(hit[1])
        out.append(ring)
    return out


def silks(generator, name="F.SilkS"):
    """Linien/Kreise aus Silkscreen einsammeln."""
    lines, circles, rects = [], [], []
    for g in generator:
        if g.GetLayer() != pcbnew.F_SilkS or g.GetClass() != "PCB_SHAPE":
            continue
        st = g.GetShape()
        if st == pcbnew.SHAPE_T_SEGMENT:
            lines.append([W(g.GetStart()), W(g.GetEnd())])
        elif st == pcbnew.SHAPE_T_RECT:
            p = [W(c) for c in (g.GetStart(), pcbnew.VECTOR2I(g.GetEnd().x, g.GetStart().y),
                                g.GetEnd(), pcbnew.VECTOR2I(g.GetStart().x, g.GetEnd().y))]
            rects.append(p)
        elif st == pcbnew.SHAPE_T_CIRCLE:
            circles.append([W(g.GetCenter()), mm(g.GetRadius())])
        elif st == pcbnew.SHAPE_T_ARC:
            c, r = g.GetCenter(), g.GetRadius()
            a0 = g.GetArcAngleStart().AsDegrees()
            a1 = a0 + g.GetArcAngle().AsDegrees()
            pts = [[mm(c.x) + mm(r) * math.cos(math.radians(a)), mm(c.y) + mm(r) * math.sin(math.radians(a))]
                   for a in [a0 + (a1 - a0) * i / 10 for i in range(11)]]
            lines += [[pts[i], pts[i + 1]] for i in range(10)]
    return {"lines": lines, "circles": circles, "rects": rects}


PAD_SHAPE = {0: "rect", 1: "circle", 2: "oval", 3: "trap", 4: "roundrect", 5: "chamfer", 6: "custom"}

fps = []
for f in b.GetFootprints():
    ref = f.GetReference()
    if ref.startswith("REF"):
        continue
    pos = f.GetPosition()
    pads = []
    for pad in f.Pads():
        if not (pad.IsOnLayer(pcbnew.F_Cu) or pad.IsOnLayer(pcbnew.B_Cu)):
            continue
        p = pad.GetPosition()
        s = pad.GetSize()
        d = pad.GetDrillSize()
        pads.append({
            "n": pad.GetNumber(), "x": mm(p.x), "y": mm(p.y),
            "w": mm(s.x), "h": mm(s.y), "rot": round(pad.GetOrientationDegrees(), 1),
            "shape": PAD_SHAPE.get(int(pad.GetShape()), "rect"),
            "drill": mm(d.x) if d.x else 0,
            "net": pad.GetNetname(),
            "side": "B" if pad.IsOnLayer(pcbnew.B_Cu) and not pad.IsOnLayer(pcbnew.F_Cu) else "F",
        })
    bb = f.GetBoundingBox(False, False)
    try:
        cy = f.GetCourtyard(pcbnew.F_CrtYd)
        court = ([[mm(cy.COutline(0).CPoint(i).x), mm(cy.COutline(0).CPoint(i).y)]
                  for i in range(cy.COutline(0).PointCount())] if cy.OutlineCount() else None)
    except Exception:
        court = None
    fps.append({
        "ref": ref, "val": f.GetValue(), "fp": str(f.GetFPID().GetLibItemName()),
        "x": mm(pos.x), "y": mm(pos.y), "rot": round(f.GetOrientationDegrees(), 1),
        "bbox": [mm(bb.GetX()), mm(bb.GetY()), mm(bb.GetWidth()), mm(bb.GetHeight())],
        "court": court, "pads": pads, "silk": silks(generator=f.GraphicalItems()),
        "npads": len(list(f.Pads())),
    })

tracks = []
for t in b.GetTracks():
    if t.GetClass() == "PCB_VIA":
        p = t.GetPosition()
        try:
            wv = mm(t.GetWidth(pcbnew.F_Cu))
        except Exception:
            wv = 0.6
        tracks.append({"t": "via", "x": mm(p.x), "y": mm(p.y), "w": wv,
                       "d": mm(t.GetDrillValue()), "net": t.GetNetname()})
    else:
        tracks.append({"t": "seg", "a": W(t.GetStart()), "b": W(t.GetEnd()), "w": mm(t.GetWidth()),
                       "l": "B" if t.GetLayer() == pcbnew.B_Cu else "F", "net": t.GetNetname()})

data = {
    "board": {"w": round(max(p[0] for s in outline for p in s) - min(p[0] for s in outline for p in s), 2),
              "h": round(max(p[1] for s in outline for p in s) - min(p[1] for s in outline for p in s), 2),
              "x0": min(p[0] for s in outline for p in s), "y0": min(p[1] for s in outline for p in s)},
    "outline": outline, "boardSilk": silks(b.GetDrawings()), "fps": fps, "tracks": tracks,
    "loops": ringe(outline),
}
with open(OUT, "w", encoding="utf-8") as fh:
    json.dump(data, fh, separators=(",", ":"))
print("Footprints:", len(fps), "| Pads:", sum(len(f["pads"]) for f in fps),
      "| Tracks:", len(tracks), "| Outline-Segmente:", len(outline))
import os
print("JSON:", round(os.path.getsize(OUT) / 1024, 1), "KB ->", OUT)
