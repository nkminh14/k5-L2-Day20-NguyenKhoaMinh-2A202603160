# Lab Day 20 · Xưởng nhãn video Road/SVM

Nhóm thực hành thu thập dữ liệu, gán nhãn phần tử đường trên video giao thông Việt Nam (10 clip × 20 frame = 200 frame), đánh giá pre-label, đo độ đồng thuận (IAA) qua hai vòng v0 → v1, xử lý edge case có kiểm soát và ra quyết định bàn giao (`Release` / `Hold` / `Rework`).

> **Trạng thái hiện tại:** Khởi tạo cấu trúc chuẩn dự án theo đúng yêu cầu bài Lab Ngày 20. Các số liệu thực nghiệm sẽ được điền sau khi chạy dữ liệu và hai vòng gán nhãn trên CVAT.

## Phân công & Đổi vai (Round 1 → Round 2)

| Thành viên | Clip gán (Round 1) | Số frame | Vai trò Round 1 (Task 0–5) | Vai trò Round 2 (Task 6 — Đổi vai) |
|---|---|---:|---|---|
| **Nguyễn Khoa Minh** | `c03`–`c05` (riêng) | 60 | **Guideline owner + Reviewer** · Viết `guideline_v0.md`, đánh giá pre-label, đo đồng thuận v0, tổng hợp edge case & gửi ≥ 3 form CR, chốt `team-gold` | **Điều phối QC / Sửa nhãn v1** · Đo đồng thuận v1, tổng hợp `decision.md` & 5 slide |
| **Vũ Thị Nhung** | `c01`–`c02` (overlap), `c06`–`c07` (riêng) | 80 | **Data lead + Người gán nhãn 1** · Lọc 10 video, ghi `sources.csv`, tạo task CVAT, gán độc lập `c01`–`c02` + `c06`–`c07` | **Guideline owner** · Rà soát cập nhật `guideline_v1.md`, `changelog.md` và kiểm tra quyền riêng tư (`QCD-26`) |
| **Cao Thị Thúy Hiền** | `c01`–`c02` (overlap), `c08`–`c10` (riêng) | 100 | **Người gán nhãn 2** · Gán độc lập 2 overlap clip (`c01`–`c02`) và 3 clip riêng (`c08`–`c10`) | **Reviewer** · Kiểm mẫu ≥ 60 nhãn (`QC2` + `QCD-25…27`), đối chiếu `team-gold` |

## 4 Quy tắc bắt buộc trong buổi

1. **Ghi chép đầy đủ:** Mọi quyết định về quy tắc gán nhãn đều phải ghi lại bằng văn bản.
2. **Kiểm soát thay đổi:** Không sửa guideline bằng lời nói; mọi thay đổi quy tắc bắt buộc phải gửi qua Form đề xuất (`CR`) để coach duyệt.
3. **Dựa trên số liệu:** Mọi kết luận phải kèm số liệu cụ thể, không dùng từ cảm tính như *"khoảng"*, *"chắc là"*.
4. **Nguồn hợp lệ trước khi gán:** Clip chưa có dòng nguồn và giấy phép/đồng ý hợp lệ trong `sources.csv` thì tuyệt đối không đưa vào CVAT.

## Quy trình thực hiện (Task 0 → Task 7)

1. **Task 0 — Thu thập & chuẩn hoá dữ liệu:** Nhung sao chép [`data/sources.example.csv`](data/sources.example.csv) thành `sources.csv` (lưu nội bộ trên Drive). Chọn **10 video khác nhau** (đủ 4 loại cảnh bắt buộc), mỗi video cắt 1 đoạn 4 giây ở 5 fps → **20 frame rộng 1280 px** (`nhom_cXX_%03d.jpg`), tổng **200 frame**, tạo `contact_sheet.jpg` và các task theo [`cvat/tasks.csv`](cvat/tasks.csv).
2. **Task 1 — Guideline v0:** Minh cùng nhóm xem contact sheet, chọn **5 lớp phần tử đường** theo Guideline Road v2.0 (không gán xe/người; bị che thì đánh dấu `occluded`), hoàn thiện [`guidelines/guideline_v0.md`](guidelines/guideline_v0.md), gán thử 3 frame (mỗi người 1 frame) và ghi ≥ 3 ca phân vân vào [`reports/edge_cases.csv`](reports/edge_cases.csv).
3. **Task 2 — Đánh giá pre-label:** Minh chạy model pre-label trên 1 clip 20 frame, kiểm 10 track đầu tiên để đếm **giữ / sửa / xoá / bỏ sót** và ID switch, ghi 3 ca bỏ sót và 2 dòng lý do chốt pre-label vào [`reports/prelabel_report.md`](reports/prelabel_report.md).
4. **Task 3 — Round 1 (Gán độc lập):** Hiền và Nhung gán độc lập 2 overlap clip (`c01` giao lộ có đèn, `c02` vạch mờ/xe máy che nhiều) trên 2 task riêng **không trao đổi**, sau đó cả 3 thành viên gán các clip riêng (`c03`–`c10`). Dùng keyframe + nội suy, xuất định dạng **CVAT for video 1.1** (`nhom_clip_nguoigan.xml`).
5. **Task 4 — Đo đồng thuận v0:** Minh chạy `iaa_video.py` trên `c01` và `c02` (giữa Hiền và Nhung), ghi đầy đủ F1, độ lệch vạch (px), Cohen's kappa, ID switch, flicker và **3 điểm đồng thuận thấp nhất** vào [`reports/agreement.csv`](reports/agreement.csv) và [`reports/iaa_report.md`](reports/iaa_report.md).
6. **Task 5 — Xử lý bất đồng & sửa guideline:** Phân loại bất đồng theo 4 nhóm (`A`/`B`/`C`/`D`), hoàn thiện ≥ 5 ca trong [`reports/edge_cases.csv`](reports/edge_cases.csv), gửi ≥ 3 form đề xuất lưu tại [`reports/change_requests.csv`](reports/change_requests.csv). Khi coach duyệt, cập nhật [`guidelines/guideline_v1.md`](guidelines/guideline_v1.md) và [`guidelines/changelog.md`](guidelines/changelog.md) kèm mã form.
7. **Task 6 — Round 2, Kiểm mẫu & Quyết định:** Cả nhóm **đổi vai**, sửa các track bị ảnh hưởng trên `c01`–`c02` theo v1, chốt bản chuẩn `team-gold`, đo lại đồng thuận v1. Kiểm mẫu **≥ 60 nhãn** trên clip riêng + kiểm `QCD-25…27` vào [`reports/qc2_sheet.csv`](reports/qc2_sheet.csv), viết memo 5 dòng tại [`reports/decision.md`](reports/decision.md).
8. **Task 7 & Cuối buổi:** Điền khuôn 5 slide theo [`slides/present_outline.md`](slides/present_outline.md) để xuất `present.pdf` (đã làm mờ biển số, mặt người, che GPS) và hoàn thành 3 câu retro tại [`reports/retro.md`](reports/retro.md).

## Cấu trúc thư mục & Sản phẩm nộp

- [`data/`](data/): Mẫu `sources.example.csv` và quy định thu thập, an toàn, quyền riêng tư.
- [`cvat/`](cvat/): Cấu hình nhãn `labels.json`, bảng phân công `tasks.csv` và quy ước đặt tên file xuất `cvat_export/`.
- [`guidelines/`](guidelines/): `guideline_v0.md`, `guideline_v1.md` và nhật ký thay đổi `changelog.md` (xuất kèm PDF khi nộp).
- [`reports/`](reports/): `prelabel_report.md`, `agreement.csv`, `iaa_report.md`, `edge_cases.csv`, `change_requests.csv`, `qc2_sheet.csv`, `decision.md`, `retro.md`.
- [`scripts/`](scripts/): 6 công cụ Python chuẩn hỗ trợ cắt clip, kiểm dữ liệu, đánh giá pre-label, tính IAA, kiểm lỗi track và so sánh `team-gold`.
- [`slides/`](slides/): Bố cục chuẩn 5 slide thuyết trình 4 phút (`present_outline.md`).

> **An toàn & Quyền riêng tư (`QCD-26`):** Video gốc (`raw/`), file XML chi tiết và `sources.csv` chứa thông tin chủ xe lưu trên Google Drive nội bộ của lớp. Mọi ảnh đưa vào slide, form hoặc báo cáo chung bắt buộc làm mờ mặt người, biển số xe và che tọa độ GPS.

## Công cụ hỗ trợ (`scripts/`)

```powershell
# 1. Task 0: Cắt 10 clip x 20 frame (1280px, 5fps) từ sources.csv và tạo contact_sheet.jpg
python scripts/make_clips.py --sources sources.csv --raw-dir raw --frames-dir frames --team nhom

# 2. Task 0 & Task 6: Kiểm tra quy cách 10x20 frame, kích thước 1280px, frame trùng, QCD-25 & QCD-27
python scripts/check_dataset.py --sources sources.csv --frames-dir frames --team nhom

# 3. Task 2: Đếm track giữ / sửa / xoá / bỏ sót và ID switch giữa bản pre-label và bản đã sửa
python scripts/prelabel_acceptance.py --prelabel exports/c03_prelabel.xml --edited cvat_export/nhom_c03_Minh.xml

# 4. Task 4 & Task 6: Tính F1, độ lệch vạch (px), Cohen's kappa, ID switch, flicker trên overlap clip
python scripts/iaa_video.py --ann1 cvat_export/nhom_c01_Hien.xml --ann2 cvat_export/nhom_c01_Nhung.xml --clip c01 --round v0

# 5. Task 3 & Task 6: Tự kiểm lỗi QCV-21..24 (ID, flicker, giật hình > 10px, vòng đời track)
python scripts/check_tracks.py --xml cvat_export/nhom_c03_Minh.xml

# 6. Task 6: So sánh bản gán với team-gold và gợi ý Release / Hold / Rework theo Phiếu QC 2
python scripts/gold_compare.py --gold cvat_export/nhom_c01_team_gold.xml --pred cvat_export/nhom_c01_Hien.xml --qc-sheet reports/qc2_sheet.csv
```
