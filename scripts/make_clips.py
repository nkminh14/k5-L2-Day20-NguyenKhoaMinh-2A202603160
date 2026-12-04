#!/usr/bin/env python3
"""Task 0: Cut 4s clips into 20 frames (5 fps, width 1280px) from sources.csv and build contact_sheet.jpg."""

import argparse
import csv
import shutil
import subprocess
import sys
from pathlib import Path


def run_cmd(cmd: list[str]) -> None:
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Command failed ({' '.join(cmd)}):\n{res.stderr.strip()}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Cut 20 frames/clip from sources.csv and create contact sheet.")
    parser.add_argument("--sources", default="sources.csv", help="Path to sources.csv")
    parser.add_argument("--raw-dir", default="raw", help="Directory containing raw videos")
    parser.add_argument("--frames-dir", default="frames", help="Output directory for extracted frames")
    parser.add_argument("--team", default="nhom02", help="Team prefix for frame filenames")
    parser.add_argument("--contact-sheet", default="contact_sheet.jpg", help="Output overview contact sheet")
    args = parser.parse_args()

    if shutil.which("ffmpeg") is None:
        print("[ERROR] Không tìm thấy ffmpeg trong PATH. Hãy cài ffmpeg trước buổi học.", file=sys.stderr)
        return 1

    sources_path = Path(args.sources)
    if not sources_path.exists():
        print(f"[ERROR] Không tìm thấy file nguồn: {sources_path}", file=sys.stderr)
        return 1

    raw_dir = Path(args.raw_dir)
    frames_dir = Path(args.frames_dir)
    frames_dir.mkdir(parents=True, exist_ok=True)

    rep_frames: list[Path] = []
    with sources_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        rows = [r for r in reader if (r.get("clip_id") or "").strip()]

    if not rows:
        print("[ERROR] sources.csv chưa có dòng dữ liệu nào.", file=sys.stderr)
        return 1

    for row in rows:
        clip_id = row["clip_id"].strip()
        video_file = row["video_file"].strip()
        start_time = (row.get("start_time") or "00:00:00").strip()
        src_video = raw_dir / video_file
        if not src_video.exists():
            print(f"[WARN] Bỏ qua {clip_id}: không thấy {src_video}", file=sys.stderr)
            continue

        clip_out = frames_dir / clip_id
        clip_out.mkdir(parents=True, exist_ok=True)
        for old in clip_out.glob("*.jpg"):
            old.unlink()

        out_pattern = str(clip_out / f"{args.team}_{clip_id}_%03d.jpg")
        run_cmd([
            "ffmpeg", "-y", "-ss", start_time, "-i", str(src_video),
            "-vf", "fps=5,scale=1280:-2", "-frames:v", "20", "-q:v", "2", out_pattern,
        ])

        extracted = sorted(clip_out.glob(f"{args.team}_{clip_id}_*.jpg"))
        print(f"[OK] {clip_id}: {len(extracted)} frames -> {clip_out}")

        clip_sheet = frames_dir / f"{args.team}_{clip_id}_sheet.jpg"
        run_cmd([
            "ffmpeg", "-y", "-i", out_pattern,
            "-vf", "scale=320:-2,tile=5x4", "-frames:v", "1", "-q:v", "3", str(clip_sheet),
        ])
        if extracted:
            rep_frames.append(extracted[len(extracted) // 2])

    if rep_frames:
        cols = 5
        rows_grid = max(1, (len(rep_frames) + cols - 1) // cols)
        cmd = ["ffmpeg", "-y"]
        for img in rep_frames:
            cmd.extend(["-i", str(img)])
        inputs_tag = "".join(f"[{i}:v]scale=384:-2[v{i}];" for i in range(len(rep_frames)))
        concat_tag = "".join(f"[v{i}]" for i in range(len(rep_frames)))
        filter_complex = f"{inputs_tag}{concat_tag}xstack=inputs={len(rep_frames)}:layout=" + "|".join(
            f"{(i % cols) * 384}_{(i // cols) * 216}" for i in range(len(rep_frames))
        ) if len(rep_frames) > 1 else "[0:v]scale=640:-2"
        if len(rep_frames) == 1:
            cmd.extend(["-vf", filter_complex, "-frames:v", "1", args.contact_sheet])
        else:
            # Normalize height before xstack so mixed aspect ratios do not fail
            inputs_tag = "".join(
                f"[{i}:v]scale=384:216:force_original_aspect_ratio=decrease,pad=384:216:(ow-iw)/2:(oh-ih)/2[v{i}];"
                for i in range(len(rep_frames))
            )
            layout = "|".join(f"{(i % cols) * 384}_{(i // cols) * 216}" for i in range(len(rep_frames)))
            cmd.extend([
                "-filter_complex", f"{inputs_tag}{concat_tag}xstack=inputs={len(rep_frames)}:layout={layout}",
                "-frames:v", "1", "-q:v", "3", args.contact_sheet,
            ])
        run_cmd(cmd)
        print(f"[OK] Contact sheet tổng hợp ({rows_grid} hàng): {args.contact_sheet}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
