# Guideline v1 · Bản cập nhật sau khi Coach duyệt Form (Task 5)

- **Nhóm:** `...` · **Ngày:** `...` · **Phiên bản:** `v1` (nâng cấp từ [`guideline_v0.md`](guideline_v0.md), đối chiếu chi tiết tại [`changelog.md`](changelog.md))

## 1. Các quy tắc giữ nguyên từ Guideline v0

- Giữ nguyên danh sách lớp nhãn chính, vùng không gán (exclusion zones) và các quy tắc video ở `v0` không nằm trong danh sách sửa đổi bên dưới.
- Bổ sung vào **Vùng không gán** các lỗi dữ liệu loại `(D)` phát hiện ở Task 5 (nếu có, đồng thời đã ghi chú vào cột `note` của `sources.csv`; không thay thế clip sau 10:05).

## 2. Các quy tắc cập nhật theo Form được Coach duyệt (`Approve`)

> Mọi sửa đổi quy tắc bắt buộc phải có mã form `cr_id` đã được coach duyệt trong [`reports/change_requests.csv`](../reports/change_requests.csv).

| Mã form (`cr_id`) | Quy tắc cũ (v0) | Quy tắc mới (v1 — cụ thể, kiểm tra được) | Bằng chứng (`clip` + `frame`) | Lớp & số track bị ảnh hưởng (sửa ở Round 2) |
|---|---|---|---|---|
| `CR-nhom-01` | `...` | `...` | `c... f...–f...` | `...` |
| `CR-nhom-02` | `...` | `...` | `c... f...–f...` | `...` |
| `CR-nhom-03` | `...` | `...` | `c... f...–f...` | `...` |

## 3. Hướng dẫn áp dụng cho Round 2 (Task 6)

1. Người giữ vai sửa nhãn ở Round 2 chỉ rà soát và cập nhật đúng các track thuộc phạm vi bị ảnh hưởng trên 2 overlap clip (`c01`, `c02`).
2. Reviewer đối chiếu các bản sửa theo `v1` để chốt `nhom_c01_team_gold.xml` và `nhom_c02_team_gold.xml`.
