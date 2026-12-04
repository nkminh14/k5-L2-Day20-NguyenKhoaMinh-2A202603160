#!/usr/bin/env python3
"""Task 6: Compare annotator XML with team-gold XML and evaluate Release / Hold / Rework rules."""

import argparse
import csv
from pathlib import Path

from iaa_video import match_items, parse_cvat_video


def compute_f1(gold_xml: Path, pred_xml: Path) -> float:
    g_map, _ = parse_cvat_video(gold_xml)
    p_map, _ = parse_cvat_video(pred_xml)
    frames = sorted(set(g_map).union(p_map))
    tp = total_g = total_p = 0
    for fid in frames:
        g_items = g_map.get(fid, [])
        p_items = p_map.get(fid, [])
        total_g += len(g_items)
        total_p += len(p_items)
        tp += len(match_items(g_items, p_items))
    return (2.0 * tp / (total_g + total_p)) if (total_g + total_p) > 0 else 1.0


def score_from_f1(f1: float) -> float:
    if f1 <= 0.50:
        return 0.0
    if f1 >= 0.85:
        return 13.0
    return 13.0 * (f1 - 0.50) / (0.85 - 0.50)


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare XML with team-gold and check Release / Hold / Rework rules.")
    parser.add_argument("--gold", required=True, help="Path to team-gold CVAT XML")
    parser.add_argument("--pred", required=True, help="Path to annotator CVAT XML")
    parser.add_argument("--sample-size", type=int, default=60, help="Total inspected labels in QC2 sample (>= 60)")
    parser.add_argument("--qc-sheet", default="reports/qc2_sheet.csv", help="Path to reports/qc2_sheet.csv")
    parser.add_argument("--cr-file", default="reports/change_requests.csv", help="Path to reports/change_requests.csv")
    args = parser.parse_args()

    f1 = compute_f1(Path(args.gold), Path(args.pred))
    pts = score_from_f1(f1)
    print(f"F1 so với team-gold: {f1:.3f} (ước tính điểm F1 mục 8: {pts:.2f} / 13.00)")

    severe_other = 0
    severe_qcd25_missing = 0
    major_cnt = 0
    minor_cnt = 0

    qc_path = Path(args.qc_sheet)
    if qc_path.exists():
        with qc_path.open("r", encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                code = (row.get("qc_code") or "").strip().upper()
                sev = (row.get("severity") or "").strip().lower()
                finding = (row.get("finding") or "").strip().lower()
                if not code and not sev:
                    continue
                if sev in ("nặng", "nang", "severe", "critical"):
                    if code == "QCD-25" and ("thiếu" in finding or "thieu" in finding or "hold" in finding):
                        severe_qcd25_missing += 1
                    else:
                        severe_other += 1
                elif sev in ("chính", "chinh", "major"):
                    major_cnt += 1
                elif sev in ("nhẹ", "nhe", "minor"):
                    minor_cnt += 1

    pending_cr = 0
    cr_path = Path(args.cr_file)
    if cr_path.exists():
        with cr_path.open("r", encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                if not (row.get("cr_id") or "").strip():
                    continue
                st = (row.get("status") or "").strip().lower()
                if st not in ("approve", "approved", "reject", "rejected"):
                    pending_cr += 1

    major_pct = (100.0 * major_cnt / args.sample_size) if args.sample_size > 0 else 0.0
    if args.sample_size < 60:
        decision = "CHƯA ĐỦ MẪU (cần kiểm thêm cho đủ >= 60 nhãn)"
    elif severe_other >= 1:
        decision = "Rework (có >= 1 lỗi nặng)"
    elif severe_qcd25_missing >= 1:
        decision = "Hold (thiếu thông tin nguồn QCD-25)"
    elif major_pct > 5.0:
        decision = f"Rework (lỗi chính {major_pct:.2f}% > 5%)"
    elif pending_cr > 0:
        decision = f"Hold (còn {pending_cr} form CR chờ coach duyệt)"
    else:
        decision = "Release"

    print(f"Mẫu kiểm: {args.sample_size} nhãn | Lỗi nặng: {severe_other + severe_qcd25_missing} | Lỗi chính: {major_cnt} ({major_pct:.2f}%) | Lỗi nhẹ: {minor_cnt} | CR chờ duyệt: {pending_cr}")
    print(f"=> Gợi ý quyết định (theo đúng thứ tự mục 7): {decision}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
