# Guideline v1 · Quy tắc Gán nhãn Đã chuẩn hoá (Task 5)

- **Nhóm 02:** Nguyễn Khoa Minh · Vũ Thị Nhung (`Guideline owner` Round 2) · Cao Thị Thúy Hiền
- **Ngày cập nhật:** `2026-12-04` · **Phiên bản:** `v1` (nâng cấp đề xuất từ [`guideline_v0.md`](guideline_v0.md) qua 3 Form [`CR-nhom02-01..03`](../reports/change_requests.csv); lịch sử chi tiết tại [`changelog.md`](changelog.md))

## 1. Các quy tắc giữ nguyên từ Guideline v0

- **5 lớp nhãn chính (Road v2.0):** `lane` (`polyline` — `line_type`, `color`), `drivable` (`polygon`), `traffic_light` (`box` — `color` mutable), `traffic_sign` (`box` — `sign_group`), `crosswalk` (`polygon`). Không gán phương tiện và người tham gia giao thông.
- **Quy tắc vẽ vạch & kết thúc track (`QCV-21`, `QCV-24`):** Vạch đứt thuộc cùng một làn đường vẽ thành **1 polyline liên tục** đi dọc tâm chuỗi nét đứt; bật `Outside` đúng tại frame phần tử rời hẳn khung hình hoặc kết thúc trước giao lộ; độ lệch vạch cho phép `≤ 5 px`.
- **Vùng không gán (đã cập nhật đầy đủ lỗi dữ liệu loại D):**
  - Chữ watermark `/ CUA BAC GATE` góc dưới trái (`c03`); ngày giờ & tọa độ GPS góc dưới phải (`c04, c05`); dòng `WEBVISION` + giờ + tọa độ GPS sát mép dưới (`c10`).
  - Mép taplo, cột chữ A, cần gạt mưa của xe gắn camera (`c04, c05, c10`).
  - Bóng phản chiếu hộp khăn giấy xanh trên kính (`c04`), vết lóa kính bên phải (`c10`), vùng ngoài tầm đèn pha quá tối (`c10` — loại C) và tâm quầng chói trắng đèn pha ngược chiều (`c01`).

## 2. Ba quy tắc bổ sung & chỉnh sửa đề xuất từ v0 → v1 (chờ Coach duyệt trên Form lớp)

| Mã form (`cr_id`) | Quy tắc cũ (v0) | Quy tắc mới chuẩn hoá (v1 — cụ thể, kiểm tra được) | Bằng chứng (`clip`, `frame`) | Phạm vi lớp áp dụng |
|---|---|---|---|---|
| `CR-nhom02-01` | Khoanh `traffic_light` và đổi `color` tại frame đổi màu thật | Chỉ khoanh hộp đèn tín hiệu chính (đỏ-vàng-xanh), **không gộp** bảng số đếm ngược tách rời. Khi đèn bị lóa sáng tạm thời 1–2 frame do đèn pha nhưng chu kỳ không đổi, **giữ nguyên `color` của frame liền trước**; chỉ gán `off` khi đèn tắt hẳn suốt clip. | `c01 f00–f19` | `traffic_light` (`c01, c03, c07, c08, c09`) |
| `CR-nhom02-02` | Áp chung ngưỡng bị che `≤ 5 frame` giữ ID cũ cho mọi lớp | Giữ ngưỡng `≤ 5 frame` cho vật nhỏ/hẹp (`lane`, `traffic_sign`); **tách quy tắc riêng cho `crosswalk`**: miễn còn thấy `≥ 2` vạch sơn định vị hai đầu dải (bị xe che `≤ 80%` diện tích), vẽ **1 polygon liên tục giữ 1 ID duy nhất** suốt clip và bật `occluded = 1`. | `c01 f05–f19`, `c02 f00–f16` | `crosswalk`, `drivable` (`c01–c03, c07–c09`) |
| `CR-nhom02-03` | Mở track biển `≥ 12×12 px`, chưa quy định biển dầm cầu & biển phụ | Biển tròn viền đỏ nền trắng gắn trên dầm cầu/cổng giới hạn chiều cao, tải trọng bắt buộc gán `traffic_sign` với `sign_group = prohibition` (theo QCVN 41). Chỉ khoanh viền mặt biển chính (**không gộp** biển phụ tách rời bên dưới); mở track ngay frame đầu đạt `≥ 12×12 px`. | `c02 f00–f19`, `c07 f00–f09` | `traffic_sign` (`c02, c03, c06, c07`) |
