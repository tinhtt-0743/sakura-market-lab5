# 運営支援システム — LAB-5 Backlog & GitHub Project

- **Dự án:** Hệ thống hỗ trợ vận hành chợ thủy sản (khách hàng hư cấu)
- **Mã học viên:** `tinhtt-0743` (GitHub account)
- **Đề:** Product A — sàn đấu giá thủy sản

## 1. Tổng quan

- **Bản LAB-4 làm gốc:** bộ spec nộp ngày **11/12/2026** (`LAB4-specs-ProductA.zip`). Gồm 30 SPEC màn hình, 22 API, 16 DETAIL, DB D-01…D-35 và ADR-001…014.
- **PREMISE.md có thay đổi.** Có 7 chỗ sửa hoặc thêm so với LAB-4, phát hiện trong lúc break task. Có 6 giả định bổ sung và 6 vấn đề đã chốt hướng.
- **Backlog:**
  - 13 epic, 55 story, 180 task lá, tổng 248 issue.
  - 486 SWP (đã review), 972 giờ.
  - 4 milestone (R1–R4), 7 sprint 2 tuần, từ 30/11/2026 đến 05/03/2027. Đã trừ ngày nghỉ của team (1/1, Tết 04–10/02 giả định). Mốc sau khi xếp lại: R1 19/01, R2 27/01, R3 26/02, R4 02/03/2027.
- **Hạng mục ràng buộc đặc thù:** 完納奨励金 là epic riêng [#174](https://github.com/tinhtt-0743/sakura-market-lab5/issues/174), gồm 11 story và 45 task. Mọi task mang label `constraint:完納奨励金`.
- **Sprint giả lập đã chạy:** **Sprint 1** (30/11–11/12/2026). Đã đóng 44/63 SWP, chi tiết ở [progress-report.md](progress-report.md).
- **Quy tắc GitHub:** theo Sun* GitHub Project Guideline v1.2 ([wiki nội bộ](https://wiki.sun-asterisk.com/bin/view/Processes/GitHub%20Project%20Management/GitHub%20Project%20Guideline/), cần đăng nhập Sun*; các quy tắc đã dùng tóm tắt ngay dưới):
  - Label tracker `type:*`, `team:*`.
  - Tiêu đề dạng `[Tracker] Tên`.
  - Status theo workflow Epic, Story và Dev Task.
  - Các field mặc định: Target Version (Iteration), Priority, Estimated time, Spent time, Start/Due Date, Story Point.
  - Story Point và Estimated time của Story/Epic là **tổng của task con**. Muốn cộng cả cột thì lọc `label:type:devtask,type:testdesign,type:investigation,type:documentation` (chỉ task lá), nếu không sẽ bị cộng 3 lần.

## 2. Link

| Mục | Link |
|---|---|
| Repo (public) | https://github.com/tinhtt-0743/sakura-market-lab5 |
| GitHub Project (public) | https://github.com/users/tinhtt-0743/projects/1 |
| Báo cáo HTML skill chấm SWP | [reports/swp-report.html](reports/swp-report.html) — xem render: https://htmlpreview.github.io/?https://github.com/tinhtt-0743/sakura-market-lab5/blob/main/reports/swp-report.html |
| Burndown Sprint 1 | [reports/sprint1-burndown.svg](reports/sprint1-burndown.svg) |
| View trên Project (guideline mục 5.1.1) | `Sprint 1 Board` (Board theo Status) · `Backlog（マイルストーン別）` (Table) · `Sprint 別（タスク）` (Table, nhóm theo Iteration) · `完納奨励金` (lọc label ràng buộc) · `Board 全体` · `Roadmap（Epic・Story）` |

Đã mở thử repo, Project và báo cáo HTML bằng cửa sổ ẩn danh, không đăng nhập. Cả ba đều xem được.

## 3. Cấu trúc repo

| File/thư mục | Nội dung |
|---|---|
| `README.md` | File này |
| `PREMISE.md` | Tiền đề: backlog khác LAB-4 ở đâu, giả định bổ sung, hướng đã chốt |
| `task-breakdown.md` | Nguyên tắc chia task, spec → issue, hạng mục ràng buộc đặc thù, chỗ hở của spec |
| `estimate.md` | Issue mẫu skill chấm, cách quy giờ, tổng theo epic, so với LAB-1 |
| `progress-report.md` | Báo cáo tiến độ Sprint 1 (tiếng Nhật, viết theo dạng gửi khách; số nội bộ như hệ số giờ/SWP để ở `estimate.md`) |
| `AI-report.md` | Cách dùng AI, review output, điểm đặc biệt |
| `reports/` | Báo cáo HTML của skill chấm SWP, burndown SVG và bảng số |
| `skills/swp-scoring/` | Skill tự viết: ma trận Scope × Complexity → SWP, chọn mẫu review, xuất HTML |
| `backlog/` | `backlog.yaml` (break từ spec), `gaps.yaml`, `review.yaml` (kết quả review SWP vòng 1), `pl-review.yaml` (chấm mù vòng 2), `backlog-scored.json`, `sprint-plan.json`, `sprint1-simulation.yaml`, `github-state.json` (map key → số issue) |
| `scripts/` | Script đẩy issue/sub-issue, tạo Project + field, xếp sprint, vẽ burndown, render tài liệu |
| `docs-src/` | Bản nguồn của 6 file MD (chứa `{{KEY}}`, script render thay bằng link issue) |

## 4. Spec → epic

| Spec (LAB-4) | Epic trên Project | Ghi chú |
|---|---|---|
| `system-design/database-design/MARKET_DB_CHANGES.md` (D-01…D-35, §6 migration), `_common/common-spec.md`, `error-codes.md`, `api-list.md`, ADR-002/009/011 | [#1](https://github.com/tinhtt-0743/sakura-market-lab5/issues/1) 基盤 | Đường găng của dự án là chuỗi migration DB. 3 task 精算分 đặt ở đây vì R1 cần (PREMISE P-5) |
| `auth/`, `accounts/` (SCR-001/006/007, API-AUTH-02, API-ACC-01), ADR-013 | [#38](https://github.com/tinhtt-0743/sakura-market-lab5/issues/38) 認証・アカウント | C-17 (MFA ngoài) còn mở |
| `home/` (SCR-004, API-BD-01, BD_OPEN_DETAIL) | [#55](https://github.com/tinhtt-0743/sakura-market-lab5/issues/55) 業務日運用 | Mốc 02:00 cố định trong code (ADR-014 nhóm C) |
| `participants/` (SCR-008/009/047, API-PRT-01, 2 DETAIL), ADR-006 | [#60](https://github.com/tinhtt-0743/sakura-market-lab5/issues/60) 参加者・参加資格 | 2 cấp quyền pháp lý (許可／承認) |
| `lots/` (SCR-012…015, API-LOT-01…04, 3 DETAIL) | [#74](https://github.com/tinhtt-0743/sakura-market-lab5/issues/74) ロット | Bước 目利き vẫn do người làm |
| `trades/` (SCR-017…020/037, API-TRD-01…03, 2 DETAIL) | [#91](https://github.com/tinhtt-0743/sakura-market-lab5/issues/91) 相対取引・せり結果 | Ràng buộc 相対取引: amount floor (D-30), dòng đảo, ngày mở khóa, 与信. Label `constraint:相対取引` |
| `deliveries/` (SCR-025/026, API-DLV-01, DLV_RECORD_DETAIL) | [#121](https://github.com/tinhtt-0743/sakura-market-lab5/issues/121) 引渡し | — |
| `corrections/` (SCR-022…024, API-COR-01/02, 2 DETAIL), ADR-003 | [#131](https://github.com/tinhtt-0743/sakura-market-lab5/issues/131) 訂正 | Task duyệt đính chính đã tách đôi sau review SWP |
| `reconciliation/` (SCR-028/029, API-BD-02…04, BD_LOCK_DETAIL), ADR-004 | [#150](https://github.com/tinhtt-0743/sakura-market-lab5/issues/150) 照合・ロック | — |
| `payments/` (SCR-048/049, API-PAY-01, PAY_RECORD_DETAIL) | [#164](https://github.com/tinhtt-0743/sakura-market-lab5/issues/164) 支払・精算 | — |
| `incentives/` (SCR-033/034/050, API-INC-01…03, INC_CALC_DETAIL, INC_RULE_DETAIL), ADR-005/012/014 | [#174](https://github.com/tinhtt-0743/sakura-market-lab5/issues/174) **完納奨励金** | **Ràng buộc đặc thù của đề.** Tách thành 45 task, 4 Investigation (C-01/02/07/18) |
| `audit/` (SCR-039/040), ADR-009 | [#231](https://github.com/tinhtt-0743/sakura-market-lab5/issues/231) 監査ログ | — |
| `architecture.md`, ADR-001, MARKET_DB_CHANGES §6, PREMISE G-4 | [#238](https://github.com/tinhtt-0743/sakura-market-lab5/issues/238) 本番環境・移行 | C-14/C-19 (cloud, Supabase Pro) |
| `PREMISE.md` LAB-4 §7.1 (9 FT ngoài phạm vi) | — | Không tạo issue, lý do ở `task-breakdown.md` §2 |
