# Guideline v0 · Quy tắc Gán nhãn Video Road/SVM (1 trang)

- **Nhóm 02:** Nguyễn Khoa Minh (`Guideline owner` Round 1) · Vũ Thị Nhung · Cao Thị Thúy Hiền
- **Dữ liệu áp dụng:** 10 clip × 20 frame (`c01`–`c10`, rộng `1280 px`, `5 fps`). Không gán xe máy, ô tô, xe buýt, người đi bộ, người đi xe đạp; khi các đối tượng này che phần tử đường thì bật cờ **`Occluded`** trên CVAT.

## 1. Năm lớp nhãn chính được chọn (theo Road v2.0) & Lý do

> Qua `contact_sheet.jpg` của 10 clip, nhóm ghi nhận các phần tử xuất hiện gồm: vạch làn, vùng xe chạy, đèn tín hiệu, biển báo, vạch qua đường, mép đường (`road_curb`), vạch dừng (`c09`) và mũi tên mặt đường (`c07`). Nhóm chọn **5 lớp chính** có tần suất cao nhất để đảm bảo độ đồng thuận trong 30′ Round 1 (tạm bỏ `road_curb`, `stop_line`, `road_arrow`, `road_text`):

| Lớp nhãn | Kiểu vẽ CVAT | Thuộc tính bắt buộc | Lý do chọn trên bộ 10 clip của nhóm |
|---|---|---|---|
| `lane` | Polyline (Track) | `line_type`: `solid` / `dashed` / `double`<br>`color`: `white` / `yellow` | Xuất hiện ở `7/10` clip (`c01, c03, c06–c10`); dùng để đo độ lệch đường vạch `≤ 5 px`. |
| `drivable` | Polygon (Track) | *(dùng cờ `Occluded` mặc định)* | Có ở `10/10` clip; bắt buộc cho `3/10` clip ngõ nhỏ/đường tối không vạch (`c04, c05, c10`) và cảnh xe che dày (`c02`). |
| `traffic_light` | Box (Track) | `color`: `red` / `yellow` / `green` / `off` *(Mutable)* | Xuất hiện ở `5/10` clip giao lộ (`c01, c03, c07, c08, c09`, gồm overlap `c01`); kiểm soát lỗi `flicker`. |
| `traffic_sign` | Box (Track) | `sign_group`: `prohibition` / `warning` / `mandatory` / `indication` | Xuất hiện nhiều ở `4/10` clip (`c02, c03, c06, c07`, gồm overlap `c02` gầm cầu sắt). |
| `crosswalk` | Polygon (Track) | *(dùng cờ `Occluded` mặc định)* | Xuất hiện ở `6/10` clip giao lộ (`c01–c03, c07–c09`), thường xuyên bị xe máy/ô tô đè lên. |

## 2. Năm quy tắc cốt lõi cho chuỗi Frame Video

1. **Giữ ID xuyên suốt clip (`QCV-21`):** Bắt buộc vẽ bằng chế độ **Track** (không vẽ `Shape` rời). Mỗi phần tử đường thực tế giữ **1 ID duy nhất** suốt clip. Với vạch đứt (`dashed`), vẽ **1 polyline liên tục** đi dọc tâm chuỗi nét đứt của cùng một làn đường; không tách từng nét đứt thành nhiều ID.
2. **Xử lý khi bị phương tiện che khuất (`occluded`):** Khi vạch/biển/vùng đường bị xe máy, ô tô, xe buýt che một phần hoặc khuất tạm thời **≤ 5 frame liên tiếp** rồi hiện lại đúng hướng cũ (như `c02`, `c06`), **giữ nguyên ID cũ**, bật `Occluded` ở các frame bị che và dùng nội suy. Nếu khuất hoàn toàn **> 5 frame** hoặc không chắc cùng một vật, đóng track cũ (`Outside`) và mở track mới, đồng thời ghi vào `reports/edge_cases.csv`.
3. **Khi nào kết thúc một track (`QCV-24`):** Bật `Outside` ngay tại frame đầu tiên vật trượt hoàn toàn ra khỏi mép ảnh, hoặc tại điểm kết thúc thật của vạch phân làn ngay trước giao lộ (`c01, c07, c08, c09`).
4. **Khi nào mở track mới:** Mở track mới ngay frame đầu tiên phần tử lộ rõ ở phía xa/mép ảnh (biển báo, đèn tín hiệu đạt kích thước tối thiểu `12×12 px` đủ nhận diện màu/nhóm), hoặc khi bắt đầu đoạn vạch làn mới phía bên kia giao lộ.
5. **Đổi thuộc tính theo thời gian (`QCV-22`):** Thuộc tính `color` của `traffic_light` chỉ được đổi đúng tại frame đèn chuyển màu thật ngoài thực tế; không đổi màu qua lại giữa các frame liên tiếp do lóa đèn pha hoặc chói nắng (`flicker`).

## 3. Vùng không gán (Exclusion Zones)

- **Chữ, ngày giờ, tọa độ GPS in trên hình:** Dòng `/ CUA BAC GATE` góc dưới trái (`c03`); ngày giờ & GPS góc dưới phải (`c04, c05`); dòng `WEBVISION` + giờ + tọa độ GPS sát mép dưới (`c10`).
- **Phần xe gắn camera:** Mép taplo, cột chữ A và cần gạt mưa ở đáy khung hình (`c04, c05, c10`).
- **Vết bẩn / bóng phản chiếu kính:** Bóng phản chiếu hộp khăn giấy màu xanh góc dưới phải (`c04`), vết lóa đèn góc phải kính (`c10`) và tâm quầng chói trắng đèn pha ngược chiều (`c01`).

## 4. Gán thử 3 Frame & Các ca còn chưa rõ (đưa vào `edge_cases.csv`)

- **Phân công gán thử 3 frame:** Hiền (`c01` frame `010`), Nhung (`c02` frame `010`), Minh (`c04` frame `010`).
- **Các ca còn phân vân cần theo dõi ở Round 1:**
  1. **`c01` (giao lộ đêm):** Cụm đèn đếm ngược số giây nằm sát đèn xanh bên phải gộp chung vào 1 box `traffic_light` hay không gán đèn đếm ngược?
  2. **`c02` (gầm cầu sắt):** Dải `crosswalk` bị xe máy/ô tô che khuất phần lớn bề ngang — khoanh 1 polygon ước lượng toàn dải kèm `Occluded` hay chỉ vẽ phần vạch lộ ra?
  3. **`c02` & `c07` (biển báo):** Biển giới hạn chiều cao gắn trên dầm cầu (`c02`) và biển chính kèm biển phụ bên dưới (`c07`) gộp 1 box hay tách riêng?
  4. **`c10` (đường tối ban đêm):** Ranh giới phía xa của `drivable` cắt ngang tại tầm chiếu sáng của đèn pha hay kéo đến đường chân trời?
