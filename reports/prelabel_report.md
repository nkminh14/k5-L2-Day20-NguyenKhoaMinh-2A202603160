# Báo cáo Đánh giá Pre-label (Task 2)

- **Người thực hiện:** Nguyễn Khoa Minh
- **Clip thử nghiệm (20 frame, ưu tiên clip riêng có giao lộ):** `c...`
- **Chế độ sử dụng:** `[ ] Chạy model trực tiếp` / `[ ] Dùng gói pre-label dự phòng của lớp` *(đánh dấu rõ nếu dùng dự phòng)*

## 1. Cấu hình Model theo lớp nhãn

| Nhóm lớp nhãn | Model & Phiên bản | Nguồn trọng số huấn luyện | Ghi chú cách chạy / ngưỡng confidence |
|---|---|---|---|
| Vạch làn, vùng xe chạy (`lane`, `drivable`...) | `...` *(VD: YOLOP / CLRNet / SegFormer)* | `...` | `...` |
| Đèn tín hiệu, biển báo (`traffic_light`, `traffic_sign`) | `...` *(VD: YOLOv8 COCO)* | `...` | `...` |

## 2. Kết quả kiểm tra 10 Track đầu tiên trên CVAT

> Có thể chạy `python scripts/prelabel_acceptance.py --prelabel ... --edited ...` để đối chiếu tự động.

| Số track kiểm | Giữ nguyên (`Accept` — số / %) | Phải sửa (`Edit` — số / %) | Phải xoá (`Delete` — số / %) | Bỏ sót phải vẽ thêm (`Missed` — số track) | Số `ID switch` trước khi sửa |
|---:|---|---|---|---|---:|
| 10 | `... (...%)` | `... (...%)` | `... (...%)` | `...` | `...` |

## 3. Ba lỗi bỏ sót tiêu biểu trên cảnh giao thông Việt Nam

*(Đồng bộ 3 ca này sang [`reports/edge_cases.csv`](edge_cases.csv))*

1. **`c... f...–f...`:** `...` *(VD: Vạch làn bị đàn xe máy che khuất liên tục khiến model đứt đoạn/bỏ sót hoàn toàn).*
2. **`c... f...–f...`:** `...` *(VD: Biển báo cấm theo QCVN 41 hoặc biển phụ Việt Nam không nằm trong tập nhãn COCO).*
3. **`c... f...–f...`:** `...` *(VD: Đèn tín hiệu đếm ngược hoặc màu đèn dưới trời chói nắng không được gán thuộc tính màu).*

## 4. Quyết định chốt Pre-label cho Round 1 (2 dòng lý do)

- **Lý do 1:** `...`
- **Lý do 2:** `...`
