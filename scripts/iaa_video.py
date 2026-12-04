#!/usr/bin/env python3
"""Task 4 & Task 6: Compute IAA metrics (F1, mean lane deviation px, Cohen's kappa, ID switch, flicker) on CVAT video 1.1 XML."""

import argparse
import csv
import math
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path


def parse_points(pts_str: str) -> list[tuple[float, float]]:
    out: list[tuple[float, float]] = []
    for pair in pts_str.strip().split(";"):
        if "," in pair:
            x_s, y_s = pair.split(",", 1)
            out.append((float(x_s), float(y_s)))
    return out


def point_to_seg_dist(px: float, py: float, x1: float, y1: float, x2: float, y2: float) -> float:
    dx, dy = x2 - x1, y2 - y1
    if dx == 0.0 and dy == 0.0:
        return math.hypot(px - x1, py - y1)
    t = max(0.0, min(1.0, ((px - x1) * dx + (py - y1) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - (x1 + t * dx), py - (y1 + t * dy))


def polyline_distance(p1: list[tuple[float, float]], p2: list[tuple[float, float]]) -> float:
    if not p1 or not p2:
        return 9999.0

    def avg_dir(pa: list[tuple[float, float]], pb: list[tuple[float, float]]) -> float:
        if len(pb) == 1:
            return sum(math.hypot(x - pb[0][0], y - pb[0][1]) for x, y in pa) / len(pa)
        dists = [
            min(point_to_seg_dist(x, y, pb[i][0], pb[i][1], pb[i + 1][0], pb[i + 1][1]) for i in range(len(pb) - 1))
            for x, y in pa
        ]
        return sum(dists) / len(dists)

    return 0.5 * (avg_dir(p1, p2) + avg_dir(p2, p1))


def shape_bbox(elem: ET.Element) -> tuple[float, float, float, float]:
    if elem.tag == "box":
        return (
            float(elem.attrib["xtl"]), float(elem.attrib["ytl"]),
            float(elem.attrib["xbr"]), float(elem.attrib["ybr"]),
        )
    pts = parse_points(elem.attrib.get("points", ""))
    if not pts:
        return (0.0, 0.0, 0.0, 0.0)
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    pad = 8.0 if elem.tag == "polyline" else 0.0
    return (min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad)


def bbox_iou(a: tuple[float, float, float, float], b: tuple[float, float, float, float]) -> float:
    ix1, iy1 = max(a[0], b[0]), max(a[1], b[1])
    ix2, iy2 = min(a[2], b[2]), min(a[3], b[3])
    inter = max(0.0, ix2 - ix1) * max(0.0, iy2 - iy1)
    if inter <= 0.0:
        return 0.0
    area_a = max(0.0, a[2] - a[0]) * max(0.0, a[3] - a[1])
    area_b = max(0.0, b[2] - b[0]) * max(0.0, b[3] - b[1])
    denom = area_a + area_b - inter
    return inter / denom if denom > 0 else 0.0


def parse_cvat_video(xml_path: Path) -> tuple[dict[int, list[dict]], int]:
    root = ET.parse(xml_path).getroot()
    by_frame: dict[int, list[dict]] = defaultdict(list)
    flicker_total = 0

    for tr in root.findall("track"):
        tid = tr.attrib.get("id", "")
        label = tr.attrib.get("label", "")
        seq: list[tuple[int, str]] = []
        for ch in tr:
            if ch.tag not in ("box", "polygon", "polyline"):
                continue
            if ch.attrib.get("outside", "0") == "1":
                continue
            fid = int(ch.attrib["frame"])
            attrs = {a.attrib["name"]: (a.text or "").strip() for a in ch.findall("attribute")}
            attr_sig = "|".join(f"{k}={v}" for k, v in sorted(attrs.items())) + f"|occ={ch.attrib.get('occluded', '0')}"
            seq.append((fid, attr_sig))
            by_frame[fid].append({
                "track_id": tid,
                "label": label,
                "tag": ch.tag,
                "bbox": shape_bbox(ch),
                "points": parse_points(ch.attrib.get("points", "")),
                "attr_sig": attr_sig,
            })
        seq.sort(key=lambda x: x[0])
        for i in range(1, len(seq) - 1):
            if seq[i - 1][1] == seq[i + 1][1] and seq[i][1] != seq[i - 1][1]:
                flicker_total += 1

    return by_frame, flicker_total


def cohens_kappa(pairs: list[tuple[str, str]]) -> float:
    n = len(pairs)
    if n == 0:
        return 1.0
    agree = sum(1 for a, b in pairs if a == b)
    p0 = agree / n
    ca = Counter(a for a, _ in pairs)
    cb = Counter(b for _, b in pairs)
    pe = sum((ca[k] / n) * (cb[k] / n) for k in set(ca).union(cb))
    if abs(1.0 - pe) < 1e-9:
        return 1.0 if p0 >= 1.0 - 1e-9 else 0.0
    return (p0 - pe) / (1.0 - pe)


def match_items(list1: list[dict], list2: list[dict]) -> list[tuple[dict, dict, float]]:
    candidates: list[tuple[float, int, int, float]] = []
    for i, a in enumerate(list1):
        for j, b in enumerate(list2):
            if a["label"] != b["label"]:
                continue
            if a["tag"] == "polyline" and b["tag"] == "polyline":
                dev = polyline_distance(a["points"], b["points"])
                if dev <= 15.0:
                    candidates.append((1.0 / (1.0 + dev), i, j, dev))
            else:
                iou = bbox_iou(a["bbox"], b["bbox"])
                if iou >= 0.5:
                    candidates.append((iou, i, j, -1.0))
    candidates.sort(reverse=True, key=lambda x: x[0])
    used1, used2 = set(), set()
    matches: list[tuple[dict, dict, float]] = []
    for _, i, j, dev in candidates:
        if i not in used1 and j not in used2:
            used1.add(i)
            used2.add(j)
            matches.append((list1[i], list2[j], dev))
    return matches


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute IAA metrics between two CVAT video 1.1 XML files.")
    parser.add_argument("--ann1", required=True, help="CVAT XML of annotator 1")
    parser.add_argument("--ann2", required=True, help="CVAT XML of annotator 2")
    parser.add_argument("--clip", default="c01", help="Clip ID (e.g. c01)")
    parser.add_argument("--annotator1-name", default="Hien", help="Name of annotator 1")
    parser.add_argument("--annotator2-name", default="Nhung", help="Name of annotator 2")
    parser.add_argument("--round", default="v0", help="Round tag (v0 or v1)")
    parser.add_argument("--append-csv", default=None, help="Optional path to reports/agreement.csv")
    args = parser.parse_args()

    f1_map, flick1 = parse_cvat_video(Path(args.ann1))
    f2_map, flick2 = parse_cvat_video(Path(args.ann2))
    all_frames = sorted(set(f1_map).union(f2_map))

    tp_by_cls: Counter[str] = Counter()
    cnt1_by_cls: Counter[str] = Counter()
    cnt2_by_cls: Counter[str] = Counter()
    lane_devs: list[float] = []
    attr_pairs: list[tuple[str, str]] = []
    last_partner: dict[tuple[str, str], str] = {}
    id_switches = 0

    for fid in all_frames:
        items1 = f1_map.get(fid, [])
        items2 = f2_map.get(fid, [])
        for it in items1:
            cnt1_by_cls[it["label"]] += 1
        for it in items2:
            cnt2_by_cls[it["label"]] += 1

        matches = match_items(items1, items2)
        for a, b, dev in matches:
            lbl = a["label"]
            tp_by_cls[lbl] += 1
            attr_pairs.append((a["attr_sig"], b["attr_sig"]))
            if dev >= 0.0 and lbl == "lane":
                lane_devs.append(dev)
            key = (lbl, a["track_id"])
            if key in last_partner and last_partner[key] != b["track_id"]:
                id_switches += 1
            last_partner[key] = b["track_id"]

    classes = sorted(set(cnt1_by_cls).union(cnt2_by_cls))
    total_tp = sum(tp_by_cls.values())
    total_1 = sum(cnt1_by_cls.values())
    total_2 = sum(cnt2_by_cls.values())
    overall_f1 = (2.0 * total_tp / (total_1 + total_2)) if (total_1 + total_2) > 0 else 1.0
    mean_dev = (sum(lane_devs) / len(lane_devs)) if lane_devs else 0.0
    kappa = cohens_kappa(attr_pairs)
    total_flicker = flick1 + flick2

    print(f"=== IAA ({args.round}) · Clip {args.clip} ({len(all_frames)} frames) ===")
    for cls in classes:
        denom = cnt1_by_cls[cls] + cnt2_by_cls[cls]
        f1_c = (2.0 * tp_by_cls[cls] / denom) if denom > 0 else 1.0
        print(f"  Lớp {cls:<15}: F1 = {f1_c:.3f} (TP={tp_by_cls[cls]}, {args.annotator1_name}={cnt1_by_cls[cls]}, {args.annotator2_name}={cnt2_by_cls[cls]})")
    print(f"Tổng hợp ALL: F1={overall_f1:.3f} | Lệch vạch TB={mean_dev:.2f} px | Kappa={kappa:.3f} | ID switch={id_switches} | Flicker={total_flicker}")

    if args.append_csv:
        csv_path = Path(args.append_csv)
        write_header = not csv_path.exists() or csv_path.stat().st_size == 0
        with csv_path.open("a", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            if write_header:
                writer.writerow(["clip_id", "frames", "annotator_1", "annotator_2", "class", "round", "f1", "mean_lane_deviation_px", "cohen_kappa", "id_switch", "flicker"])
            for cls in classes:
                denom = cnt1_by_cls[cls] + cnt2_by_cls[cls]
                f1_c = (2.0 * tp_by_cls[cls] / denom) if denom > 0 else 1.0
                dev_str = f"{mean_dev:.2f}" if cls == "lane" and lane_devs else ""
                writer.writerow([args.clip, len(all_frames), args.annotator1_name, args.annotator2_name, cls, args.round, f"{f1_c:.3f}", dev_str, "", "", ""])
            writer.writerow([
                args.clip, len(all_frames), args.annotator1_name, args.annotator2_name, "ALL", args.round,
                f"{overall_f1:.3f}", f"{mean_dev:.2f}" if lane_devs else "", f"{kappa:.3f}", id_switches, total_flicker,
            ])
        print(f"[OK] Đã ghi kết quả vào {csv_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
