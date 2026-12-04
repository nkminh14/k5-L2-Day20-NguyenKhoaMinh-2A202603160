#!/usr/bin/env python3
"""Task 3 & Task 6: Self-check video annotation tracks against QCV-21..24."""

import argparse
import math
import xml.etree.ElementTree as ET
from pathlib import Path


def parse_points(pts_str: str) -> list[tuple[float, float]]:
    pts: list[tuple[float, float]] = []
    for pair in pts_str.strip().split(";"):
        if "," in pair:
            x_s, y_s = pair.split(",", 1)
            pts.append((float(x_s), float(y_s)))
    return pts


def shape_center(elem: ET.Element) -> tuple[float, float]:
    if elem.tag == "box":
        return (
            0.5 * (float(elem.attrib["xtl"]) + float(elem.attrib["xbr"])),
            0.5 * (float(elem.attrib["ytl"]) + float(elem.attrib["ybr"])),
        )
    pts = parse_points(elem.attrib.get("points", ""))
    if not pts:
        return (0.0, 0.0)
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def main() -> int:
    parser = argparse.ArgumentParser(description="Check a CVAT video 1.1 XML file for QCV-21..24 issues.")
    parser.add_argument("--xml", required=True, help="Path to CVAT for video 1.1 XML")
    parser.add_argument("--jitter-px", type=float, default=10.0, help="Spike threshold in px for QCV-23 (default 10)")
    args = parser.parse_args()

    root = ET.parse(Path(args.xml)).getroot()
    findings: list[tuple[str, str, str]] = []
    track_spans: list[tuple[str, str, int, int, tuple[float, float], tuple[float, float]]] = []

    for tr in root.findall("track"):
        tid = tr.attrib.get("id", "?")
        label = tr.attrib.get("label", "?")
        active: list[tuple[int, tuple[float, float], str]] = []

        for ch in tr:
            if ch.tag not in ("box", "polygon", "polyline"):
                continue
            if ch.attrib.get("outside", "0") == "1":
                continue
            fid = int(ch.attrib["frame"])
            attrs = {a.attrib["name"]: (a.text or "").strip() for a in ch.findall("attribute")}
            attr_sig = "|".join(f"{k}={v}" for k, v in sorted(attrs.items()))
            active.append((fid, shape_center(ch), attr_sig))

        active.sort(key=lambda x: x[0])
        if not active:
            continue

        if len(active) == 1 and active[0][0] not in (0, 19):
            findings.append(("QCV-24", f"track={tid} ({label})", f"Track chỉ tồn tại 1 frame giữa chừng (frame {active[0][0]})."))

        for i in range(1, len(active)):
            f_prev, _, _ = active[i - 1]
            f_curr, _, _ = active[i]
            if f_curr - f_prev > 1:
                findings.append(("QCV-24", f"track={tid} ({label})", f"Track ngắt quãng từ frame {f_prev} đến {f_curr} (nên dùng occluded=1 thay vì tắt/bật outside)."))

        for i in range(1, len(active) - 1):
            f_prev, c_prev, a_prev = active[i - 1]
            f_curr, c_curr, a_curr = active[i]
            f_next, c_next, a_next = active[i + 1]
            if f_curr - f_prev == 1 and f_next - f_curr == 1:
                if a_prev == a_next and a_curr != a_prev:
                    findings.append(("QCV-22", f"track={tid} ({label}) frame={f_curr}", f"Flicker thuộc tính: '{a_prev}' -> '{a_curr}' -> '{a_next}'."))
                mid_x, mid_y = 0.5 * (c_prev[0] + c_next[0]), 0.5 * (c_prev[1] + c_next[1])
                spike = math.hypot(c_curr[0] - mid_x, c_curr[1] - mid_y)
                if spike > args.jitter_px:
                    findings.append(("QCV-23", f"track={tid} ({label}) frame={f_curr}", f"Tâm hình nhảy lệch quỹ đạo {spike:.1f} px (> {args.jitter_px} px)."))

        track_spans.append((tid, label, active[0][0], active[-1][0], active[0][1], active[-1][1]))

    for i in range(len(track_spans)):
        t1, l1, _, end1, _, c_end1 = track_spans[i]
        for j in range(len(track_spans)):
            if i == j:
                continue
            t2, l2, start2, _, c_start2, _ = track_spans[j]
            if l1 == l2 and 1 <= (start2 - end1) <= 3 and math.hypot(c_start2[0] - c_end1[0], c_start2[1] - c_end1[1]) <= 25.0:
                findings.append(("QCV-21", f"track={t1}->{t2} ({l1})", f"Nghi ngờ ID switch: track {t1} kết thúc ở f{end1} sát vị trí track {t2} mở mới ở f{start2}."))

    if not findings:
        print(f"[OK] {args.xml}: Không phát hiện cảnh báo tự động QCV-21..24.")
        return 0

    print(f"[WARN] {args.xml}: Phát hiện {len(findings)} điểm cần rà soát:")
    for code, loc, msg in findings:
        print(f"  - [{code}] {loc}: {msg}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
