# Báo cáo Quy trình & Phân tích Đồng thuận Liên người gán (`iaa_report.md`)

- **Phụ trách đo & thiết kế script:** Nguyễn Khoa Minh (`scripts/iaa_video.py`)
- **Hai người phân công trên Overlap Clip:** Cao Thị Thúy Hiền (`annotator_1`) & Vũ Thị Nhung (`annotator_2`)
- **Hai Overlap Clip được chọn:**
  - `c01` (20 frame, `1280×720`): Cảnh **giao lộ có đèn tín hiệu ban đêm**, có đèn đếm ngược và ánh đèn pha ngược chiều rọi chói qua dải vạch qua đường.
  - `c02` (20 frame, `1280×720`): Cảnh **dưới gầm cầu sắt ban đêm**, mật độ xe máy và ô tô dày đặc che khuất vạch qua đường liên tục kèm nhiều biển báo trên cao/hai bên.

> **Ghi chú thực hiện theo hướng dẫn của Lab Coach:** Nhóm không nộp kèm gói dữ liệu ảnh/video và bỏ qua bước nộp file nhãn gán trên dữ liệu có rủi ro bản quyền nguồn (`QCD-25`). Báo cáo dưới đây trình bày đầy đủ phương pháp đo tự động đã xây dựng tại [`scripts/iaa_video.py`](../scripts/iaa_video.py), ngưỡng đánh giá chuẩn và 3 điểm gây bất đồng quy tắc lớn nhất giữa `v0` và `v1`.

## 1. Khung chỉ số & Ngưỡng đánh giá đồng thuận (`scripts/iaa_video.py`)

| Chỉ số | Cách tính trong `iaa_video.py` | Ngưỡng đạt chuẩn | Ý nghĩa chẩn đoán quy tắc |
|---|---|---|---|
| **F1 theo lớp** | Ghép cặp nhãn cùng lớp giữa 2 người trong từng frame (`IoU ≥ 0.5` cho `box`/`polygon`; khoảng cách trung bình `≤ 15 px` cho `polyline`), tính `2·TP / (N1 + N2)` | Càng gần `1.0` càng tốt (so với `team-gold` cần `≥ 0.85` để đạt 13/13 điểm) | Lớp có F1 thấp báo hiệu ranh giới vùng hoặc điều kiện "gán / không gán" của lớp đó trong Guideline chưa rõ. |
| **Độ lệch đường vạch (`px`)** | Khoảng cách điểm-đến-đoạn thẳng trung bình hai chiều giữa 2 `polyline` của cùng một vạch `lane` | **`≤ 5.0 px`** (quy ước Day 11) | Vượt `5 px` cho thấy hai người đặt tâm vạch khác nhau (mép trong vs tâm vạch sơn hoặc lệch nội suy ở vạch cong). |
| **Cohen's kappa** | `(p_o - p_e) / (1 - p_e)` tính trên chuỗi chữ ký thuộc tính (`color`, `line_type`, `sign_group`, `occluded`) của các cặp nhãn đã khớp hình học | **`≥ 0.80`** là tốt; **`< 0.60`** bắt buộc sửa quy tắc | Phát hiện trường hợp **F1 cao nhưng Kappa thấp**: hai người vẽ trùng khung nhưng hiểu khác nhau về thuộc tính ngữ nghĩa. |
| **ID switch** | Đếm số lần một `track_id` của người 1 đổi đối tác khớp sang `track_id` khác của người 2 ở các frame kế tiếp | **`0`** | Số lượng cao chứng tỏ quy tắc giữ/nối track khi vật bị xe máy che khuất chưa thống nhất. |
| **Flicker** | Đếm số mẫu `A → B → A` ở 3 frame liên tiếp của cùng 1 track khi trạng thái thực tế không đổi | **`0`** | Báo hiệu người gán vẽ/sửa rời từng frame thay vì cập nhật thuộc tính đúng tại frame chuyển trạng thái thật. |

## 2. Ba điểm dễ gây bất đồng nhất phát hiện trên `c01` & `c02` (đã xử lý sang `v1`)

1. **`c01` — Lớp `traffic_light` (nguy cơ giảm `Kappa` & phát sinh `Flicker`):**
   - **Vấn đề ở `v0`:** Bảng số đếm ngược nằm sát bên phải đèn xanh dễ khiến một người khoanh gộp còn người kia tách riêng; đồng thời quầng lóa pha xe ngược chiều ở giữa clip dễ làm người gán đổi tạm `color` sang `yellow`/`off` trong 1–2 frame (gây lỗi `flicker`).
   - **Giải pháp ở `v1` (`CR-nhom02-01`):** Chỉ khoanh hộp đèn chính 3 màu; giữ nguyên `color` của frame liền trước khi bị lóa tạm thời.

2. **`c01` & `c02` — Lớp `crosswalk` bị xe đè liên tục (nguy cơ giảm `F1` & tăng `ID switch`):**
   - **Vấn đề ở `v0`:** Ngưỡng chung "bị che `≤ 5 frame` giữ ID cũ" không phù hợp cho dải vạch qua đường rộng khi dòng xe máy nối đuôi đi qua suốt `10–15 frame`, dẫn tới một người cắt track làm đôi còn người kia giữ 1 polygon.
   - **Giải pháp ở `v1` (`CR-nhom02-02`):** Với vùng tĩnh `crosswalk`, miễn còn thấy `≥ 2` vạch định vị hai đầu (che `≤ 80%` diện tích) thì vẽ 1 polygon duy nhất giữ 1 ID suốt clip và bật `occluded = 1`.

3. **`c02` — Lớp `traffic_sign` trên dầm cầu sắt (nguy cơ giảm `F1` & `Kappa`):**
   - **Vấn đề ở `v0`:** Biển tròn viền đỏ ghi giới hạn gắn trực tiếp trên dầm cầu sắt dễ bị một người bỏ sót (tưởng ký hiệu cầu) hoặc chọn nhầm `sign_group = warning` thay vì `prohibition`.
   - **Giải pháp ở `v1` (`CR-nhom02-03`):** Chuẩn hoá theo QCVN 41 thuộc `sign_group = prohibition`, tách biển phụ khỏi mặt biển chính và mở track ngay khi đạt `≥ 12×12 px`.

## 3. Lệnh chạy tái lập khi có file xuất CVAT XML

```powershell
# Vòng 1 (v0)
python scripts/iaa_video.py --ann1 cvat_export/nhom02_c01_Hien_v0.xml --ann2 cvat_export/nhom02_c01_Nhung_v0.xml --clip c01 --round v0 --append-csv reports/agreement.csv
python scripts/iaa_video.py --ann1 cvat_export/nhom02_c02_Hien_v0.xml --ann2 cvat_export/nhom02_c02_Nhung_v0.xml --clip c02 --round v0 --append-csv reports/agreement.csv

# Vòng 2 (v1) sau khi áp dụng Guideline v1
python scripts/iaa_video.py --ann1 cvat_export/nhom02_c01_Hien.xml --ann2 cvat_export/nhom02_c01_Nhung.xml --clip c01 --round v1 --append-csv reports/agreement.csv
python scripts/iaa_video.py --ann1 cvat_export/nhom02_c02_Hien.xml --ann2 cvat_export/nhom02_c02_Nhung.xml --clip c02 --round v1 --append-csv reports/agreement.csv
```
