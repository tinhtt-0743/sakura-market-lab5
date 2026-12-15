# Estimate — SWP và giờ cho backlog LAB-5

**Báo cáo HTML của skill chấm SWP:** [`reports/swp-report.html`](reports/swp-report.html). Xem bản render: https://htmlpreview.github.io/?https://github.com/tinhtt-0743/sakura-market-lab5/blob/main/reports/swp-report.html

Skill: [`skills/swp-scoring/`](skills/swp-scoring/SKILL.md), tự viết.

- Agent break task đề xuất `scope` (1–4) và `complexity` (1–4) cho từng task lá, kèm 1 dòng căn cứ.
- Skill tính SWP theo ma trận, tự chọn mẫu theo 5 luật (R1–R5).
- Người review điền vào `backlog/review.yaml`. Skill chạy lại thì ghi SWP cuối vào field **Story Point** trên Project.

Ma trận (Scope × Complexity → SWP):

| | C1 CRUD/hiển thị | C2 validate/quyền | C3 rule nhiều biến, tiền, đồng thời | C4 version, đảo bút toán, spec còn mở |
|---|---|---|---|---|
| S1 1 hàm/component | 1 | 1 | 2 | 3 |
| S2 1 màn HOẶC 1 API/RPC | 1 | 2 | 3 | 5 |
| S3 màn + API, nhiều RPC/bảng | 2 | 3 | 5 | 8 |
| S4 xuyên module / migrate | 3 | 5 | 8 | 13 → bắt buộc tách |

## 1. Issue mẫu skill chọn để kiểm (65 issue)

**Luật chọn mẫu:**
- R1: SWP 8.
- R2: 完納奨励金 có C≥3.
- R3: C4.
- R4: điểm bất thường theo loại task. Gồm: Test Design có S≥3, Documentation có SWP≥5, FE có C≥3.
- R5: task BE có SWP 1.

Kết quả review: **sửa 4 issue**, gồm 1 tách task, 1 nâng điểm, 2 hạ điểm. Giữ nguyên 61 issue, có ghi lý do. Sau review, tổng SWP còn 486; trước review là 487 (chưa tính task tách mới).

Lý do giữ nguyên phần lớn mẫu:
- Luật R2 và R3 cố ý chọn rộng để người đọc lại toàn bộ phần 完納奨励金.
- Khi đọc lại spec, điểm C3/C4 đúng với số biến thật: version, có thuế/chưa thuế, kỳ hạn, chênh lệch.
- Task nào chấm quá to thì đã bị luật "SWP 13 = lỗi chặn" và luật R1 bắt.

| Issue | Luật chọn mẫu | Skill chấm (Scope × Complexity → SWP) | Bạn chốt | Lý do |
|---|---|---|---|---|
| [#27](https://github.com/tinhtt-0743/sakura-market-lab5/issues/27) [Dev Task] CSV ストリーム出力ユーティリティ（range ページング・インジェクション対策） | R5 | S1×C2=1 | **S2×C2=2** | Nâng S1→S2: ngoài paging range() còn phải chống CSV injection (csvCell) và test với >1000 dòng — không phải 1 hàm 2h. |
| [#72](https://github.com/tinhtt-0743/sakura-market-lab5/issues/72) [Investigation] C-05 参加資格の状態遷移表（4 状態＋期限切れ導出）の顧客確認 | R3 | S1×C4=3 | **S1×C3=2** | Hạ C4→C3: chỉ xin khách xác nhận bảng trạng thái mình đã đề xuất, không phải thiết kế lại. |
| [#137](https://github.com/tinhtt-0743/sakura-market-lab5/issues/137) [Dev Task] 取引訂正の承認：取消行（符号反転）・差額行の追記 | R1, R3 | S3×C4=8 | **S3×C3=5** | Tách: bản gốc S3×C4=8 gộp 4 việc (取消行・差額行・ロット数量・与信). Giữ phần bút toán ở đây (5), phần số lượng + 与信 sang E08-S02-T07 (S2×C3=3). |
| [#241](https://github.com/tinhtt-0743/sakura-market-lab5/issues/241) [Investigation] C-14・C-19 クラウド利用規程と Supabase プランの確認 | R3 | S1×C4=3 | **S1×C3=2** | Hạ C4→C3: C-19 (Supabase Pro) đã có hướng trong ADR-013, chỉ còn xác nhận quy định cloud. |
| [#10](https://github.com/tinhtt-0743/sakura-market-lab5/issues/10) [Dev Task] 共通バックフィル（§6.2-1・4・5・6・荷主） | R1 | S4×C3=8 | giữ | Giữ 8 (=16h, trần cho phép): việc liền mạch, tách ra thì 2 nửa phải test lại cùng nhau. |
| [#12](https://github.com/tinhtt-0743/sakura-market-lab5/issues/12) [Test Design] DB 移行リハーサル手順と検証 SQL | R4 | S3×C2=3 | giữ | Giữ: test design/FE này có nhiều tổ hợp rule thật (đã đọc spec), không phải chấm nhầm. |
| [#23](https://github.com/tinhtt-0743/sakura-market-lab5/issues/23) [Test Design] RLS マトリクステスト設計（§3 全表×10 列） | R4 | S3×C3=5 | giữ | Giữ: test design/FE này có nhiều tổ hợp rule thật (đã đọc spec), không phải chấm nhầm. |
| [#30](https://github.com/tinhtt-0743/sakura-market-lab5/issues/30) [Dev Task] 記録先業務日セレクタ（p_day 伝搬） | R4 | S2×C3=3 | giữ | Giữ: test design/FE này có nhiều tổ hợp rule thật (đã đọc spec), không phải chấm nhầm. |
| [#35](https://github.com/tinhtt-0743/sakura-market-lab5/issues/35) [Dev Task] 帰属業務日の再帰解決（ref_trade_id を根まで辿る） | R2 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#36](https://github.com/tinhtt-0743/sakura-market-lab5/issues/36) [Dev Task] 精算分の税抜請求・税込請求（税率ごと切捨て）関数 | R2 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#37](https://github.com/tinhtt-0743/sakura-market-lab5/issues/37) [Test Design] 精算分関数のテスト設計（帰属業務日・税率混在・全量訂正） | R2 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#48](https://github.com/tinhtt-0743/sakura-market-lab5/issues/48) [Investigation] C-17 外部アカウントの二段階認証方式（TOTP）とアカウント発行手順の確認 | R3 | S1×C4=3 | giữ | Giữ C4: spec còn mở (C-xx chưa trả lời) hoặc có version/đảo bút toán — rủi ro làm lại là thật. |
| [#81](https://github.com/tinhtt-0743/sakura-market-lab5/issues/81) [Dev Task] API-LOT-01 絞込み（状態・品目・販売方法） | R5 | S1×C1=1 | giữ | Giữ 1 (2h): Route Handler/filter mỏng, dùng lại api-route-helpers.ts của prototype. |
| [#98](https://github.com/tinhtt-0743/sakura-market-lab5/issues/98) [Dev Task] API-TRD-02 Route Handler（ack・auctioned_at・note・day） | R5 | S1×C2=1 | giữ | Giữ 1 (2h): Route Handler/filter mỏng, dùng lại api-route-helpers.ts của prototype. |
| [#99](https://github.com/tinhtt-0743/sakura-market-lab5/issues/99) [Investigation] C-03・C-04 与信枠の比較基準・移行値と取引金額の端数処理の確認 | R3 | S1×C4=3 | giữ | Giữ C4: spec còn mở (C-xx chưa trả lời) hoặc có version/đảo bút toán — rủi ro làm lại là thật. |
| [#100](https://github.com/tinhtt-0743/sakura-market-lab5/issues/100) [Test Design] confirm_trade のテスト設計（数量・資格・与信・業務日） | R4 | S3×C3=5 | giữ | Giữ: test design/FE này có nhiều tổ hợp rule thật (đã đọc spec), không phải chấm nhầm. |
| [#102](https://github.com/tinhtt-0743/sakura-market-lab5/issues/102) [Dev Task] SCR-017 入力フォーム（ロット選択・残数量・買受人コード候補・キーボード操作） | R4 | S2×C3=3 | giữ | Giữ: test design/FE này có nhiều tổ hợp rule thật (đã đọc spec), không phải chấm nhầm. |
| [#103](https://github.com/tinhtt-0743/sakura-market-lab5/issues/103) [Dev Task] SCR-017 判定パネル（get_buyer_credit）と与信警告の承知フロー | R4 | S2×C3=3 | giữ | Giữ: test design/FE này có nhiều tổ hợp rule thật (đã đọc spec), không phải chấm nhầm. |
| [#110](https://github.com/tinhtt-0743/sakura-market-lab5/issues/110) [Dev Task] API-TRD-01 page/per_page と絞込み | R5 | S2×C1=1 | giữ | Giữ 1 (2h): Route Handler/filter mỏng, dùng lại api-route-helpers.ts của prototype. |
| [#140](https://github.com/tinhtt-0743/sakura-market-lab5/issues/140) [Dev Task] API-COR-02 Route Handler（decision・ack） | R5 | S1×C2=1 | giữ | Giữ 1 (2h): Route Handler/filter mỏng, dùng lại api-route-helpers.ts của prototype. |
| [#141](https://github.com/tinhtt-0743/sakura-market-lab5/issues/141) [Test Design] review_correction のテスト設計（逆仕訳・差額・与信・ロック日） | R4 | S3×C3=5 | giữ | Giữ: test design/FE này có nhiều tổ hợp rule thật (đã đọc spec), không phải chấm nhầm. |
| [#148](https://github.com/tinhtt-0743/sakura-market-lab5/issues/148) [Dev Task] SCR-024 審査画面（比較表・追記行プレビュー・3 択） | R4 | S2×C3=3 | giữ | Giữ: test design/FE này có nhiều tổ hợp rule thật (đã đọc spec), không phải chấm nhầm. |
| [#167](https://github.com/tinhtt-0743/sakura-market-lab5/issues/167) [Dev Task] SCR-049 登録フォームと事前判定（税込残額・期日） | R4 | S2×C3=3 | giữ | Giữ: test design/FE này có nhiều tổ hợp rule thật (đã đọc spec), không phải chấm nhầm. |
| [#176](https://github.com/tinhtt-0743/sakura-market-lab5/issues/176) [Dev Task] incentive_rules 状態列・CHECK と incentive_rule_tiers 制約 | R2 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#177](https://github.com/tinhtt-0743/sakura-market-lab5/issues/177) [Dev Task] 既存規程版の移行（rate→段階 1 行・approved）と rate 削除 | R2 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#178](https://github.com/tinhtt-0743/sakura-market-lab5/issues/178) [Dev Task] 版の表示状態の導出（発効待ち・有効・失効） | R2 | S1×C3=2 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#180](https://github.com/tinhtt-0743/sakura-market-lab5/issues/180) [Dev Task] draft_incentive_rule の検証と保存（版番号採番） | R2 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#181](https://github.com/tinhtt-0743/sakura-market-lab5/issues/181) [Dev Task] API-INC-02 Route Handler（形式検証） | R5 | S1×C2=1 | giữ | Giữ 1 (2h): Route Handler/filter mỏng, dùng lại api-route-helpers.ts của prototype. |
| [#182](https://github.com/tinhtt-0743/sakura-market-lab5/issues/182) [Test Design] 規程版起票のテスト設計 | R2 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#184](https://github.com/tinhtt-0743/sakura-market-lab5/issues/184) [Dev Task] review_incentive_rule の共通判定と却下 | R2 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#185](https://github.com/tinhtt-0743/sakura-market-lab5/issues/185) [Dev Task] 規程版の承認（advisory lock による年 4 回判定・発効月判定） | R2, R3 | S2×C4=5 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#186](https://github.com/tinhtt-0743/sakura-market-lab5/issues/186) [Dev Task] API-INC-03 Route Handler | R5 | S1×C2=1 | giữ | Giữ 1 (2h): Route Handler/filter mỏng, dùng lại api-route-helpers.ts của prototype. |
| [#187](https://github.com/tinhtt-0743/sakura-market-lab5/issues/187) [Test Design] 規程版審査のテスト設計（年 4 回・同時承認） | R2, R3 | S2×C4=5 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#190](https://github.com/tinhtt-0743/sakura-market-lab5/issues/190) [Dev Task] SCR-034 起票フォーム（段階入力・ロールバック起票） | R2, R4 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#194](https://github.com/tinhtt-0743/sakura-market-lab5/issues/194) [Dev Task] effective_rule_for_month（月初基準の版選択） | R2, R3 | S1×C4=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#195](https://github.com/tinhtt-0743/sakura-market-lab5/issues/195) [Dev Task] 交付率の段階表引き（掛け算比較・閾値ちょうど上位） | R2 | S1×C3=2 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#196](https://github.com/tinhtt-0743/sakura-market-lab5/issues/196) [Dev Task] 奨励金額の算出と端数処理（floor(E×g×110/100) の 1 回切捨て） | R2 | S1×C3=2 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#197](https://github.com/tinhtt-0743/sakura-market-lab5/issues/197) [Investigation] C-07 月の途中で料率が変わる場合の扱い（質疑書例 3）の確認 | R2, R3 | S1×C4=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#198](https://github.com/tinhtt-0743/sakura-market-lab5/issues/198) [Test Design] 版選択・段階表引き・端数の単体テスト設計 | R2 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#200](https://github.com/tinhtt-0743/sakura-market-lab5/issues/200) [Dev Task] 支払期日 due(d)=d+N と期日内／期日後入金の集計 | R2 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#201](https://github.com/tinhtt-0743/sakura-market-lab5/issues/201) [Dev Task] 完納判定（税込基準・判定 5 種） | R2, R3 | S2×C4=5 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#202](https://github.com/tinhtt-0743/sakura-market-lab5/issues/202) [Investigation] C-01 完納判定を税込精算額で行うことの確認 | R2, R3 | S1×C4=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#203](https://github.com/tinhtt-0743/sakura-market-lab5/issues/203) [Investigation] C-02 税額の端数処理単位（精算分×税率ごとの切捨て）の確認 | R2, R3 | S1×C4=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#204](https://github.com/tinhtt-0743/sakura-market-lab5/issues/204) [Test Design] 完納判定のテスト設計（TC-INC-05・06・09・10） | R2 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#206](https://github.com/tinhtt-0743/sakura-market-lab5/issues/206) [Dev Task] 奨励金結果の列変更と既存月の期の移行（§6.2-3・D-14 制約） | R2 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#207](https://github.com/tinhtt-0743/sakura-market-lab5/issues/207) [Dev Task] calc_incentives の期の行ロックと事前判定（M_INC_03・M_INC_01） | R2 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#208](https://github.com/tinhtt-0743/sakura-market-lab5/issues/208) [Dev Task] 通常行・明細行の保存（当月結果の置換） | R2 | S3×C3=5 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#209](https://github.com/tinhtt-0743/sakura-market-lab5/issues/209) [Dev Task] 確定条件の判定（3 理由の判定順）と期の確定 | R2 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#210](https://github.com/tinhtt-0743/sakura-market-lab5/issues/210) [Dev Task] API-INC-01 Route Handler（month 検証・finalize） | R5 | S1×C2=1 | giữ | Giữ 1 (2h): Route Handler/filter mỏng, dùng lại api-route-helpers.ts của prototype. |
| [#211](https://github.com/tinhtt-0743/sakura-market-lab5/issues/211) [Test Design] 月次計算・確定のテスト設計（TC-INC-07・07b・07c・08） | R2 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#213](https://github.com/tinhtt-0743/sakura-market-lab5/issues/213) [Dev Task] 最も早い未確定期の判定（差分生成のスキップ条件） | R2 | S1×C3=2 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#214](https://github.com/tinhtt-0743/sakura-market-lab5/issues/214) [Dev Task] 差分原因の抽出と二重計上防止（部分 UNIQUE） | R2, R3 | S2×C4=5 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#215](https://github.com/tinhtt-0743/sakura-market-lab5/issues/215) [Dev Task] 確定時の版での再計算と差分行・原因行の保存 | R1, R2, R3 | S3×C4=8 | giữ | Giữ 8 (=16h, trần cho phép): việc liền mạch, tách ra thì 2 nửa phải test lại cùng nhau. |
| [#216](https://github.com/tinhtt-0743/sakura-market-lab5/issues/216) [Investigation] C-18 奨励金確定済みの月に属する業務日のロック解除と差額計上の確認 | R2, R3 | S1×C4=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#217](https://github.com/tinhtt-0743/sakura-market-lab5/issues/217) [Dev Task] ロック解除日に追加された取引を差分原因に追加（C-18 回答後） | R2, R3 | S2×C4=5 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#218](https://github.com/tinhtt-0743/sakura-market-lab5/issues/218) [Test Design] 差分行のテスト設計（TC-INC-04・13・二重計上） | R2, R3 | S2×C4=5 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#221](https://github.com/tinhtt-0743/sakura-market-lab5/issues/221) [Dev Task] SCR-033 計算・確定操作（確認ダイアログ・エラー表示） | R2, R4 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#224](https://github.com/tinhtt-0743/sakura-market-lab5/issues/224) [Dev Task] SCR-050 明細データ取得（保存明細／未計算時の参考値） | R2, R4 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#225](https://github.com/tinhtt-0743/sakura-market-lab5/issues/225) [Dev Task] SCR-050 計算根拠・判定理由・差分原因の表示 | R2, R4 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#228](https://github.com/tinhtt-0743/sakura-market-lab5/issues/228) [Test Design] 奨励金テストデータ投入スクリプトの設計（V1/V2・2027-05 前提） | R2 | S2×C3=3 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#229](https://github.com/tinhtt-0743/sakura-market-lab5/issues/229) [Test Design] 質疑書例のテスト設計（TC-INC-01〜03・11・12） | R2, R3 | S2×C4=5 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#230](https://github.com/tinhtt-0743/sakura-market-lab5/issues/230) [Documentation] INC_CALC_DETAIL・INC_RULE_DETAIL の改訂（C-01・C-02・C-07・C-18 回答反映） | R2 | S1×C3=2 | giữ | Giữ: rule 完納奨励金 nhiều biến (版・税込・期日・差分), điểm C3/C4 hợp lý; task đã đủ nhỏ (≤10h). |
| [#243](https://github.com/tinhtt-0743/sakura-market-lab5/issues/243) [Dev Task] 本番移行リハーサル（ステージング）と本番実施 | R1 | S4×C3=8 | giữ | Giữ 8 (=16h, trần cho phép): việc liền mạch, tách ra thì 2 nửa phải test lại cùng nhau. |
| [#246](https://github.com/tinhtt-0743/sakura-market-lab5/issues/246) [Test Design] 業務通しシナリオ（1 日・1 か月）のテスト設計 | R1, R4 | S4×C3=8 | giữ | Giữ 8 (=16h, trần cho phép): việc liền mạch, tách ra thì 2 nửa phải test lại cùng nhau. |
| [#247](https://github.com/tinhtt-0743/sakura-market-lab5/issues/247) [Test Design] 性能テスト設計（一覧・CSV・与信判定） | R4 | S3×C3=5 | giữ | Giữ: test design/FE này có nhiều tổ hợp rule thật (đã đọc spec), không phải chấm nhầm. |

### Review vòng 2: chấm mù 12 mẫu (vai senior PL)

Mục đích: kiểm xem điểm AI có đứng vững khi một người chấm **không xem trước** điểm AI, và bù chỗ yếu của vòng 1 (mẫu chỉ theo luật, lệch về 完納奨励金).

- **Chọn mẫu:** 6 task ngẫu nhiên trong 65 mẫu của skill, cộng 6 task ngẫu nhiên trong số skill **không** chọn (seed 20261215).
- **Người chấm:** AI (phiên chính) đóng vai senior PL, chấm mù chỉ từ tiêu đề, điều kiện xong và spec tham chiếu. Chỗ lệch thì đọc spec chi tiết để quyết. Chỗ phụ thuộc cách làm của team thì hỏi học viên.
- **Dữ liệu:** `backlog/pl-review.yaml`.

| Issue | PL chấm mù | AI | Chốt | Ai quyết | Lý do |
|---|---|---|---|---|---|
| [#137](https://github.com/tinhtt-0743/sakura-market-lab5/issues/137) | S2×C4=5 | S3×C3=5 | 5 | PL | Khác ô nhưng cùng điểm |
| [#194](https://github.com/tinhtt-0743/sakura-market-lab5/issues/194) | S1×C4=3 | S1×C4=3 | 3 | PL | Khớp |
| [#187](https://github.com/tinhtt-0743/sakura-market-lab5/issues/187) | S2×C3=3 | S2×C4=5 | **5** | **Học viên** | Test duyệt đồng thời phải có **script tự chạy song song**, không chỉ hướng dẫn test tay. Đã thêm vào điều kiện xong của issue |
| [#139](https://github.com/tinhtt-0743/sakura-market-lab5/issues/139) | S2×C4=5 | S2×C3=3 | 3 | PL | COR_REVIEW_DETAIL 4.6 chỉ INSERT 2 dòng, không đổi tiền/lô. PL chấm mù quá cao |
| [#73](https://github.com/tinhtt-0743/sakura-market-lab5/issues/73) | S2×C2=2 | S2×C3=3 | 3 | PL | Phải phủ mọi ô bảng chuyển trạng thái × loại → C3 |
| [#166](https://github.com/tinhtt-0743/sakura-market-lab5/issues/166) | S2×C3=3 | S2×C2=2 | 2 | PL | PAY_RECORD_DETAIL chỉ validate đầu vào, không tính số dư |
| [#208](https://github.com/tinhtt-0743/sakura-market-lab5/issues/208) | S3×C3=5 | S3×C3=5 | 5 | PL | Khớp |
| [#29](https://github.com/tinhtt-0743/sakura-market-lab5/issues/29) | S2×C2=2 | S2×C2=2 | 2 | PL | Khớp |
| [#52](https://github.com/tinhtt-0743/sakura-market-lab5/issues/52) | S3×C2=3 | S2×C2=2 | 2 | PL | Theo ma trận là 1 API → S2. 4h hơi chặt, **theo dõi giờ thực tế ở Sprint 3** |
| [#190](https://github.com/tinhtt-0743/sakura-market-lab5/issues/190) | S2×C3=3 | S2×C3=3 | 3 | PL | Khớp |
| [#118](https://github.com/tinhtt-0743/sakura-market-lab5/issues/118) | S2×C2=2 | S2×C2=2 | 2 | PL | Khớp |
| [#103](https://github.com/tinhtt-0743/sakura-market-lab5/issues/103) | S2×C2=2 | S2×C3=3 | 3 | PL | Phải xử lý gửi trùng và hạn mức cũ khi xác nhận → C3 |

**Kết quả:**
- Chấm mù khớp điểm AI ở **6/12** mẫu. Sau khi đọc spec chi tiết, **12/12 giữ điểm AI**: 5 chỗ PL giữ điểm AI (4 vì chấm mù thiếu thông tin, 1 vì theo đúng ma trận), 1 chỗ học viên chọn mức cao hơn, đúng bằng điểm AI.
- Lệch ở cả hai chiều (PL cao hơn 3 lần, thấp hơn 3 lần), không có xu hướng AI chấm thấp hay cao một chiều.
- **Bài học:** điểm AI đáng tin khi có điều kiện xong rõ. Chấm chỉ từ tiêu đề dễ sai ±1 bậc. Vì vậy mọi issue đều ghi điều kiện xong và spec tham chiếu.
- Tổng không đổi: 486 SWP / 972h.

## 2. Cách quy ra giờ

**Cách chọn:** quy ước đổi SWP ra giờ, áp cố định cho mọi task: **1 SWP = 2 giờ**. Cụ thể 1→2h, 2→4h, 3→6h, 5→10h, 8→16h.

**Vì sao không ước giờ trực tiếp từng issue:**
- 180 task lá mà mỗi task ước giờ riêng thì không nhất quán giữa các role.
- Khi review chỉ cần sửa Scope/Complexity, giờ tự đi theo. Tránh tình trạng sửa point mà quên sửa giờ.

**Vì sao chọn 2h:**
- Task nhỏ nhất (SWP 1) là Route Handler mỏng hoặc filter thêm vào API, dùng lại `api-route-helpers.ts` của prototype LAB-2. Khoảng 2h tính cả test.
- Task lớn nhất cho phép (SWP 8) bằng 16h, tức 2 ngày công. Đây là trần độ hạt ở `task-breakdown.md` §1.
- Một ngày công tính 6h làm việc hiệu quả. Đây cũng là thông số của bộ xếp sprint.

**Áp dụng nhất quán:**
- Giờ của Story và Epic là **tổng** giờ các task con. Field Estimated time trên Project ghi đúng số đó.
- Investigation cũng đi qua ma trận, không có ngoại lệ.
- Investigation tính giờ **làm việc** (đọc spec, soạn câu hỏi, cập nhật issue), không tính thời gian chờ khách trả lời.
- **Hiệu chỉnh sau Sprint 1:**
  - 18 task đã đóng ước 88h, thực tế 96h, vượt 9% (+8h).
  - Riêng task backfill [#10](https://github.com/tinhtt-0743/sakura-market-lab5/issues/10) đã +6h (16h → 22h, bị chặn chờ khách). Bỏ task này ra thì chỉ còn khoảng +3% (72h → 74h).
  - Không kết luận theo role: mỗi role chỉ có 2–6 task đóng, chênh vài giờ đã ra ±20–30%.
  - Chưa đổi hệ số. Nếu Sprint 2 (29 task) vẫn vượt trên 10% thì xem lại hệ số, ghi ở `progress-report.md` R-5.

**Năng lực so với tải (giờ, theo `sprint-plan.json` sau khi xếp lại 11/12).** Năng lực: BE/FE/QA 60h/người/sprint, INF và BrSE 30h (A-4), nhân theo số ngày làm việc. Team làm theo lịch Việt Nam: S3 nghỉ 1/1, Tết 2027 (mùng 1 = 06/02, giả định nghỉ 04–10/02) làm S5 còn 8 ngày, S6 còn 7 ngày.

| Người | S1 | S2* | S3 | S4 | S5 | S6 | S7 |
|---|---|---|---|---|---|---|---|
| Năng lực/người (BE/FE/QA) | 60 | 60 | 54 | 60 | 48 | 42 | 60 |
| BE1 | 28 | 56 | **54** | 36 | 44 | 26 | 0 |
| BE2 | 28 | 48 | 38 | 42 | 36 | 24 | 0 |
| FE1 | 6 | 10 | 12 | 40 | 28 | 10 | 16 |
| FE2 | 8 | 14 | 6 | 40 | 12 | 14 | 18 |
| QA1 | 14 | 32 | 16 | **58** | 42 | 16 | 28 |
| INF1 | 14 | 0 | 0 | 0 | 16 | 0 | 0 |
| BrSE1 | 28 | 25 | 0 | 0 | 0 | 0 | 4 |
| **Tổng / năng lực team** | 126/360 (35%) | 185/360 (51%) | 126/324 (39%) | 216/360 (60%) | 178/288 (62%) | 90/252 (36%) | 66/360 (18%) |

\* S2 gồm 15h việc dở dang của Sprint 1 (xếp đầu sprint).

Cách đọc của PL:
- **BE là đường găng**: BE1 đầy ở S2–S3 vì chuỗi migration DB phải làm nối tiếp. Muốn rút lịch thì phải gỡ BE, không phải thêm FE.
- **QA 1 người là nút thắt thứ hai**: lần xếp đầu, QA1 ở S6 cần 52h trong khi chỉ còn 42h. Sau khi xếp lại, 7 task Test Design ở các sprint QA1 đã kín (R1 1, R2 2, R3 3, R4 1) giao cho FE, QA1 review (A-7).
- **FE dư nhiều**, vì màn hình dùng lại prototype LAB-2. Phần dư dùng cho: hỗ trợ BE ở Route Handler và test RLS (R-2), Test Design (A-7), E2E, sửa bug.
- **Khoảng 50% năng lực S1–S6 (~1020h/1944h; quy theo 8h/MD như LAB-1 là ~128 MD, theo ngày 6h hiệu quả là ~170 ngày người) chưa giao task.** Đây là chỗ cho test execution, sửa bug và review. Backlog chưa có các việc này (`task-breakdown.md` §1). LAB-1 ước phần tương đương (IT/ST, NFR test, hỗ trợ UAT) là 121 MD, nên phần dư này **vừa đủ, không phải thừa người**.
- Lịch nghỉ và việc dở dang làm các mốc lùi: R1 14/01 → 19/01, R2 22/01 → 27/01, **R3 15/02 → 26/02**, R4 23/02 → 02/03 (`progress-report.md` §5).

## 3. Tổng theo epic

| Epic | Số issue | Tổng SWP | Tổng giờ | Ghi chú |
|---|---|---|---|---|
| [#1](https://github.com/tinhtt-0743/sakura-market-lab5/issues/1) 基盤（DB 移行・共通ヘルパ・RLS・共通 UI） | 37 | 86 | 172 | |
| [#38](https://github.com/tinhtt-0743/sakura-market-lab5/issues/38) 認証・アカウント・アクセス制御 | 17 | 27 | 54 | |
| [#55](https://github.com/tinhtt-0743/sakura-market-lab5/issues/55) 業務日運用（ホーム・業務日の開始） | 5 | 6 | 12 | |
| [#60](https://github.com/tinhtt-0743/sakura-market-lab5/issues/60) 参加者・参加資格（許可／承認） | 14 | 23 | 46 | |
| [#74](https://github.com/tinhtt-0743/sakura-market-lab5/issues/74) ロット受付・目利き・公開 | 17 | 21 | 42 | |
| [#91](https://github.com/tinhtt-0743/sakura-market-lab5/issues/91) 相対取引・せり結果 | 30 | 56 | 112 | |
| [#121](https://github.com/tinhtt-0743/sakura-market-lab5/issues/121) 引渡し | 10 | 13 | 26 | |
| [#131](https://github.com/tinhtt-0743/sakura-market-lab5/issues/131) 訂正（追記型・一段承認） | 19 | 36 | 72 | |
| [#150](https://github.com/tinhtt-0743/sakura-market-lab5/issues/150) 日次照合・業務日ロック・ロック解除 | 14 | 26 | 52 | |
| [#164](https://github.com/tinhtt-0743/sakura-market-lab5/issues/164) 支払実績・精算明細 | 10 | 16 | 32 | |
| [#174](https://github.com/tinhtt-0743/sakura-market-lab5/issues/174) 完納奨励金 | 57 | 138 | 276 | |
| [#231](https://github.com/tinhtt-0743/sakura-market-lab5/issues/231) 監査ログ | 7 | 9 | 18 | |
| [#238](https://github.com/tinhtt-0743/sakura-market-lab5/issues/238) 本番環境・データ移行・リリース準備 | 11 | 29 | 58 | |
| **Tổng** | **248** | **486** | **972** | |

Ghi chú các epic đáng chú ý:
- [#174](https://github.com/tinhtt-0743/sakura-market-lab5/issues/174) 完納奨励金 chiếm **28% SWP** dù chỉ có 3 màn hình. Logic nhiều biến nằm ở RPC và test design: 11 task Test Design, 4 Investigation.
- [#1](https://github.com/tinhtt-0743/sakura-market-lab5/issues/1) 基盤 là đường găng vì chuỗi migration phải chạy tuần tự. Vì vậy Sprint 1 chỉ xếp được 63 SWP.
- [#91](https://github.com/tinhtt-0743/sakura-market-lab5/issues/91) 相対取引 nặng hơn せり vì quy tắc 与信 và tư cách mua nằm ở 相対.

## 4. So với estimate LAB-1

LAB-1 (bản 23/11/2026) ước **theo MD, kiểu truyền thống, tổng 1032 MD** (kịch bản AIDD là 780 MD), cho toàn bộ 54 story. LAB-5 chỉ ước phần đã có detail design ở LAB-4. Đơn vị là giờ dev + test design; quy ra MD theo 8h/MD để so.

| Phần (chức năng/epic) | LAB-1 (MD, FE+BE+QA+Design) | LAB-5 (giờ → MD) | Chênh | Vì sao |
|---|---|---|---|---|
| Xác thực, tài khoản: E-01 → [#38](https://github.com/tinhtt-0743/sakura-market-lab5/issues/38) | 28 | 54h → 6.8 | −76% | LAB-1 gồm SCR-002/003/046 (MFA, mật khẩu, PIN), ngoài phạm vi LAB-4. Form login dùng lại prototype |
| Người tham gia: E-02 → [#60](https://github.com/tinhtt-0743/sakura-market-lab5/issues/60) | 38 | 46h → 5.8 | −85% | LAB-1 gồm đăng ký/thẩm tra (FT-005/006), để phase sau ở LAB-4 |
| Lô hàng: E-03 → [#74](https://github.com/tinhtt-0743/sakura-market-lab5/issues/74) | 50 | 42h → 5.3 | −89% | Xử lý lô ế (FT-053) và chỉnh thuộc tính lô (FT-014) ngoài phạm vi. Màn hình prototype đã có |
| Giao dịch: E-04 → [#91](https://github.com/tinhtt-0743/sakura-market-lab5/issues/91) | 51 | 112h → 14.0 | −73% | Hai bản ước cùng phạm vi, phần chênh là cách tính: LAB-1 tính cả Test Execution, Design và buffer 20%. LAB-5 chỉ có dev + test design |
| Đính chính: E-05 → [#131](https://github.com/tinhtt-0743/sakura-market-lab5/issues/131) | 28 | 72h → 9.0 | −68% | Như trên. Task duyệt đính chính được tách sau review SWP (estimate §1), tổng SWP không đổi đáng kể |
| Giao hàng: E-06 → [#121](https://github.com/tinhtt-0743/sakura-market-lab5/issues/121) | 40 | 26h → 3.3 | −92% | SCR-027 (ngoại lệ) ngoài phạm vi. Phiếu giao hàng PDF ngoài phạm vi |
| Đối soát, khóa ngày: E-07 → [#55](https://github.com/tinhtt-0743/sakura-market-lab5/issues/55)+[#150](https://github.com/tinhtt-0743/sakura-market-lab5/issues/150) | 61 | 64h → 8.0 | −87% | Báo cáo ngày RPT (FT-038) nằm ở E-07 của LAB-1, LAB-4 chưa thiết kế |
| **完納奨励金 + thanh toán**: E-08 → [#164](https://github.com/tinhtt-0743/sakura-market-lab5/issues/164)+[#174](https://github.com/tinhtt-0743/sakura-market-lab5/issues/174) | 50 | 308h → **38.5** | −23% | **Gần LAB-1 nhất.** LAB-1 ước 1 cục. LAB-5 tách 45 task và phát hiện thêm dòng chênh lệch, nguyên nhân `trade` (P-7), 2 bộ kỳ vọng C-01 |
| Audit: E-11 → [#231](https://github.com/tinhtt-0743/sakura-market-lab5/issues/231) | 23 | 18h → 2.3 | −90% | Trigger audit đã nằm trong [#1](https://github.com/tinhtt-0743/sakura-market-lab5/issues/1). LAB-5 chỉ còn 2 màn |
| Kỹ thuật xuyên suốt (P-02 thiết kế cơ bản, WI-01 migration, WI-02 cutover, WI-05 DR, WI-06 NFR test, WI-07 môi trường, WI-09 tài liệu): → [#1](https://github.com/tinhtt-0743/sakura-market-lab5/issues/1)+[#238](https://github.com/tinhtt-0743/sakura-market-lab5/issues/238) | 196 | 230h → 28.8 | −85% | LAB-5 chỉ tính task cụ thể có trong §6 migration. Thiết kế cơ bản đã làm ở LAB-4. Cutover, DR, NFR test chưa có trong backlog |
| E-09 thông báo, E-10 báo cáo, E-12 vận hành, E-13 master | 128 | 0 | −100% | Ngoài phạm vi LAB-4 (FT-031/032/037/038/039/041/050/051) |
| Yêu cầu, kiểm thử, UAT, vận hành đầu, quản lý (P-01, P-03 IT/ST, WI-03 UAT, WI-04 đào tạo, WI-08 hypercare, WI-10 PM & BrSE) | 339 | 0 (giờ BrSE chỉ tính Investigation) | — | Backlog chỉ chứa việc build. Test execution/UAT đi vào năng lực còn trống (§2), PM/BrSE đi theo overhead hợp đồng |
| **Tổng** | **1032** | **972h → 121.5** | | Khớp tổng 1032 MD của LAB-1 (497 MD theo epic + 535 MD xuyên suốt) |

**Đánh giá.** So trên cùng phạm vi chức năng, LAB-5 thấp hơn LAB-1 khoảng 3–4 lần. Một phần là đúng, vì LAB-5 bỏ Test Execution, Design, buffer, và dùng lại prototype. Phần còn lại là **tín hiệu 2h/SWP có thể lạc quan**: Sprint 1 đã vượt 9%.

Riêng 完納奨励金 thì LAB-5 sát LAB-1 (−23%). Lý do là break chi tiết làm lộ thêm việc, đúng với cảnh báo "business logic nhiều biến" của đề.

Hành động:
- Theo dõi tỷ lệ thực tế/ước lượng qua Sprint 2.
- Không dùng tổng 972h để báo giá cho khách khi chưa cộng phần QA execution, UAT và quản lý.
