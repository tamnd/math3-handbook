"""Tick labels that stay readable where curves cross them: a white halo behind each, and a way to move one."""


def halo_ticks(*canvases, moves=None, every=False):
    """Give every tick label (footnotesize) of the canvases a halo. moves maps a label text, such as "-1", to a new
    position name, such as "below left", for the labels that a curve passes through; a key "x:-1" or "y:-1" moves
    the label on one axis only. With every, all the labels get a halo, the axis names too."""
    moves = moves or {}
    for c in canvases:
        for it in c.items:
            if it["kind"] == "label" and (every or it.get("size") == "footnotesize"):
                it["halo"] = True
                t = it["text"].strip("$")
                key = ("y:" if it["pos"] == "left" else "x:") + t
                if key in moves or t in moves:
                    it["pos"] = moves.get(key, moves.get(t))
