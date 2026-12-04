# Lab Day 20 · Xưởng nhãn video Road/SVM — Nhóm 02

Dự án thực hành quy trình quản trị và kiểm soát chất lượng gán nhãn phần tử đường trên video giao thông Việt Nam (10 clip × 20 frame = 200 frame): chuẩn hoá quy cách kỹ thuật, thiết kế Guideline `v0 → v1`, thực nghiệm đánh giá Pre-label, phân tích Edge Case / Form thay đổi (`CR`), xây dựng bộ công cụ đo đồng thuận (IAA) & kiểm định Phiếu QC 2 mở rộng (`Release` / `Hold` / `Rework`).

> **Ghi chú tuân thủ dữ liệu (`QCD-25` & `QCD-26`):** Theo hướng dẫn của Lab Coach, nhóm **không nộp và không lưu trữ công khai dữ liệu video/frame gốc** trên repository để đảm bảo tuân thủ bản quyền nguồn và bảo vệ thông tin cá nhân (biển số xe, khuôn mặt, tọa độ GPS). Toàn bộ quy trình, báo cáo thực nghiệm Pre-label, bộ Guideline `v0 → v1`, nhật ký ca khó, Phiếu QC 2, Memo quyết định `Hold` và 5 Slide thuyết trình đã được hoàn thiện đầy đủ.

## Phân công & Đổi vai (Round 1 → Round 2)

| Thành viên | Clip phụ trách | Số frame | Vai trò Round 1 (Thiết lập & Phân tích) | Vai trò Round 2 (Đổi vai Kiểm định & Tổng hợp) |
|---|---|---:|---|---|
| **Nguyễn Khoa Minh** | `c03`–`c05` (riêng) | 60 | **Guideline owner + Pre-label/IAA** · Soạn `guideline_v0`, chạy thử `yolo11n.pt`, viết 6 script công cụ, đề xuất `CR-nhom02-01` | **Điều phối QC** · Đối chiếu điều kiện quyết định bàn giao và tổng hợp `retro.md` |
| **Vũ Thị Nhung** | `c01`–`c02` (overlap), `c06`–`c07` (riêng) | 80 | **Data lead + Annotator 1** · Chuẩn hoá 200 frame rộng `1280 px`, lập `tasks.csv`, `cvat/labels.json`, đề xuất `CR-nhom02-03` | **Guideline owner** · Cập nhật `guideline_v1`, `changelog.md` và rà soát quyền riêng tư `QCD-26` |
| **Cao Thị Thúy Hiền** | `c01`–`c02` (overlap), `c08`–`c10` (riêng) | 100 | **Annotator 2** · Khảo sát ca khó trên 2 overlap clip (`c01, c02`), đề xuất `CR-nhom02-02` và cảnh giao lộ/đêm (`c08–c10`) | **Reviewer** · Kiểm định Phiếu QC 2 mở rộng (`QCV-21..24`, `QCD-25..27`), chốt `decision.md` & `present.pdf` |

## Danh mục Sản phẩm Hoàn thiện trong Repo

1. **Cấu hình Dữ liệu & CVAT:**
   - [`data/sources.example.csv`](data/sources.example.csv) & [`data/README.md`](data/README.md): Mẫu khai báo nguồn và checklist kiểm soát `QCD-25..27`.
   - [`cvat/labels.json`](cvat/labels.json), [`cvat/tasks.csv`](cvat/tasks.csv) & [`cvat/README.md`](cvat/README.md): Schema 5 lớp nhãn Road v2.0 nhập trực tiếp vào CVAT và bảng phân công 12 task.
2. **Bộ Hướng dẫn Gán nhãn (`v0 → v1`):**
   - [`guidelines/guideline_v0.md`](guidelines/guideline_v0.md) & [`guidelines/guideline_v0.pdf`](guidelines/guideline_v0.pdf): Bản hướng dẫn 1 trang ban đầu.
   - [`guidelines/guideline_v1.md`](guidelines/guideline_v1.md), [`guidelines/guideline_v1.pdf`](guidelines/guideline_v1.pdf) & [`guidelines/changelog.md`](guidelines/changelog.md): Bản chuẩn hoá đề xuất từ 3 Form `CR-nhom02-01..03` kèm nhật ký thay đổi.
3. **Báo cáo Thực nghiệm, Ca khó, QC & Quyết định:**
   - [`reports/prelabel_report.md`](reports/prelabel_report.md): Kết quả chạy thực tế `yolo11n.pt` + `bytetrack.yaml` (`0 tracked detections` — phân tích nguyên nhân lệch hệ nhãn COCO vs cảnh Việt Nam).
   - [`reports/edge_cases.csv`](reports/edge_cases.csv) (7 ca khó loại `B, C, D`) & [`reports/change_requests.csv`](reports/change_requests.csv) (3 Form đề xuất sửa Guideline).
   - [`reports/iaa_report.md`](reports/iaa_report.md) & [`reports/agreement.csv`](reports/agreement.csv): Phương pháp tính 5 chỉ số đồng thuận và phân tích 3 điểm nghẽn `v0 → v1`.
   - [`reports/qc2_sheet.csv`](reports/qc2_sheet.csv), [`reports/decision.md`](reports/decision.md) (Memo quyết định 5 dòng: **`Hold`** do `QCD-25`) & [`reports/retro.md`](reports/retro.md) (3 câu hỏi Retro cuối buổi).
4. **Slide Thuyết trình 4 phút (5 Slide):**
   - [`slides/present_outline.md`](slides/present_outline.md) & [`slides/present.pdf`](slides/present.pdf): Bản trình chiếu 5 slide hoàn chỉnh tuân thủ `QCD-26`.
5. **Bộ 6 Script Công cụ chuẩn (`scripts/`):**
   - [`make_clips.py`](scripts/make_clips.py), [`check_dataset.py`](scripts/check_dataset.py), [`prelabel_acceptance.py`](scripts/prelabel_acceptance.py), [`iaa_video.py`](scripts/iaa_video.py), [`check_tracks.py`](scripts/check_tracks.py), [`gold_compare.py`](scripts/gold_compare.py) (chi tiết lệnh chạy tại [`scripts/README.md`](scripts/README.md)).
