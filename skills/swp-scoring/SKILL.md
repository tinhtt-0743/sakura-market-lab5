---
name: swp-scoring
description: Chấm SWP (Story Weight Point) cho backlog YAML theo ma trận Scope × Complexity, chọn issue mẫu để người review, áp kết quả review, quy ra giờ và xuất báo cáo HTML. Dùng khi cần chấm point/giờ cho backlog trước khi đẩy lên GitHub Project.
---

# swp-scoring

Skill tự viết cho LAB-5. Agent đề xuất `scope` và `complexity` cho từng task lá. Skill tính SWP, chọn mẫu để kiểm và ghi kết quả đã review.

## Ma trận SWP (Scope × Complexity)

| Scope \ Complexity | C1 CRUD/hiển thị | C2 validate/quyền | C3 rule nhiều biến, tiền, đồng thời | C4 rule có version, đảo bút toán, spec còn mở |
|---|---|---|---|---|
| S1 một hàm/component, không đổi schema | 1 | 1 | 2 | 3 |
| S2 một màn hình HOẶC một API/RPC | 1 | 2 | 3 | 5 |
| S3 màn hình + API, hoặc nhiều RPC/bảng | 2 | 3 | 5 | 8 |
| S4 xuyên module / migrate dữ liệu | 3 | 5 | 8 | 13 → **bắt buộc tách** |

## Quy đổi giờ

Mỗi bậc SWP gắn với một mức giờ cố định: 1→2h, 2→4h, 3→6h, 5→10h, 8→16h (tức 2h/SWP). Task lá phải nằm trong khoảng 2–16h. Story và Epic lấy tổng của các task con.

## Chọn mẫu để người review

Skill tự chọn mẫu theo các luật sau (mỗi issue có thể khớp nhiều luật):

1. Mọi task SWP 8: dễ quá to, cần xem có tách được không.
2. Task `special: kannou` có complexity ≥ 3: đây là rule nhiều biến của đề.
3. Mọi task complexity 4.
4. Task có điểm bất thường so với loại: Test Design có scope ≥ 3, Documentation có SWP ≥ 5, Dev Task FE có complexity ≥ 3.
5. Task SWP 1 thuộc team backend: kiểm xem có bị chấm thấp không.

## Quy trình

```bash
# 1. Chấm, chọn mẫu, xuất HTML (review.yaml chưa có thì skill tạo khung)
python3 skills/swp-scoring/scripts/score-backlog.py backlog/backlog.yaml backlog/review.yaml reports/swp-report.html backlog/backlog-scored.json
# 2. Người review điền final_scope / final_complexity / reason vào review.yaml
# 3. Chạy lại lệnh ở bước 1: giá trị SWP cuối được ghi vào backlog-scored.json và báo cáo HTML
```

`backlog-scored.json` là đầu vào của script đẩy lên GitHub Project (`scripts/push-issues-to-github.py`). Field `Story Point` trên Project chỉ ghi SWP **đã qua review**.
