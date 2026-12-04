# Báo cáo Độ đồng thuận Liên người gán — IAA v0 & v1 (`iaa_report.md`)

- **Người đo:** Nguyễn Khoa Minh · **Hai người gán overlap clip:** Hiền (`annotator_1`) & Nhung (`annotator_2`)
- **Dữ liệu chi tiết từng lớp:** [`reports/agreement.csv`](agreement.csv) (tính bằng `python scripts/iaa_video.py`)
- **Hai overlap clip khó nhất:**
  - `c01` (20 frame): Loại cảnh `giao_lo_co_den`, điều kiện `...`
  - `c02` (20 frame): Loại cảnh `hem_vach_mo` (vạch mờ / xe máy che nhiều), điều kiện `...`

## 1. Bảng tổng hợp đồng thuận v0 → v1 trên 2 Overlap Clip

| Clip | Lớp / Toàn bộ | F1 (v0 → v1) | Độ lệch vạch TB px (v0 → v1) | Cohen's kappa (v0 → v1) | ID switch (v0 → v1) | Flicker (v0 → v1) | Đánh giá so với ngưỡng chuẩn |
|---|---|---|---|---|---|---|---|
| `c01` | Tất cả lớp | `... → ...` | `... → ...` | `... → ...` | `... → ...` | `... → ...` | Vạch `≤ 5 px`, Kappa `≥ 0.8` |
| `c02` | Tất cả lớp | `... → ...` | `... → ...` | `... → ...` | `... → ...` | `... → ...` | Vạch `≤ 5 px`, Kappa `≥ 0.8` |
| **Gộp `c01+c02`** | **Trung bình / Tổng** | **`... → ...`** | **`... → ...`** | **`... → ...`** | **`... → ...`** | **`... → ...`** | `...` |

## 2. Giải thích ý nghĩa các chỉ số trên dữ liệu của nhóm

- **F1 theo lớp (`IoU ≥ 0.5`):** Phản ánh mức trùng khớp hình học (precision & recall) giữa hai người gán; lớp có F1 thấp cho thấy ranh giới vùng hoặc điều kiện gán/không gán của lớp đó trong `v0` chưa rõ.
- **Độ lệch đường vạch (`mean_lane_deviation_px`):** Khoảng cách trung bình (px) giữa hai polyline cùng một vạch làn; đạt yêu cầu khi `≤ 5 px`.
- **Cohen's kappa:** Mức đồng thuận về thuộc tính (`color`, `line_type`, `sign_group`, `occluded`) sau khi đã loại trừ xác suất trùng ngẫu nhiên (`≥ 0.8` là tốt; `< 0.6` bắt buộc sửa quy tắc thuộc tính).
- **ID switch:** Số lần cùng một phần tử bị đứt/đổi ID qua các frame hoặc không nhất quán cách nối track khi bị xe máy che.
- **Flicker:** Số lần thuộc tính nhảy qua lại giữa các frame liên tiếp dù thực tế ngoài đường không đổi trạng thái.

## 3. Ba điểm đồng thuận thấp nhất ở Round 1 (v0) đưa sang Task 5

1. **Điểm 1 (`c...`, lớp `...`, chỉ số `...`):** Nguyên nhân bất đồng & hướng xử lý `...`
2. **Điểm 2 (`c...`, lớp `...`, chỉ số `...`):** Nguyên nhân bất đồng & hướng xử lý `...`
3. **Điểm 3 (`c...`, lớp `...`, chỉ số `...`):** Nguyên nhân bất đồng & hướng xử lý `...`

## 4. Đối chiếu với `team-gold` sau Round 2 (Task 6)

| Người gán | Clip đối chiếu | F1 so với `team-gold` | Ước tính điểm chất lượng F1 (0.50 → 0 đ; ≥ 0.85 → 13 đ) |
|---|---|---:|---:|
| Cao Thị Thúy Hiền | `c01 + c02` | `...` | `... / 13` |
| Vũ Thị Nhung | `c01 + c02` | `...` | `... / 13` |
| **Trung bình nhóm** | **`c01 + c02`** | **`...`** | **`... / 13`** |
