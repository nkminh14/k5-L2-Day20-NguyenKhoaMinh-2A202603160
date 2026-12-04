# Hướng dẫn Dữ liệu & `sources.csv` (Task 0)

Sao chép [`sources.example.csv`](sources.example.csv) thành `sources.csv` tại thư mục gốc làm việc (hoặc trên Google Drive nhóm; file `sources.csv` thật được chặn bởi `.gitignore` để bảo vệ thông tin chủ xe).

## Checklist bắt buộc trước mốc Coach kiểm (10:05)

1. **Số lượng & Quy cách (`QCD-27`):**
   - **10 video gốc khác nhau** (`raw/v01.mp4`…`v10.mp4`), từ 720p trở lên, quay ngang, góc nhìn phía trước gắn cố định trên xe, thấy rõ mặt đường nửa dưới hình.
   - Mỗi video chỉ cắt **1 đoạn liên tục 4 giây** ở tốc độ **5 fps** → đúng **20 frame / clip** (`001`…`020`), chiều rộng **1280 px**, tổng **200 frame**.
2. **Đủ 4 loại cảnh bắt buộc trong 10 clip:**
   - `≥ 2` giao lộ có đèn tín hiệu (`giao_lo_co_den`)
   - `≥ 2` đường có vạch làn rõ (`vach_ro`)
   - `≥ 2` hẻm, vạch mờ hoặc không vạch (`hem_vach_mo`)
   - `≥ 2` đoạn nhiều biển báo (`nhieu_bien_bao`)
   - *(Khuyến nghị)* `≥ 1` clip ban đêm hoặc trời mưa (`dem` / `mua`)
   - Chọn **2 clip khó nhất làm overlap (`overlap = yes`)**: ít nhất 1 giao lộ có đèn (`c01`) và 1 đoạn vạch mờ / xe máy che nhiều (`c02`).
3. **Nguồn & Giấy phép hợp lệ (`QCD-25`):**
   - `tu_quay`: Người quay **không phải người lái**, kẹp giá cố định, tuân thủ luật giao thông.
   - `dashcam_nguoi_than`: Ghi tên viết tắt chủ xe + `"chủ xe đồng ý dùng nội bộ"`.
   - `creative_commons`: Ghi URL, tên kênh, giấy phép `CC BY` (ghi vào `sources.csv` trước khi tải bằng `yt-dlp`).
   - **Tuyệt đối loại bỏ:** Standard YouTube License, video re-up TikTok/Facebook không rõ chủ, video quay dọc/tua nhanh/rung mạnh/cảnh tai nạn, chữ/logo che > 10% hình, hoặc video quay khi người quay đang lái xe.
4. **Quyền riêng tư (`QCD-26`):**
   - Mọi ảnh trích xuất đưa lên slide, Google Form hay bảng chung phải **làm mờ mặt người, biển số xe** và **che tọa độ GPS**.
