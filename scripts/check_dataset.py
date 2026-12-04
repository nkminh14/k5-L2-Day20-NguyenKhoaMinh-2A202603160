#!/usr/bin/env python3
"""Task 0 & Task 6: Validate sources.csv and extracted frames against QCD-25 and QCD-27."""

import argparse
import csv
import hashlib
import re
import struct
import sys
from pathlib import Path

REQUIRED_COLUMNS = [
    "clip_id", "video_file", "source_type", "url_or_owner", "licence_or_consent",
    "recorded_date", "location", "start_time", "scene", "conditions", "overlap", "note",
]
VALID_SOURCE_TYPES = {"tu_quay", "dashcam_nguoi_than", "creative_commons"}
TIME_RE = re.compile(r"^\d{2}:\d{2}:\d{2}(\.\d+)?$")


def read_jpeg_size(path: Path) -> tuple[int, int] | None:
    data = path.read_bytes()
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        return None
    idx = 2
    while idx + 4 <= len(data):
        if data[idx] != 0xFF:
            idx += 1
            continue
        marker = data[idx + 1]
        idx += 2
        if marker in (0xD8, 0xD9):
            continue
        if idx + 2 > len(data):
            break
        seg_len = struct.unpack(">H", data[idx:idx + 2])[0]
        if seg_len < 2 or idx + seg_len > len(data):
            break
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            height, width = struct.unpack(">HH", data[idx + 3:idx + 7])
            return width, height
        idx += seg_len
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Check sources.csv (QCD-25) and frames/ (QCD-27).")
    parser.add_argument("--sources", default="sources.csv", help="Path to sources.csv")
    parser.add_argument("--frames-dir", default="frames", help="Directory containing clip subfolders")
    parser.add_argument("--team", default=None, help="Optional expected team prefix in filenames")
    parser.add_argument("--expected-clips", type=int, default=10, help="Expected number of clips (default 10)")
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []

    sources_path = Path(args.sources)
    if not sources_path.exists():
        print(f"[FAIL] QCD-25: Không tìm thấy {sources_path}")
        return 1

    with sources_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames or []
        missing_cols = [c for c in REQUIRED_COLUMNS if c not in fieldnames]
        if missing_cols:
            errors.append(f"QCD-25: Thiếu cột bắt buộc trong sources.csv: {', '.join(missing_cols)}")
        rows = [r for r in reader if any((v or "").strip() for v in r.values())]

    if len(rows) < args.expected_clips:
        warnings.append(f"Số dòng trong sources.csv là {len(rows)} (mục tiêu {args.expected_clips} clip; tối thiểu 8 clip trước 10:05).")

    seen_videos: set[str] = set()
    overlap_count = 0
    frames_dir = Path(args.frames_dir)

    for row in rows:
        cid = (row.get("clip_id") or "").strip()
        vfile = (row.get("video_file") or "").strip()
        stype = (row.get("source_type") or "").strip()
        owner = (row.get("url_or_owner") or "").strip()
        consent = (row.get("licence_or_consent") or "").strip()
        stime = (row.get("start_time") or "").strip()
        overlap = (row.get("overlap") or "").strip().lower()

        if vfile in seen_videos:
            errors.append(f"QCD-25 [{cid}]: Trùng video gốc '{vfile}' (mỗi video chỉ được lấy 1 đoạn).")
        seen_videos.add(vfile)

        if stype not in VALID_SOURCE_TYPES:
            errors.append(f"QCD-25 [{cid}]: source_type '{stype}' không hợp lệ (chỉ nhận {sorted(VALID_SOURCE_TYPES)}).")
        if not owner or not consent:
            errors.append(f"QCD-25 [{cid}]: Thiếu url_or_owner hoặc licence_or_consent -> Hold.")
        if not TIME_RE.match(stime):
            warnings.append(f"QCD-25 [{cid}]: start_time '{stime}' chưa đúng dạng hh:mm:ss.")
        if overlap == "yes":
            overlap_count += 1

        clip_dir = frames_dir / cid
        if not clip_dir.exists():
            errors.append(f"QCD-27 [{cid}]: Không thấy thư mục {clip_dir}.")
            continue

        jpgs = sorted(clip_dir.glob("*.jpg"))
        if len(jpgs) != 20:
            errors.append(f"QCD-27 [{cid}]: Có {len(jpgs)} ảnh (bắt buộc đúng 20 frame).")

        hashes: dict[str, str] = {}
        for idx, jpg in enumerate(jpgs, start=1):
            expected_suffix = f"_{cid}_{idx:03d}.jpg"
            if args.team:
                expected_name = f"{args.team}_{cid}_{idx:03d}.jpg"
                if jpg.name != expected_name:
                    errors.append(f"QCD-27 [{cid}]: Tên ảnh '{jpg.name}' khác mẫu '{expected_name}'.")
            elif not jpg.name.endswith(expected_suffix):
                errors.append(f"QCD-27 [{cid}]: Tên ảnh '{jpg.name}' phải kết thúc bằng '{expected_suffix}'.")

            dims = read_jpeg_size(jpg)
            if dims is None:
                errors.append(f"QCD-27 [{cid}]: '{jpg.name}' không đọc được header JPEG.")
            elif dims[0] != 1280:
                errors.append(f"QCD-27 [{cid}]: '{jpg.name}' rộng {dims[0]} px (bắt buộc 1280 px).")

            digest = hashlib.sha256(jpg.read_bytes()).hexdigest()
            if digest in hashes:
                errors.append(f"QCD-27 [{cid}]: Frame trùng nội dung giữa '{hashes[digest]}' và '{jpg.name}'.")
            else:
                hashes[digest] = jpg.name

    if overlap_count != 2:
        warnings.append(f"Có {overlap_count} clip đánh dấu overlap=yes (yêu cầu đúng 2 overlap clip).")

    for w in warnings:
        print(f"[WARN] {w}")
    for e in errors:
        print(f"[ERROR] {e}")

    if errors:
        print(f"\nKết luận kiểm dữ liệu: CHƯA ĐẠT ({len(errors)} lỗi, {len(warnings)} cảnh báo).")
        return 1

    print(f"\nKết luận kiểm dữ liệu: ĐẠT ({len(rows)} clip hợp lệ, {len(warnings)} cảnh báo).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
