#!/usr/bin/env python3
"""Task 2: Compare pre-label CVAT video 1.1 XML with human-edited XML to count accept/edit/delete/missed."""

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


def shape_bbox(elem: ET.Element) -> tuple[float, float, float, float]:
    if elem.tag == "box":
        return (
            float(elem.attrib["xtl"]), float(elem.attrib["ytl"]),
            float(elem.attrib["xbr"]), float(elem.attrib["ybr"]),
        )
    pts = parse_points(elem.attrib.get("points", ""))
    if not pts:
        return (0.0, 0.0, 0.0, 0.0)
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    pad = 8.0 if elem.tag == "polyline" else 0.0
    return (min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad)


def bbox_iou(a: tuple[float, float, float, float], b: tuple[float, float, float, float]) -> float:
    ix1, iy1 = max(a[0], b[0]), max(a[1], b[1])
    ix2, iy2 = min(a[2], b[2]), min(a[3], b[3])
    iw, ih = max(0.0, ix2 - ix1), max(0.0, iy2 - iy1)
    inter = iw * ih
    if inter <= 0.0:
        return 0.0
    area_a = max(0.0, a[2] - a[0]) * max(0.0, a[3] - a[1])
    area_b = max(0.0, b[2] - b[0]) * max(0.0, b[3] - b[1])
    denom = area_a + area_b - inter
    return inter / denom if denom > 0 else 0.0


def load_tracks(xml_path: Path) -> list[dict]:
    tree = ET.parse(xml_path)
    root = tree.getroot()
    tracks: list[dict] = []
    for tr in root.findall("track"):
        frames: dict[int, dict] = {}
        for child in tr:
            if child.tag not in ("box", "polygon", "polyline"):
                continue
            if child.attrib.get("outside", "0") == "1":
                continue
            fid = int(child.attrib["frame"])
            attrs = {a.attrib["name"]: (a.text or "").strip() for a in child.findall("attribute")}
            frames[fid] = {
                "tag": child.tag,
                "bbox": shape_bbox(child),
                "occluded": child.attrib.get("occluded", "0"),
                "attrs": attrs,
            }
        if frames:
            tracks.append({
                "id": tr.attrib.get("id", ""),
                "label": tr.attrib.get("label", ""),
                "frames": frames,
            })
    return tracks


def track_overlap_score(t1: dict, t2: dict) -> tuple[float, bool]:
    if t1["label"] != t2["label"]:
        return 0.0, False
    common = sorted(set(t1["frames"]).intersection(t2["frames"]))
    if not common:
        return 0.0, False
    ious = [bbox_iou(t1["frames"][f]["bbox"], t2["frames"][f]["bbox"]) for f in common]
    mean_iou = sum(ious) / len(ious)
    union_frames = set(t1["frames"]).union(t2["frames"])
    temporal_ratio = len(common) / len(union_frames)
    unchanged = (
        set(t1["frames"]) == set(t2["frames"])
        and all(
            ious[idx] >= 0.97
            and t1["frames"][f]["occluded"] == t2["frames"][f]["occluded"]
            and t1["frames"][f]["attrs"] == t2["frames"][f]["attrs"]
            for idx, f in enumerate(common)
        )
    )
    return mean_iou * temporal_ratio, unchanged


def main() -> int:
    parser = argparse.ArgumentParser(description="Count pre-label accept / edit / delete / missed tracks.")
    parser.add_argument("--prelabel", required=True, help="Pre-label CVAT video 1.1 XML")
    parser.add_argument("--edited", required=True, help="Human-edited CVAT video 1.1 XML")
    parser.add_argument("--limit", type=int, default=10, help="Inspect first N pre-label tracks (default 10, 0=all)")
    args = parser.parse_args()

    pre_tracks_all = load_tracks(Path(args.prelabel))
    ed_tracks = load_tracks(Path(args.edited))
    pre_tracks = pre_tracks_all[:args.limit] if args.limit > 0 else pre_tracks_all

    matched_ed: set[int] = set()
    accept_cnt = edit_cnt = delete_cnt = id_switch_cnt = 0

    for pt in pre_tracks:
        best_idx = -1
        best_score = 0.0
        best_unchanged = False
        matching_ed_ids: set[int] = set()

        for f_id, p_shape in pt["frames"].items():
            for idx, et in enumerate(ed_tracks):
                if et["label"] == pt["label"] and f_id in et["frames"]:
                    if bbox_iou(p_shape["bbox"], et["frames"][f_id]["bbox"]) >= 0.5:
                        matching_ed_ids.add(idx)

        if len(matching_ed_ids) > 1:
            id_switch_cnt += len(matching_ed_ids) - 1

        for idx, et in enumerate(ed_tracks):
            if idx in matched_ed:
                continue
            score, unchanged = track_overlap_score(pt, et)
            if score > best_score:
                best_score = score
                best_idx = idx
                best_unchanged = unchanged

        if best_idx >= 0 and best_score >= 0.25:
            matched_ed.add(best_idx)
            if best_unchanged:
                accept_cnt += 1
            else:
                edit_cnt += 1
        else:
            delete_cnt += 1

    # Also detect when multiple pre-label tracks map onto the same human-edited track (fragmented pre-label ID switch)
    ed_to_pre_cnt: dict[int, int] = {}
    for pt in pre_tracks:
        for idx, et in enumerate(ed_tracks):
            if et["label"] != pt["label"]:
                continue
            common = set(pt["frames"]).intersection(et["frames"])
            if common and any(bbox_iou(pt["frames"][f]["bbox"], et["frames"][f]["bbox"]) >= 0.4 for f in common):
                ed_to_pre_cnt[idx] = ed_to_pre_cnt.get(idx, 0) + 1
    for cnt_map in ed_to_pre_cnt.values():
        if cnt_map > 1:
            id_switch_cnt += cnt_map - 1

    # Count missed tracks against all pre-label tracks so limiting to 10 does not inflate missed
    all_matched_ed: set[int] = set()
    for pt in pre_tracks_all:
        for idx, et in enumerate(ed_tracks):
            score, _ = track_overlap_score(pt, et)
            if score >= 0.25:
                all_matched_ed.add(idx)
    missed_cnt = len(ed_tracks) - len(all_matched_ed)

    total = len(pre_tracks)
    pct = lambda n: f"{(100.0 * n / total):.1f}%" if total else "0.0%"
    print(f"Track pre-label đã kiểm: {total} (tổng file pre-label: {len(pre_tracks_all)})")
    print(f"- Giữ nguyên (Accept): {accept_cnt} ({pct(accept_cnt)})")
    print(f"- Phải sửa   (Edit)  : {edit_cnt} ({pct(edit_cnt)})")
    print(f"- Phải xoá   (Delete): {delete_cnt} ({pct(delete_cnt)})")
    print(f"- Bỏ sót     (Missed): {missed_cnt} track vẽ thêm")
    print(f"- ID switch phát hiện: {id_switch_cnt}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
