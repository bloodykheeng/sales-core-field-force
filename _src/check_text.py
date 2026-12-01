"""Find text that does not fit: past the screen's edge, or running into another text on the same line.

    python check_text.py            # every screen
    python check_text.py m02 w01    # only screens whose function name contains one of these

Run it after changing copy; build.py runs it too and prints what it finds. Text is measured with the real font
(kit.tw), the same way the screens place it.
"""
from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import kit  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")  # screen text holds ✓ and · (Windows consoles default to cp1252)

_records: list = []
_boxes: list = []
_orig_text = kit.SVG.text
_orig_rect = kit.SVG.rect


def _recording_rect(self, x, y, w, h, fill=kit.CARD, rx=0, stroke=None, sw=1, name=None, op=None, dash=None,
                    shadow=None):
    # Boxes text can sit in: cards, chips, buttons, fields (not thin bars or full-screen backgrounds).
    if w >= 24 and h >= 16 and not (w >= self.w - 1 and h >= self.h - 1):
        _boxes.append((x, y, x + w, y + h))
    return _orig_rect(self, x, y, w, h, fill, rx, stroke, sw, name, op, dash, shadow)


def _recording_text(self, x, y, s, size=14, weight=400, fill=kit.INK, anchor="start", name=None, op=None,
                    spacing=None, maxw=None, italic=False):
    w = _orig_text(self, x, y, s, size, weight, fill, anchor, name, op, spacing, maxw, italic)
    left = x - w if anchor == "end" else x - w / 2 if anchor == "middle" else x
    _records.append((left, left + w, y, size, str(s)))
    return w


def check(fns) -> list[str]:
    """Build each screen with text recording on; return one line per problem."""
    kit.SVG.text = _recording_text
    kit.SVG.rect = _recording_rect
    problems = []
    try:
        for fn in fns:
            _records.clear()
            _boxes.clear()
            screen = fn()
            title = screen.title
            for left, right, y, size, s in _records:
                if left < 2 or right > screen.w - 2:
                    problems.append(f"{title}: off the edge ({left:.0f} to {right:.0f} of {screen.w}): {s[:60]!r}")
                    continue
                # The smallest box the text starts in; the text must end inside it too.
                inside = [b for b in _boxes if b[0] <= left + 1 and b[2] > left + 1 and b[1] <= y - size * 0.7
                          and b[3] >= y]
                if inside:
                    box = min(inside, key=lambda b: (b[2] - b[0]) * (b[3] - b[1]))
                    if right > box[2] + 1:
                        problems.append(f"{title}: out of its box by {right - box[2]:.0f}px at y={y:.0f}: {s[:60]!r}")
                        continue
                # Running into a small box it does not start in (a button, a chip): seen 1 Dec 2026, a visit
                # line ran under the Check out button.
                for b in _boxes:
                    small = (b[2] - b[0]) < 400
                    starts_in = b[0] <= left + 1 and b[2] > left + 1
                    same_band = b[1] < y - 2 and b[3] > y - size * 0.6
                    if small and not starts_in and same_band and b[0] > left and right - b[0] > 3:
                        problems.append(f"{title}: runs {right - b[0]:.0f}px into a box at y={y:.0f}: {s[:60]!r}")
                        break
            rows = sorted(_records, key=lambda r: (round(r[2]), r[0]))
            for i, a in enumerate(rows):
                for b in rows[i + 1:]:
                    if abs(b[2] - a[2]) > 2:
                        break
                    overlap = min(a[1], b[1]) - max(a[0], b[0])
                    if overlap > 3 and a[4] != b[4]:
                        problems.append(f"{title}: overlap {overlap:.0f}px at y={a[2]:.0f}: "
                                        f"{a[4][:40]!r} / {b[4][:40]!r}")
    finally:
        kit.SVG.text = _orig_text
        kit.SVG.rect = _orig_rect
    return problems


def all_screens():
    import mobile
    import web
    import web2
    fns = list(web.SCREENS) + list(web2.SCREENS) + list(mobile.SCREENS)
    try:
        import sectors
        fns += list(sectors.SCREENS)
    except ImportError:
        pass
    return fns


if __name__ == "__main__":
    only = sys.argv[1:]
    fns = [f for f in all_screens() if not only or any(o in f.__name__ for o in only)]
    found = check(fns)
    print("\n".join(found) if found else "No text problems.")
    print(f"{len(fns)} screens checked, {len(found)} problems")
