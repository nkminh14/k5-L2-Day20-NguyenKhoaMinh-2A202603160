# Guideline v0 · Bản mẫu 1 trang để nhóm điền ở Task 1

- **Nhóm:** `...` · **Ngày:** `...` · **Guideline owner (Round 1):** Cao Thị Thúy Hiền
- **Tham chiếu Road v2.0 (9 lớp hợp lệ):** `lane` (polyline), `road_curb`, `crosswalk`, `drivable` (polygon), `traffic_light` (box + màu đèn), `traffic_sign` (box + nhóm biển), `stop_line`, `road_arrow`, `road_text`.
- **Lưu ý bắt buộc:** **Không gán** xe máy, ô tô, xe tải, xe buýt, người đi bộ, người đi xe đạp; khi các vật này che phần tử đường thì đánh dấu phần tử đường là `occluded`.

## 1. Bảng chọn 4–5 lớp chính (điền sau khi xem `contact_sheet.jpg`)

| Lớp được chọn | Kiểu hình (Polyline / Polygon / Box) | Thuộc tính bắt buộc | Lý do chọn (dựa trên 10 clip của nhóm) |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
| | | | |

## 2. Năm quy tắc quan trọng nhất cho video (nhóm tự chốt ở Task 1)

1. **Giữ ID qua các frame (`QCV-21`):**
2. **Xử lý khi bị xe máy / vật cản che và hiện lại (`occluded`):**
3. **Điều kiện kết thúc một track (`QCV-24`):**
4. **Điều kiện mở track mới:**
5. **Thời điểm đổi thuộc tính theo thời gian (`QCV-22`, chống flicker):**

## 3. Vùng không gán (Exclusion Zones)

- Chữ ngày giờ, tốc độ, logo, tọa độ GPS in trên hình:
- Nắp capo / thân xe gắn camera:
- Vết bẩn, lóa nắng, nước mưa trên kính:
- Vùng loại trừ khác (nếu có):

## 4. Gán thử 3 Frame & Danh sách ca chưa rõ (ghi đồng thời vào `reports/edge_cases.csv`)

- **3 frame gán thử (mỗi người 1 frame khác nhau):** Minh (`...`), Nhung (`...`), Hiền (`...`).
- **Ít nhất 3 ca còn phân vân:**
  1.
  2.
  3.
