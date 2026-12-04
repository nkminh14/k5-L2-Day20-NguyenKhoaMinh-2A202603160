# Cấu hình Task & Xuất dữ liệu CVAT (`cvat_export/`)

## Quy ước đặt tên & Cấu hình nhãn (theo mục 6 & mục 7 của bài Lab)

- **File nhãn CVAT (dán vào tab `Raw` khi tạo Project):** [`labels.json`](labels.json)
- **Bảng danh sách 12 task cần tạo:** [`tasks.csv`](tasks.csv)
- Thay tiền tố `nhom` bằng mã nhóm chính thức trên lớp (ví dụ `team01`).
- **Ảnh đầu vào mỗi clip:** `frames/c01/nhom_c01_001.jpg` … `nhom_c01_020.jpg` (bắt buộc đánh số `%03d` để CVAT xếp đúng thứ tự thời gian).
- **Task cho overlap clip (`c01`, `c02`):** Tạo task riêng cho từng người gán nhãn (`nhom_c01_Hien`, `nhom_c01_Nhung` và tương tự cho `c02`). Hai người gán độc lập ở Round 1, không trao đổi trước Task 5.
- **Bản chuẩn `team-gold` (Task 6):** Sau khi cập nhật `guideline_v1.md` và sửa các track bị ảnh hưởng ở Round 2, Reviewer đối chiếu và chốt thêm 2 file `nhom_c01_team_gold.xml` và `nhom_c02_team_gold.xml`.
- **Định dạng xuất bắt buộc:** `CVAT for video 1.1` (`.xml`), lưu vào thư mục `cvat_export/` trên Drive nộp bài (tổng cộng 14 file XML: 4 file cá nhân cho 2 overlap clip + 2 file `team-gold` + 8 file cho 8 clip riêng `c03`–`c10`).

## Lưu ý thao tác Track trên CVAT

1. Dùng chế độ **Track** (keyframe + interpolation), không vẽ từng frame rời (`Shape`).
2. Vật còn trong cảnh thì giữ nguyên 1 ID (`QCV-21`). Khi bị xe máy/ô tô che tạm thời, bật thuộc tính `occluded = true` (`QCV-24`).
3. Chỉ đổi thuộc tính (ví dụ `color` của `traffic_light`) đúng tại frame thực tế đổi trạng thái để tránh lỗi `flicker` (`QCV-22`).
