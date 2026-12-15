# AI-report — LAB-5

Công cụ: Claude Code (desktop). Bên trong có 1 phiên chính làm "lead" điều phối và 1 subagent break task. Các script Python do AI viết, chạy qua `gh` CLI.

## 1. Skill và prompt cho từng việc

| Việc | Skill / cách làm | Prompt chính (tóm tắt) |
|---|---|---|
| Đọc đề, đọc guideline | Trình duyệt trong app, đọc trang S*Learn và wiki *GitHub Project Guideline v1.2* (gồm ảnh workflow Epic/Story/Dev Task) | "Tạo epic/issue/sub-issue trên GitHub Project theo guideline này" + URL. AI trích ra: label tracker, dạng tiêu đề `[Tracker]`, field mặc định, status của từng workflow |
| **Break task** | 1 subagent `general-purpose`, chạy nền. Đầu vào là toàn bộ `specs/` LAB-4 | Prompt có: (1) luật tracker của guideline; (2) độ hạt 2–16h, 1 người, 1 điều kiện xong; (3) **bắt buộc** tách 完納奨励金 thành epic riêng, liệt kê sẵn các trục tách (version, chọn bậc, có thuế/chưa thuế, kỳ hạn, batch, chênh lệch, màn hình, TC-INC); (4) schema YAML cố định; (5) với mỗi task lá chỉ cho **đề xuất Scope/Complexity kèm căn cứ, không tự tính SWP hay giờ**; (6) tự kiểm: YAML parse được, không trùng key, `depends_on` tồn tại, mọi SCR/API/DETAIL đều được map hoặc nằm trong `not_issued` |
| **Chấm SWP** | Skill tự viết `skills/swp-scoring` (ma trận 4×4, 5 luật chọn mẫu, xuất HTML) | Tách 2 vai: agent break task chỉ chấm thô, skill tính điểm và chọn mẫu, lead review từng mẫu và ghi lý do vào `backlog/review.yaml` |
| **Quy giờ** | Quy tắc cố định 2h/SWP nằm trong skill | Không cho AI ước giờ tự do từng issue, tránh lệch giữa các role |
| Xếp sprint | Script `plan-sprints.py` | Theo phụ thuộc, năng lực từng người (6h/ngày), thứ tự milestone R1 → R4 |
| **Agent ghi SWP lên Project** | `push-issues-to-github.py` (REST: issue, sub-issue, label, milestone) → `push-project-to-github.py` (GraphQL: tạo Project, field, Iteration, gán item) | Script chỉ đọc `backlog-scored.json`. **Field Story Point chỉ nhận SWP đã qua review.** Skill chưa chạy lại sau review thì Project không bị cập nhật. Ghi trạng thái vào `github-state.json` nên chạy lại không tạo trùng |
| **Báo cáo tiến độ** | `sprint1-simulation.yaml` (kịch bản giả lập), `generate-burndown.py` (SVG + bảng), AI viết `progress-report.md` bằng tiếng Nhật | "Lấy số từ dữ liệu, không ước", và "chỗ lệch kế hoạch phải chỉ ra nguyên nhân (phụ thuộc nối tiếp hay chờ khách)" |
| Viết tài liệu | AI viết `docs-src/*.md` có placeholder `{{KEY}}`. `render-docs.py` thay bằng link issue thật | Mọi số trong tài liệu phải đối chiếu được với dữ liệu trong `backlog/` |

## 2. Review output của AI — P2-11 / P2-12

Các gate review:
- (a) Lead đọc kết quả của subagent.
- (b) Skill chọn mẫu và lead review từng mẫu.
- (c) Script tự kiểm (parse, phụ thuộc, độ phủ spec, SWP 13).
- (d) Đối chiếu số trong báo cáo với dữ liệu thô trước khi publish.
- (e) **Người (học viên)** quyết định: chọn guideline, cho phép tạo repo/Project **public**, tự cấp quyền `project` cho `gh`, và **duyệt bản cuối trước khi nộp**.

| Bước | Vấn đề phát hiện trong output của AI | Xử lý |
|---|---|---|
| Break task (subagent) | Báo cáo 4 mâu thuẫn trong spec LAB-4 (D-21, ADR-014, U-4/D-29, SCR-025/026). Đây là phát hiện thật, không phải lỗi của agent | Lead kiểm từng dòng trích dẫn rồi đưa vào PREMISE P-1…P-4 |
| Break task | 3 task 完納奨励金 nằm ngoài epic [#174](https://github.com/tinhtt-0743/sakura-market-lab5/issues/174). Có vẻ trái yêu cầu "tách riêng" | Giữ ở [#34](https://github.com/tinhtt-0743/sakura-market-lab5/issues/34), vì cảnh báo 与信 của R1 cần dùng (P-5). Vẫn gắn label `constraint:完納奨励金` để lọc được |
| Chấm SWP | [#137](https://github.com/tinhtt-0743/sakura-market-lab5/issues/137) bị chấm S3×C4=8 nhưng gộp 4 quy tắc | Tách thành [#137](https://github.com/tinhtt-0743/sakura-market-lab5/issues/137) và [#138](https://github.com/tinhtt-0743/sakura-market-lab5/issues/138) |
| Chấm SWP | Tiện ích CSV bị chấm thấp (thiếu chống injection), 2 Investigation bị chấm cao | Sửa 3 điểm, có lý do ở `estimate.md` §1 |
| Xếp sprint v1 | Mọi task phụ thuộc bị dồn vào **ngày cuối sprint**. Nhìn tổng giờ thì hợp lý, nhưng lịch không thể làm được | Thêm "con trỏ thời gian theo người". Task không kịp trong sprint thì đẩy sang sprint sau |
| Xếp sprint v2 | **Bỏ qua milestone**: R1 rải ra cả 7 sprint, mốc R1 thành 03/2027 | Sắp theo milestone trước priority. R1 về lại 14/01/2027 (trước khi xếp lại lần 3) |
| Xếp sprint v3 (sau review PL) | Không tính ngày nghỉ, không tính việc dở dang của Sprint 1, để 1 QA làm hết Test Design → R3 bị dồn vào tuần sau Tết, QA1 quá tải | Thêm lịch nghỉ Việt Nam và phần dở dang (xếp đầu Sprint 2), khóa Sprint 1. Cho FE nhận Test Design khi QA hết chỗ (7 task, 3 của R3). Mốc R3 lùi từ 15/02 về 26/02, báo cho khách ở `progress-report.md` §5 |
| Đẩy GitHub | Bị secondary rate limit. Dừng giữa chừng sinh ra **1 issue mồ côi (#23)** chưa ghi vào state | Kiểm số issue trên GitHub so với state, ghi bù #23. Thêm log retry |
| **Báo cáo tiến độ (tô hồng)** | Bản nháp AI viết "6 story đã xong toàn bộ task", thực tế **chỉ 1** ([#2](https://github.com/tinhtt-0743/sakura-market-lab5/issues/2)). "7 câu hỏi khách" thực tế là **6** | Chạy script tính lại status rollup từ dữ liệu, sửa câu chữ. **Bài học:** câu tổng kết của AI nghe hợp lý nhưng không có số đi kèm. Từ đó mọi con số trong báo cáo đều lấy từ script |
| Estimate | So với LAB-1, LAB-5 thấp hơn 3–4 lần. AI có thể chỉ giải thích "do bỏ test execution" | Ghi rõ đây cũng là **tín hiệu 2h/SWP lạc quan** (Sprint 1 vượt 9%), thành rủi ro R-5 |

**Quality gate (P2-12) — nói rõ ai review:**
- Cổng 1 (script): tự kiểm pass, gồm 0 lỗi SWP 13, 0 phụ thuộc gãy, 30/30 SCR + 22/22 API + 16/16 DETAIL được map.
- Cổng 2 (AI review chéo): phiên AI chính (khác agent break task) review 65/65 mẫu, sửa 4. **Đây vẫn là AI, không phải người.** Lý do "Giữ" của 61 mẫu còn lại phần lớn viết theo luật chọn mẫu (38 mẫu chung 1 câu), nên chưa đủ làm bằng chứng review từng issue.
- Cổng 3 (AI review độc lập, sau khi đã push): 1 agent reviewer không biết cách làm, đọc repo và Project với vai PL. Tìm ra: tổng cột LAB-1 lệch 15 MD, số story In Progress ghi 11 (thực tế 12), % vượt theo role chỉ do 1 task, milestone GitHub chưa có ngày, kế hoạch chưa có lịch nghỉ và buffer. Đã sửa hết. Agent này cũng có 1 chỗ sai: tính nghỉ Tết Tây của Nhật cho team làm theo lịch Việt Nam. Phiên chính kiểm lại và đổi thành rủi ro Tết Nguyên đán (R-7).
- Cổng người (học viên): chọn guideline, cho phép tạo repo/Project public, tự cấp quyền `project` cho `gh`, đọc kết quả review và quyết định sửa gì, duyệt bản cuối trước khi nộp.
- Cổng 4 (chấm mù 12 mẫu, vai senior PL): phiếu chấm đầu tiên (chỉ có tiếng Nhật kỹ thuật và ma trận) quá khó đọc với học viên, nên học viên yêu cầu AI đóng vai senior PL chấm, chỉ hỏi người những điểm không tự chốt được. AI chấm mù khớp 6/12. Đọc spec giải quyết thêm 5. 1 điểm hỏi học viên bằng câu nghiệp vụ dễ hiểu (test duyệt đồng thời: test tay hay script), học viên chọn script, task giữ 5 SWP và điều kiện xong được bổ sung. Chi tiết ở `estimate.md` §1 và `backlog/pl-review.yaml`.
- **Còn thiếu:** vẫn chưa có dev thật chấm mù. Cổng 4 là AI chấm, người chỉ quyết 1 điểm. Bài học: hỏi người bằng câu nghiệp vụ (chọn A hay B, ảnh hưởng gì) hiệu quả hơn đưa phiếu chấm điểm kỹ thuật.

## 3. Điểm đặc biệt trong cách dùng AI — P2-07 / P2-13

**Hiệu quả:**
- **Tách "đề xuất" khỏi "tính toán".** AI chỉ đề xuất Scope/Complexity kèm căn cứ, còn SWP và giờ do script tính. Review chỉ cần đọc căn cứ, không phải đoán vì sao ra 5 điểm.
- **Mọi thứ đi qua file dữ liệu:** `backlog.yaml` → `review.yaml` → `backlog-scored.json` → GitHub. Sửa 1 chỗ thì chạy lại script là board, báo cáo HTML và tài liệu cùng đổi. Chạy lại không tạo trùng.
- **Báo cáo tổng hợp bằng AI (P2-13) có số kiểm được.** Bảng trạng thái và burndown sinh từ dữ liệu. AI chỉ viết phần diễn giải, và phần diễn giải được đối chiếu lại với số.

**Chưa tốt, cần cải thiện khi làm thật:**
- Sprint 1 là **giả lập do AI dựng kịch bản**. Dự án thật phải lấy Status/Spent time từ Project qua API, không lấy từ YAML.
- Review SWP vẫn chủ yếu là AI (cổng 2 và 4). Vòng 2 đã thêm 6 mẫu ngẫu nhiên ngoài luật.
- Bản đầu của kế hoạch không có lịch nghỉ và buffer milestone. AI xếp lịch "đúng toán" nhưng thiếu kiến thức vận hành (Tết, ngày nghỉ của khách); phải do PL bổ sung.
- Đẩy 248 issue qua REST mất khoảng 30 phút vì rate limit. Khi làm thật nên tạo theo lô và dùng GraphQL `createIssue` gộp nhiều mutation trong 1 request.
- Token: subagent break task tốn khoảng 280k token. Lần sau tách theo epic, chạy song song 3–4 agent với context hẹp hơn.

**Chưa có ý tưởng:** cách để AI tự phát hiện "tô hồng" trong câu chữ mà không cần script đối chiếu cho từng câu.
