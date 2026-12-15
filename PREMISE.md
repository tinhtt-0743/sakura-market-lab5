# PREMISE — Backlog LAB-5 khác bản LAB-4 (nộp 11/12/2026) ở đâu

Không nộp lại bộ spec. Các chỗ sửa dưới đây là quyết định áp cho backlog. Bộ spec LAB-4 sẽ được sửa theo trong task Documentation [#230](https://github.com/tinhtt-0743/sakura-market-lab5/issues/230) và lúc code từng story.

## 1. Spec thêm / bỏ / sửa so với LAB-4

| # | Spec (mã/file) | Thêm/Bỏ/Sửa | Trước → sau | Vì sao (nguồn cụ thể) | Issue bị ảnh hưởng |
|---|---|---|---|---|---|
| P-1 | `MARKET_DB_CHANGES.md` D-21 (dòng 58) | Sửa | CHECK `account_type` ghi `staff/participant` → `staff/external` | Phát hiện khi break: chính biểu thức ràng buộc cùng dòng, `ACC_FUNCTIONS.md:146`, D-35 và bảng RLS §3 đều dùng `external`. Chỉ phần mô tả của D-21 sót lại từ trước vòng DEV/QA | [#46](https://github.com/tinhtt-0743/sakura-market-lab5/issues/46), [#22](https://github.com/tinhtt-0743/sakura-market-lab5/issues/22) |
| P-2 | `ADR-014` dòng 31 | Sửa | `participants.expires_on` → `participants.valid_to` | ADR-014 viết sau, lấy nhầm tên cột. D-03, SCR-047, PRT_SET_STATUS_DETAIL và PRT_QUALIFICATION_CHECK đều dùng `valid_to` | [#62](https://github.com/tinhtt-0743/sakura-market-lab5/issues/62), [#70](https://github.com/tinhtt-0743/sakura-market-lab5/issues/70) |
| P-3 | `MARKET_DB_CHANGES.md` §5 U-4 (dòng 157) | Sửa | Gắn trigger `audit_row` cho cả bảng kết quả tính toán → **không gắn** (theo D-29) | U-4 mâu thuẫn với D-29 (v0.3.0, viết sau). Các bảng này DELETE+INSERT mỗi lần tính lại, audit sẽ sinh log rác. Truy vết qua trạng thái của `incentive_periods` | [#17](https://github.com/tinhtt-0743/sakura-market-lab5/issues/17) |
| P-4 | `reconciliation/SCR-029_SPEC.md` §6 dòng 6 | Sửa | Màn ghi 引渡し SCR-025 → SCR-026 | SCR-025 là bảng trạng thái. `common-spec.md` §1 liệt kê màn ghi là SCR-026. Sót lại từ lúc sửa common-spec ở vòng DEV/QA | [#30](https://github.com/tinhtt-0743/sakura-market-lab5/issues/30), [#129](https://github.com/tinhtt-0743/sakura-market-lab5/issues/129) |
| P-5 | `incentives/INC_FUNCTIONS.md` §2.2 `incentive_units` | Sửa (tách) | 1 hàm gồm 精算分, kỳ hạn và 完納 → phần 精算分 thuế ngoài/thuế trong chuyển sang 基盤 (R1). Kỳ hạn và 完納 ở lại epic 奨励金 (R3) | Khi xếp phụ thuộc: cảnh báo 与信 của 相対取引 (`TRD_CONFIRM_DETAIL` 4.5, R1) cần số dư thuế trong. Không thể chờ epic 奨励金 ở R3 | [#35](https://github.com/tinhtt-0743/sakura-market-lab5/issues/35), [#36](https://github.com/tinhtt-0743/sakura-market-lab5/issues/36), [#95](https://github.com/tinhtt-0743/sakura-market-lab5/issues/95), [#200](https://github.com/tinhtt-0743/sakura-market-lab5/issues/200), [#201](https://github.com/tinhtt-0743/sakura-market-lab5/issues/201) |
| P-6 | `MARKET_DB_CHANGES.md` §6.1 (14 bước migration chạy 1 lượt) | Sửa | Chạy 1 lượt → tách theo release. Thêm cột (bước 4) làm trước ở R1. Backfill/constraint riêng của 奨励金 (§6.2-2/3, phần 奨励金 của bước 6) chuyển sang R3 | LAB-4 giả định release 1 lần. Backlog chia R1–R3. Cột cho phép NULL nên tính năng 奨励金 của prototype vẫn chạy đến R3 | [#9](https://github.com/tinhtt-0743/sakura-market-lab5/issues/9), [#11](https://github.com/tinhtt-0743/sakura-market-lab5/issues/11), [#176](https://github.com/tinhtt-0743/sakura-market-lab5/issues/176), [#206](https://github.com/tinhtt-0743/sakura-market-lab5/issues/206), [#243](https://github.com/tinhtt-0743/sakura-market-lab5/issues/243) |
| P-7 | `INC_CALC_DETAIL.md` 4.6-2, CHECK của `incentive_delta_causes` | Thêm (có điều kiện) | Nguyên nhân chênh lệch chỉ có `correction`/`payment` → thêm `trade` cho giao dịch ghi vào ngày được mở khóa | C-18 giả định cho mở khóa tháng đã chốt và ghi chênh lệch sang tháng sau. Nhưng logic hiện tại không bắt được giao dịch thêm trong ngày mở khóa. Hỏi khách trong Sprint 2 ([#216](https://github.com/tinhtt-0743/sakura-market-lab5/issues/216)). Task [#217](https://github.com/tinhtt-0743/sakura-market-lab5/issues/217) đã có trong backlog (Sprint 5) nhưng **chỉ làm nếu khách cho phép** | [#216](https://github.com/tinhtt-0743/sakura-market-lab5/issues/216), [#217](https://github.com/tinhtt-0743/sakura-market-lab5/issues/217) |

## 2. Giả định bổ sung

| Giả định | Chỗ spec/RFP để ngỏ | Ảnh hưởng tới issue/estimate |
|---|---|---|
| A-1: `buyer_outstanding` tính trên toàn bộ 精算分 chưa 完納, không giới hạn kỳ. Đo p95 bằng dữ liệu 1 năm | D-20 và TRD_FUNCTIONS §2.7 chưa có mục tiêu p95 | [#95](https://github.com/tinhtt-0743/sakura-market-lab5/issues/95), [#247](https://github.com/tinhtt-0743/sakura-market-lab5/issues/247). Nếu chậm thì thêm index hoặc materialize (chưa tính giờ) |
| A-2: Dữ liệu test TC-INC-07b tạo ngày nghỉ chợ bằng script, ghi thẳng vào `market_calendar` | FT-051 (lịch chợ) nằm ngoài phạm vi LAB-4, không có màn hình | [#228](https://github.com/tinhtt-0743/sakura-market-lab5/issues/228): phần tạo ngày nghỉ đã nằm trong phạm vi task (S2×C3=3) |
| A-3: 受付票 in bằng trình duyệt, mẫu đơn giản chỉ có các mục bắt buộc | C-06 chưa chỉ định mẫu (kính ngữ, lịch Nhật, logo) | [#78](https://github.com/tinhtt-0743/sakura-market-lab5/issues/78). Khi có mẫu thật thì tạo Change Request |
| A-4: Team giả định 7 người: BE×2, FE×2, QA×1, INF×0.5, BrSE×0.5. Mỗi người làm 6h hiệu quả/ngày, sprint 2 tuần | RFP không nêu quy mô team | Toàn bộ `sprint-plan.json`. Field 「想定担当」 trên Project |
| A-5: Dùng 1 repo chung cho quản lý, BE và FE. Guideline gợi ý tách repo Management/BE/FE, ở đây phân biệt bằng label `team:*` | Đề LAB-5 yêu cầu nộp 1 repo | Không ảnh hưởng estimate |
| A-6: Dùng lại prototype LAB-2 (Next.js + Supabase): `api-route-helpers.ts`, form login, harness test DB | LAB-4 không nói rõ code prototype có được dùng lại không | Route Handler và filter chấm SWP 1 (2h). Xem `estimate.md` §2 luật R5 |
| A-7: Team làm theo lịch nghỉ Việt Nam. Tết 2027 nghỉ 04–10/02 (5 ngày làm việc). Khi QA1 hết chỗ, FE viết Test Design, QA1 review | Lịch nghỉ chính thức năm 2027 chưa công bố. Chỉ có 1 QA | `sprint-plan.json`, mốc R1–R4. 7 task Test Design (3 của R3) do FE làm. Lịch Tết khác giả định thì xếp lại |

Các giả định trên chỉ lấp chỗ spec hoặc RFP để ngỏ. Không giả định nào ghi đè quy tắc RFP đã nêu rõ (02:00, 4 lần/năm, maker≠checker…).

## 3. Hướng đã chốt

| Vấn đề | Các phương án ở LAB-4 | Phương án chốt | Vì sao |
|---|---|---|---|
| C-01: 完納 xét theo giá có thuế hay chưa thuế | Có thuế (cách hiểu của mình, ADR-012) / Chưa thuế (theo ví dụ trong 質疑書) | Code để **chuyển được ở 1 chỗ**. Test design giữ **cả 2 bộ kỳ vọng**. Khách chưa trả lời | Không để câu trả lời của khách chặn R3. Nếu đợi mới code thì trễ 1 sprint ([#201](https://github.com/tinhtt-0743/sakura-market-lab5/issues/201), [#229](https://github.com/tinhtt-0743/sakura-market-lab5/issues/229)) |
| C-18: mở khóa ngày thuộc tháng 奨励金 đã chốt | Không cho mở / Cho mở và ghi chênh lệch sang tháng sau | **Chưa chốt — nghiêng về "cho mở"**. Backlog giữ task có điều kiện ([#217](https://github.com/tinhtt-0743/sakura-market-lab5/issues/217)); nếu khách không cho thì chặn yêu cầu mở khóa tháng đã chốt (sửa [#158](https://github.com/tinhtt-0743/sakura-market-lab5/issues/158)) | Câu hỏi đặt ở Sprint 2, trả lời trước Sprint 5 là kịp. Bổ sung P-7 |
| Migration DB | Chạy 14 bước 1 lượt (§6.1) / Tách theo release | **Tách theo release** (P-6) | Có release R1 sớm cho nghiệp vụ hằng ngày |
| `incentive_units` | 1 hàm dùng chung (INC_FUNCTIONS §2.2) / Tách | **Tách** (P-5) | Bỏ phụ thuộc ngược R1 → R3 |
| Audit cho bảng kết quả tính toán | U-4 (có) / D-29 (không) | **Không** (P-3) | D-29 mới hơn. Tránh log rác |
| C-17: MFA cho tài khoản bên ngoài | Email (câu trả lời QA-012-b) / TOTP (ADR-013) | **Giữ TOTP**, làm trước RLS và kiểm tra aal2. Cách cấp tài khoản xác nhận lại trong [#48](https://github.com/tinhtt-0743/sakura-market-lab5/issues/48) | Không có SCR-002 thì tài khoản ngoài chưa dùng được, nhưng aal2 là nền của ADR-011 |
