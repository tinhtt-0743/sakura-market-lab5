# Task breakdown — từ spec LAB-4 ra backlog trên GitHub Project

## 1. Nguyên tắc chia task

**Cách dùng Epic → Issue → Sub-issue.** Theo Sun* GitHub Project Guideline v1.2, mục 3 (Tracker) và 3.2 (cấu trúc lưu issue):

| Cấp | Tracker / label | Là gì | Trên Project |
|---|---|---|---|
| Epic | `[Epic]` · `type:epic` | Mục đích nghiệp vụ (1 module lớn, ví dụ 完納奨励金) | Gắn milestone R1–R4. Status đi theo workflow Epic: New → In Progress → Closed |
| Story (sub-issue của Epic) | `[Story]` · `type:story` | 1 màn hình kèm logic và DB, hoặc 1 API/luồng nghiệp vụ. Body có **受入条件** | Status theo workflow Story (New → Issued Dev Task → In Progress → QA Testing → … → Closed) |
| Task (sub-issue của Story) | `[Dev Task]` + `team:backend` / `team:frontend` / `team:infrastructure` · `[Test Design]` · `[Investigation]` · `[Documentation]` | Đơn vị giao việc cho 1 người | Status theo workflow Dev Task (New → Investigated & Estimated → In Progress → In Review → Closed) |

`team:*` chỉ gắn cho `[Dev Task]` (guideline định nghĩa team cho Dev Task). Test Design, Investigation, Documentation phân biệt bằng tracker label; người làm xem ở field 「想定担当」.

**Độ hạt: chia tới đâu thì dừng.**
- Task lá phải do **1 người** làm trong **2–16 giờ** (SWP 1–8), và có **1 điều kiện xong kiểm được**.
- Gặp 1 trong các dấu hiệu sau thì phải tách:
  - Skill chấm ra SWP 13 (S4×C4). Đây là lỗi chặn của skill.
  - Task chạm cả BE lẫn FE.
  - Task gộp ≥ 2 quy tắc nghiệp vụ độc lập, ví dụ 取消行 với ロット数量 ở [#137](https://github.com/tinhtt-0743/sakura-market-lab5/issues/137) / [#138](https://github.com/tinhtt-0743/sakura-market-lab5/issues/138).
- Một story thường gồm:
  - BE: migration/RPC/RLS hoặc Route Handler.
  - FE: màn hình.
  - 1 Test Design.
- Chỗ spec còn mở thì tách thành **Investigation** riêng (câu C-xx), không nhét vào Dev Task.
- Dừng tách khi task con không còn giao được cho 2 người khác nhau làm song song.

**Ngoài backlog (cố ý, không phải bỏ sót).** Backlog chỉ chứa việc **build**: dev, test design, investigation, tài liệu đặc tả. Các việc sau chưa tách thành issue:

| Việc | Vì sao chưa tách | Khi nào thêm | Tham chiếu effort |
|---|---|---|---|
| Test execution (IT/ST), sửa bug | Số ca và số bug phụ thuộc test design đang làm | Mỗi milestone thêm 1 story `[Story] R{n} 結合テスト実施`, task theo bộ TC | LAB-1 P-03 66 MD. Đi vào ~50% năng lực còn trống (`estimate.md` §2) |
| NFR test (tải, phân quyền), DR | Chưa có mục tiêu p95 (A-1), RTO/RPO cần khách xác nhận | Sprint 4, trước R2 | LAB-1 WI-05/06: 35 MD |
| UAT, cutover, hypercare | Lịch UAT do khách quyết, chưa có | Khi chốt lịch R4 | LAB-1 WI-02/03/08: 77 MD |
| PM, BrSE (họp, dịch, báo cáo) | Overhead, không giao theo task | — | LAB-1 WI-10: 143 MD |

Vì vậy **tổng 972h không phải tổng chi phí dự án** và không dùng để báo giá.

**Định nghĩa xong (DoD).**

| Loại | Xong khi |
|---|---|
| Dev Task | PR có `Close #số` được merge (workflow Dev Task: In Review → Closed tự động). Có test DB/unit cho RPC. Lint và typecheck pass. Điều kiện 完了条件 trong body đạt |
| Test Design | Test case (ID, tiền điều kiện, kỳ vọng) được QA lead review. Có đủ test case cho mọi TC-xx mà spec nêu |
| Investigation | Có câu trả lời của khách (hoặc quyết định của PL) và đã ghi vào CONFIRMATION-LIST. Issue bị ảnh hưởng đã cập nhật |
| Story | Mọi sub-issue Closed → QA Testing Passed. Đóng sau UAT của milestone |
| Epic | Mọi story Closed |

**Field trên Project** (guideline mục 5.2):
- Status, Target Version (Iteration = Sprint 1…7), Priority.
- Estimated time = giờ, quy từ SWP.
- Spent time = giờ thực tế.
- Start Date / Due Date: lấy từ bộ xếp sprint.
- Story Point = **SWP đã review**.
- 想定担当: người phụ trách giả định. GitHub assignee là tài khoản của học viên vì guideline bắt buộc có ít nhất 1 assignee.

## 2. Spec → issue

| Spec | Epic | Issue / sub-issue | Phần spec chưa thành issue và vì sao |
|---|---|---|---|
| MARKET_DB_CHANGES §6.1/6.2, D-01…D-35 | [#1](https://github.com/tinhtt-0743/sakura-market-lab5/issues/1) | [#6](https://github.com/tinhtt-0743/sakura-market-lab5/issues/6) DB 移行 (6 task), [#13](https://github.com/tinhtt-0743/sakura-market-lab5/issues/13) 共通 DB ヘルパ, [#20](https://github.com/tinhtt-0743/sakura-market-lab5/issues/20) RLS | D-04/06/07/09/10/11 (thông báo, nhập tiền, xuất kế toán, đính kèm, xử lý lô ế, nháp): bảng chỉ dùng cho màn ngoài phạm vi 28 màn |
| common-spec, error-codes, api-list | [#1](https://github.com/tinhtt-0743/sakura-market-lab5/issues/1) | [#24](https://github.com/tinhtt-0743/sakura-market-lab5/issues/24) API 規約・CSV, [#28](https://github.com/tinhtt-0743/sakura-market-lab5/issues/28) 共通レイアウト・記録先業務日 | — |
| INC_FUNCTIONS §2.2 (精算分) | [#1](https://github.com/tinhtt-0743/sakura-market-lab5/issues/1) | [#34](https://github.com/tinhtt-0743/sakura-market-lab5/issues/34) (đưa lên R1, PREMISE P-5) | — |
| SCR-001, API-AUTH-02, ADR-013 | [#38](https://github.com/tinhtt-0743/sakura-market-lab5/issues/38) | [#39](https://github.com/tinhtt-0743/sakura-market-lab5/issues/39), [#45](https://github.com/tinhtt-0743/sakura-market-lab5/issues/45) | SCR-002/003/046 (đăng ký MFA, mật khẩu, PIN): ngoài phạm vi LAB-4. Việc cấp tài khoản ngoài xác nhận qua [#48](https://github.com/tinhtt-0743/sakura-market-lab5/issues/48) |
| SCR-006/007, API-ACC-01 | [#38](https://github.com/tinhtt-0743/sakura-market-lab5/issues/38) | [#49](https://github.com/tinhtt-0743/sakura-market-lab5/issues/49), [#51](https://github.com/tinhtt-0743/sakura-market-lab5/issues/51) | Dừng/mở/mở khóa tài khoản, tạo tài khoản ngoài: để phase sau (chưa có API ID) |
| SCR-004, API-BD-01 | [#55](https://github.com/tinhtt-0743/sakura-market-lab5/issues/55) | [#56](https://github.com/tinhtt-0743/sakura-market-lab5/issues/56) | — |
| SCR-008/009/047, API-PRT-01 | [#60](https://github.com/tinhtt-0743/sakura-market-lab5/issues/60) | [#61](https://github.com/tinhtt-0743/sakura-market-lab5/issues/61)…[#69](https://github.com/tinhtt-0743/sakura-market-lab5/issues/69) | Đăng ký/thẩm tra người tham gia (FT-005/006): để phase sau |
| SCR-012…015, API-LOT-01…04 | [#74](https://github.com/tinhtt-0743/sakura-market-lab5/issues/74) | [#75](https://github.com/tinhtt-0743/sakura-market-lab5/issues/75)…[#87](https://github.com/tinhtt-0743/sakura-market-lab5/issues/87) | Xử lý lô ế (FT-053, mục D của SCR-014): để phase sau |
| SCR-017…020/037, API-TRD-01…03 | [#91](https://github.com/tinhtt-0743/sakura-market-lab5/issues/91) | [#92](https://github.com/tinhtt-0743/sakura-market-lab5/issues/92) confirm_trade (8 task), [#101](https://github.com/tinhtt-0743/sakura-market-lab5/issues/101)…[#117](https://github.com/tinhtt-0743/sakura-market-lab5/issues/117) | Duyệt 2 người cho giao dịch lớn (QA-034), offline (SCR-041): ngoài phạm vi bản này |
| SCR-025/026, API-DLV-01 | [#121](https://github.com/tinhtt-0743/sakura-market-lab5/issues/121) | [#122](https://github.com/tinhtt-0743/sakura-market-lab5/issues/122)…[#128](https://github.com/tinhtt-0743/sakura-market-lab5/issues/128) | SCR-027 (ngoại lệ giao hàng): để phase sau |
| SCR-022…024, API-COR-01/02 | [#131](https://github.com/tinhtt-0743/sakura-market-lab5/issues/131) | [#132](https://github.com/tinhtt-0743/sakura-market-lab5/issues/132)…[#147](https://github.com/tinhtt-0743/sakura-market-lab5/issues/147) | — |
| SCR-028/029, API-BD-02…04 | [#150](https://github.com/tinhtt-0743/sakura-market-lab5/issues/150) | [#151](https://github.com/tinhtt-0743/sakura-market-lab5/issues/151)…[#158](https://github.com/tinhtt-0743/sakura-market-lab5/issues/158) | — |
| SCR-048/049, API-PAY-01 | [#164](https://github.com/tinhtt-0743/sakura-market-lab5/issues/164) | [#165](https://github.com/tinhtt-0743/sakura-market-lab5/issues/165), [#170](https://github.com/tinhtt-0743/sakura-market-lab5/issues/170) | Nhập CSV hàng loạt, sửa nhập tiền sai (C-12): để phase sau |
| SCR-033/034/050, API-INC-01…03, INC_CALC/INC_RULE_DETAIL | [#174](https://github.com/tinhtt-0743/sakura-market-lab5/issues/174) | [#175](https://github.com/tinhtt-0743/sakura-market-lab5/issues/175)…[#227](https://github.com/tinhtt-0743/sakura-market-lab5/issues/227) (45 task, xem §3) | Chi trả/bù trừ 奨励金, phát hành 精算書: thuộc hệ thống kế toán |
| SCR-039/040 | [#231](https://github.com/tinhtt-0743/sakura-market-lab5/issues/231) | [#232](https://github.com/tinhtt-0743/sakura-market-lab5/issues/232), [#236](https://github.com/tinhtt-0743/sakura-market-lab5/issues/236) | — |
| architecture.md, ADR-001, §6 | [#238](https://github.com/tinhtt-0743/sakura-market-lab5/issues/238) | [#239](https://github.com/tinhtt-0743/sakura-market-lab5/issues/239)…[#245](https://github.com/tinhtt-0743/sakura-market-lab5/issues/245) | — |
| README LAB-4 §7.1: FT-014, 031, 032, 037, 038, 039, 041, 050, 051 | — | — | **Không tạo issue.** LAB-4 chưa có detail design. FT-038 (báo cáo ngày, must) và FT-031/032 (chờ QA-028…030) sẽ tách issue ở vòng thiết kế tiếp. Trên Project ghi rủi ro ở `progress-report.md` R-4 |
| 23 màn LAB-1 còn lại (PREMISE LAB-4 §3), phiếu giao dịch/giao hàng PDF, công cụ nội bộ | — | — | Ngoài phạm vi detail design LAB-4 |

## 3. Hạng mục chịu ràng buộc đặc thù của đề

| Ràng buộc | Issue | Vì sao tách riêng |
|---|---|---|
| **完納奨励金**: phiên bản quy chế (ADR-014 nhóm A) | [#175](https://github.com/tinhtt-0743/sakura-market-lab5/issues/175) model + migrate bản cũ, [#179](https://github.com/tinhtt-0743/sakura-market-lab5/issues/179) 起票, [#183](https://github.com/tinhtt-0743/sakura-market-lab5/issues/183) 審査 (advisory lock, 4 lần/năm), [#188](https://github.com/tinhtt-0743/sakura-market-lab5/issues/188) SCR-034 | Quy chế có version, maker≠checker và giới hạn 4 lần/năm. Mỗi luật có test riêng; gộp lại thì không test và review được |
| **完納奨励金**: chọn version theo tháng, tra bảng bậc, làm tròn | [#194](https://github.com/tinhtt-0743/sakura-market-lab5/issues/194), [#195](https://github.com/tinhtt-0743/sakura-market-lab5/issues/195), [#196](https://github.com/tinhtt-0743/sakura-market-lab5/issues/196), [#197](https://github.com/tinhtt-0743/sakura-market-lab5/issues/197) (C-07) | 3 biến độc lập: version theo ngày đầu tháng, so tỷ lệ không làm tròn, cắt phần lẻ 1 lần. Prototype chọn version theo cuối tháng (sai) |
| **完納奨励金**: kỳ hạn thanh toán và xét 完納 | [#200](https://github.com/tinhtt-0743/sakura-market-lab5/issues/200), [#201](https://github.com/tinhtt-0743/sakura-market-lab5/issues/201), [#202](https://github.com/tinhtt-0743/sakura-market-lab5/issues/202) (C-01), [#203](https://github.com/tinhtt-0743/sakura-market-lab5/issues/203) (C-02) | C-01 (có thuế/chưa thuế) làm thay đổi mọi kỳ vọng. Tách để code chuyển được ở 1 chỗ |
| **完納奨励金**: batch tính tháng, chốt tháng | [#206](https://github.com/tinhtt-0743/sakura-market-lab5/issues/206)…[#211](https://github.com/tinhtt-0743/sakura-market-lab5/issues/211) | Khóa kỳ, lưu dòng chính/dòng chi tiết, 3 lý do chốt, route, migrate tháng cũ: mỗi phần có điểm lỗi riêng |
| **完納奨励金**: dòng chênh lệch sau khi chốt | [#213](https://github.com/tinhtt-0743/sakura-market-lab5/issues/213)…[#218](https://github.com/tinhtt-0743/sakura-market-lab5/issues/218) | Logic khó nhất: tính lại tháng cũ, chống ghi trùng, và nguyên nhân `trade` mới (C-18, PREMISE P-7) |
| **完納奨励金**: màn hình và dữ liệu test | [#219](https://github.com/tinhtt-0743/sakura-market-lab5/issues/219) SCR-033, [#223](https://github.com/tinhtt-0743/sakura-market-lab5/issues/223) SCR-050, [#227](https://github.com/tinhtt-0743/sakura-market-lab5/issues/227) TC-INC-01…13 (gồm 07b/07c) | Prototype tính lại bằng TS ở màn hình nên lệch với DB. Phải đổi sang đọc giá trị đã lưu |
| 相対取引 (giá trị giao dịch chính) | [#93](https://github.com/tinhtt-0743/sakura-market-lab5/issues/93)…[#100](https://github.com/tinhtt-0743/sakura-market-lab5/issues/100), [#137](https://github.com/tinhtt-0743/sakura-market-lab5/issues/137), [#138](https://github.com/tinhtt-0743/sakura-market-lab5/issues/138) (label `constraint:相対取引`) | amount floor (D-30), dòng đảo, ghi vào ngày mở khóa, cảnh báo 与信 qua `get_buyer_credit`, kiểm tư cách. Mỗi phần là 1 task |

Tổng cộng 48 task có label `constraint:完納奨励金`: 45 task trong [#174](https://github.com/tinhtt-0743/sakura-market-lab5/issues/174) và 3 task ở [#34](https://github.com/tinhtt-0743/sakura-market-lab5/issues/34), vì R1 cần trước (PREMISE P-5).

## 4. Chỗ hở / mâu thuẫn của spec LAB-4 phát hiện khi break

| Spec | Chỗ hở/mâu thuẫn | Xử lý |
|---|---|---|
| MARKET_DB_CHANGES D-21 vs ACC_FUNCTIONS:146, D-35, RLS §3 | `staff/participant` vs `staff/external` | Đã sửa thiết kế (PREMISE P-1) |
| ADR-014:31 vs D-03 | `expires_on` vs `valid_to` | Đã sửa thiết kế (PREMISE P-2) |
| MARKET_DB_CHANGES U-4 vs D-29 | Có hay không trigger audit cho bảng kết quả tính toán | Đã sửa thiết kế (PREMISE P-3) |
| SCR-029 §6 vs common-spec §1 | Màn ghi 引渡し SCR-025 vs SCR-026 | Đã sửa thiết kế (PREMISE P-4) |
| INC_FUNCTIONS §2.2 vs TRD_CONFIRM_DETAIL 4.5 | Hàm 精算分 thuộc R3 nhưng R1 cần dùng | Đã sửa thiết kế (PREMISE P-5) |
| INC_CALC_DETAIL 4.6-2 vs C-18 | Giao dịch thêm trong ngày mở khóa không thành dòng chênh lệch | Tạo issue làm rõ [#216](https://github.com/tinhtt-0743/sakura-market-lab5/issues/216) (Sprint 2). Thiết kế bổ sung có điều kiện ở PREMISE P-7, task [#217](https://github.com/tinhtt-0743/sakura-market-lab5/issues/217) chỉ làm khi khách cho phép |
| C-01 / ADR-012 / TC-INC-01…04/09 | 完納 xét có thuế hay chưa thuế | Tạo issue làm rõ [#202](https://github.com/tinhtt-0743/sakura-market-lab5/issues/202). Hướng chốt ở PREMISE §3 |
| C-02 / INC_CALC_DETAIL §6 | Đơn vị làm tròn thuế | Tạo issue làm rõ [#203](https://github.com/tinhtt-0743/sakura-market-lab5/issues/203) |
| C-07 / INC_RULE_DETAIL §5 / TC-INC-03 | Ví dụ áp dụng giữa tháng vs thiết kế chỉ áp dụng từ đầu tháng | Tạo issue làm rõ [#197](https://github.com/tinhtt-0743/sakura-market-lab5/issues/197) (đã trả lời: đầu tháng) |
| C-03・C-04 / §6.2-5 / D-12 | Giới hạn mua/ngày của prototype đổi nghĩa thành 与信枠 | Tạo issue làm rõ [#99](https://github.com/tinhtt-0743/sakura-market-lab5/issues/99) (đã trả lời) |
| C-05 / SCR-047 §6 | Bảng chuyển trạng thái tư cách là cách hiểu của mình | Tạo issue làm rõ [#72](https://github.com/tinhtt-0743/sakura-market-lab5/issues/72) (đã trả lời: đồng ý phương án của mình) |
| C-17 / ADR-013 / D-35 | Bắt buộc aal2 nhưng chưa có SCR-002, chưa có API tạo tài khoản ngoài | Tạo issue làm rõ [#48](https://github.com/tinhtt-0743/sakura-market-lab5/issues/48) |
| C-14・C-19 / ADR-001/013 | Quy định cloud, gói Supabase | Tạo issue làm rõ [#241](https://github.com/tinhtt-0743/sakura-market-lab5/issues/241) |
| D-20 / TRD_FUNCTIONS §2.7 | Không có mục tiêu p95 cho `buyer_outstanding` | Giả định (PREMISE A-1) |
| TC-INC-07b / D-08 / FT-051 | Cần ngày nghỉ chợ nhưng không có màn lịch | Giả định (PREMISE A-2) |
| SCR-012 / C-06 | Chưa có mẫu 受付票 | Giả định (PREMISE A-3) |
| INC_RULE_DETAIL §5 | Không có trạng thái nháp/trả lại/hủy trước hiệu lực | Để mở: thiết kế thay bằng "từ chối → lập lại". Còn cần hay không thì hỏi ở phase sau, không tạo issue để khỏi phình scope |
| INC_CALC_DETAIL 4.6-2(b) / C-12 | Nhập tiền sai không đảo được nhưng vẫn thành nguyên nhân chênh lệch | Để mở: chờ C-12. Bản này xử lý bằng audit log + sửa tay |
| SCR-006 / C-13 | Phạm vi công khai email nhân viên | Để mở: giữ như hiện tại (nhân viên nội bộ xem được), chỉnh RLS khi có trả lời |
| SCR-029 / C-11 / D-28 | Chưa định nghĩa xử lý lô ế khi khóa ngày | Để mở: bản này chỉ hiển thị ([#158](https://github.com/tinhtt-0743/sakura-market-lab5/issues/158)). Xử lý thuộc FT-053 |
