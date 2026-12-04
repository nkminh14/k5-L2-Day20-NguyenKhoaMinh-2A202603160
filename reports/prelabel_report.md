# Báo cáo Đánh giá Pre-label (Task 2)

- **Người thực hiện:** Nguyễn Khoa Minh
- **Công cụ chạy thực tế:** Giao diện Pre-label nội bộ (`localhost:8501`) với backend `tracking`
- **Cấu hình thực thi:** `model = yolo11n.pt` (trọng số COCO) · `tracker = bytetrack.yaml` · `range = [0, 20]` (20 frame/clip)

## 1. Cấu hình Model đã thử nghiệm

| Nhóm lớp mục tiêu (Road v2.0) | Model & Tracker chạy thử | Tập nhãn gốc của Model | Khả năng hỗ trợ thực tế |
|---|---|---|---|
| `traffic_light`, `traffic_sign` | `yolo11n.pt` + `bytetrack.yaml` | COCO (80 lớp) | Chỉ có lớp `traffic light` (có dấu cách) và `stop sign`; không có nhóm biển báo QCVN 41 và không xuất thuộc tính `color` |
| `lane`, `drivable`, `crosswalk` | `yolo11n.pt` + `bytetrack.yaml` | COCO (80 lớp) | **Không hỗ trợ** (COCO object detection không có lớp vạch làn, vùng xe chạy hay vạch qua đường) |

## 2. Kết quả chạy thử trên Clip 20 Frame

> Kết quả ghi nhận trực tiếp từ log thực thi tool (`Frame 0..19: 0 tracked detections`, `tracks: 0`, `tracked_boxes: 0`):

| Số track model sinh ra | Giữ nguyên (`Accept` — số / %) | Phải sửa (`Edit` — số / %) | Phải xoá (`Delete` — số / %) | Bỏ sót phải vẽ tay (`Missed`) | Số `ID switch` từ pre-label |
|---:|---|---|---|---|---:|
| `0` track | `0 (0.0%)` | `0 (0.0%)` | `0 (0.0%)` | **Toàn bộ phần tử đường trong clip** (`lane`, `drivable`, `crosswalk`, `traffic_sign`, `traffic_light` xa/nhỏ) | `0` (do không tạo được track) |

### Nguyên nhân kỹ thuật khiến Pre-label trả về `0 tracked detections`:
1. **Lệch hệ phân loại nhãn (Taxonomy mismatch):** Hệ nhãn dự án dùng Road v2.0 (`lane`, `drivable`, `crosswalk`, `traffic_light`, `traffic_sign`), trong khi `yolo11n.pt` mặc định dùng COCO (`traffic light` có khoảng trắng, `stop sign`) nên khi chưa ánh xạ tên lớp hoặc chạy trên cảnh không có đèn lớn, kết quả lọc ra `0` track.
2. **Đặc thù cảnh giao thông Việt Nam:** Biển báo tròn/vuông theo QCVN 41, đèn tín hiệu kích thước nhỏ ở xa hoặc bị lóa đèn ban đêm, vạch sơn mờ và mặt đường bị xe máy che khuất dày không nằm trong phân phối huấn luyện chuẩn của bản nano `yolo11n.pt`.
3. **Cấu hình mặc định của tool:** Tham số `dry_run: true` mặc định chỉ xuất log kiểm tra mà không đẩy trực tiếp vào CVAT nếu người dùng không tắt thủ công.

## 3. Ba nhóm đối tượng Model bỏ sót hoàn toàn trên cảnh Việt Nam

*(Đã đưa vào [`reports/edge_cases.csv`](edge_cases.csv))*

1. **Vạch phân làn & Vạch qua đường bị che khuất (`c01, c02, c03`):** `yolo11n.pt` hoàn toàn không có đầu ra `polyline`/`polygon` cho `lane` và `crosswalk`, đặc biệt khi bị dòng xe máy đè lên dưới gầm cầu hoặc chói đèn pha ban đêm.
2. **Biển báo giao thông Việt Nam theo QCVN 41 (`c02, c03, c06, c07`):** Bỏ sót 100% biển cấm tròn viền đỏ gắn trên dầm cầu sắt (`c02`), biển cấm rẽ (`c06, c07`) và biển chỉ dẫn người đi bộ qua đường màu xanh (`c02, c03`).
3. **Vùng xe chạy được trong ngõ nhỏ không vạch & cảnh tối (`c04, c05, c10`):** Không nhận diện được vùng mặt đường (`drivable`) khi thiếu vạch sơn giới hạn hoặc ánh sáng đèn pha hạn chế ban đêm.

## 4. Quyết định chốt phương án cho Round 1 (2 dòng lý do)

- **Lý do 1:** Không phụ thuộc vào đầu ra tự động của `yolo11n.pt` (COCO) cho 3 lớp hình học mặt đường (`lane`, `drivable`, `crosswalk`) và biển báo Việt Nam (`traffic_sign`) vì tỷ lệ bỏ sót là 100%, tránh tâm lý ỷ lại vào pre-label rỗng.
- **Lý do 2:** Chuyển sang sử dụng chế độ vẽ **`Track` + nội suy keyframe (interpolation)** trực tiếp trên CVAT (chỉ đặt keyframe ở frame đầu, cuối và frame đổi hướng) để vừa giữ ổn định 1 ID xuyên suốt 20 frame vừa nhanh hơn sửa nhãn sai.
