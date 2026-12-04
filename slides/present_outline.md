# Khuôn nội dung 5 Slide Thuyết trình — Nhóm 02 (`present_outline.md`)

> **Tuân thủ `QCD-25` & `QCD-26` (theo hướng dẫn Lab Coach):** Slide chỉ trình bày số liệu quy trình, bảng đối chiếu quy tắc và quyết định QC trung thực; **không đính kèm hình ảnh trích xuất từ các video chưa xác minh bản quyền / chứa thông tin cá nhân (biển số, mặt người, tọa độ GPS)**.

---

## Slide 1 · Khảo sát Dữ liệu & Đánh giá Pre-label
- **Cấu trúc khảo sát ban đầu:** 10 clip × 20 frame (`5 fps`, `1280 px` = `200 frame`), phủ đủ 4 nhóm cảnh: giao lộ có đèn (`4`), vạch rõ (`5`), ngõ nhỏ/vạch mờ (`4`), nhiều biển báo (`4`), ban đêm (`5`).
- **Phát hiện kiểm soát nguồn (`QCD-25`):** Nguồn video YouTube chưa đủ xác nhận `CC BY` độc lập → nhóm tuân thủ quy định không nộp dữ liệu thô và ghi nhận thẳng vào khâu QC.
- **Thực nghiệm Pre-label (`yolo11n.pt` + `bytetrack.yaml`):**
  - Kết quả trên 20 frame: **`0 tracked detections`** (`Giữ 0% · Sửa 0% · Xoá 0% · Bỏ sót 100%` phần tử đường).
  - Nguyên nhân: Tập COCO thiếu hoàn toàn `lane`, `drivable`, `crosswalk`, biển QCVN 41 và lệch tên nhãn `traffic light` vs `traffic_light`.

---

## Slide 2 · Quy trình Làm việc & Phân vai (Round 1 → Round 2)
| Thành viên | Vai trò Round 1 (Thiết lập & Phân tích) | Vai trò Round 2 (Đổi vai Kiểm định & Tổng hợp) |
|---|---|---|
| **Nguyễn Khoa Minh** (`c03–c05`) | **Guideline owner + Pre-label/IAA** · Soạn `guideline_v0`, chạy thử `yolo11n`, viết 6 script IAA/QC, đề xuất `CR-nhom02-01` | **Điều phối QC** · Đối chiếu quy tắc ra quyết định và tổng hợp `retro.md` |
| **Vũ Thị Nhung** (`c01–c02, c06–c07`) | **Data lead + Annotator 1** · Chuẩn hoá 200 frame (`1280 px`), lập `tasks.csv` & `labels.json`, đề xuất `CR-nhom02-03` | **Guideline owner** · Cập nhật `guideline_v1.md`, `changelog.md` và rà soát quyền riêng tư `QCD-26` |
| **Cao Thị Thúy Hiền** (`c01–c02, c08–c10`) | **Annotator 2** · Khảo sát ca khó trên `c01, c02`, đề xuất `CR-nhom02-02` và nhóm cảnh giao lộ/đêm (`c08–c10`) | **Reviewer** · Thực hiện Phiếu QC 2 mở rộng (`QCV-21..24`, `QCD-25..27`), chốt `decision.md` & 5 slide |

---

## Slide 3 · Thiết kế Đo đồng thuận (`v0 → v1`) & Các điểm nghẽn IAA
- **Bộ 5 chỉ số tự động hoá (`scripts/iaa_video.py`):**
  - Hình học: **`F1` theo lớp** (`IoU ≥ 0.5`) & **Độ lệch tâm vạch `lane`** (ngưỡng đạt `≤ 5.0 px`).
  - Ngữ nghĩa & Thời gian: **`Cohen's kappa`** (`≥ 0.80`), **`ID switch`** (`= 0`), **`Flicker`** (`= 0`).
- **3 điểm nghẽn đồng thuận phát hiện giữa `v0` và `v1` trên `c01` & `c02`:**
  1. `traffic_light` (`c01` đêm): Khác biệt cách khoanh bảng đếm ngược và nhảy màu khi bị đèn pha rọi chói (`Flicker` & giảm `Kappa`).
  2. `crosswalk` (`c02` gầm cầu): Ngưỡng chung "che `≤ 5 frame`" làm đứt `ID` khi xe máy nối đuôi đè lên vạch suốt 4 giây.
  3. `traffic_sign` (`c02`, `c07`): Nhầm nhóm biển giới hạn trên dầm cầu sắt (`warning` vs `prohibition`) và gộp biển phụ.

---

## Slide 4 · Hai Edge Case Tiêu biểu & Cập nhật Guideline `v0 → v1`
- **Edge Case 1 — `CR-nhom02-01` (`c01 f00–f19`, Đèn giao lộ chói sáng ban đêm — Trạng thái: `Pending`):**
  - *Quy tắc cũ (`v0`):* Chỉ ghi đổi `color` tại frame đổi thật, chưa đề cập bảng đếm ngược và lóa pha.
  - *Quy tắc mới (`v1`):* Chỉ khoanh hộp đèn chính 3 màu (tách bảng đếm ngược); khi chói tạm thời 1–2 frame giữ nguyên `color` frame trước → chặn triệt để `flicker` (`QCV-22`).
- **Edge Case 2 — `CR-nhom02-02` (`c02 f00–f16`, Đoàn xe máy che kín vạch qua đường — Trạng thái: `Pending`):**
  - *Quy tắc cũ (`v0`):* Áp chung ngưỡng che khuất `≤ 5 frame` cho mọi đối tượng.
  - *Quy tắc mới (`v1`):* Tách riêng vùng tĩnh `crosswalk`: còn thấy `≥ 2` đầu vạch định vị (che `≤ 80%`) thì giữ **1 polygon duy nhất + `occluded = 1`** → triệt tiêu `ID switch` (`QCV-21`).
- *(Cùng `CR-nhom02-03` chuẩn hoá biển tròn viền đỏ trên dầm cầu vào `prohibition` theo QCVN 41 và ghi nhận 3 vùng loại trừ loại `D`).*

---

## Slide 5 · Kiểm định Phiếu QC 2, Quyết định `Hold` & Bài học
- **Kết quả rà soát Phiếu QC 2 mở rộng (`reports/qc2_sheet.csv`):**
  - `QCD-27` (Quy cách kỹ thuật): **Đạt** (`200/200` frame chuẩn `1280 px`, đúng thứ tự `001–020`, `0` frame trùng).
  - `QCD-26` (Quyền riêng tư): **Đạt** (đã gỡ toàn bộ ảnh có biển số/mặt người/tọa độ GPS khỏi repo và tài liệu chia sẻ).
  - `QCD-25` (Nguồn & Giấy phép): **Phát hiện 1 lỗi nặng** (nguồn video mạng chưa đủ xác nhận `CC BY`, dừng nộp data theo hướng dẫn Coach).
- **Quyết định bàn giao:** **`HOLD`** *(áp dụng đúng thứ tự quy tắc Mục 7: vướng `QCD-25` thiếu thông tin giấy phép nguồn → tạm giữ chờ thay nguồn hợp lệ, không bàn giao ẩu)*.
- **1 Bài học cốt lõi:** Trong dự án dữ liệu thực tế, **kiểm định pháp lý nguồn & quyền riêng tư (`QCD-25/26`) phải đi trước gán nhãn**, và model ngoại (`COCO`) không thể thay thế bộ Guideline sát đặc thù xe máy/biển báo Việt Nam.
