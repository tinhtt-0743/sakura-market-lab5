# 進捗報告書 — 運営支援システム開発 Sprint 1

| 項目 | 内容 |
|---|---|
| 対象 Iteration（GitHub Project「Target Version」） | **Sprint 1** |
| 期間（模擬） | **2026-11-30（月）〜 2026-12-11（金）**（10 営業日） |
| 報告日 | 2026-12-11 |
| GitHub Project | https://github.com/users/tinhtt-0743/projects/1 |
| 計画全体 | 7 Sprint（〜2027-03-05）、4 マイルストーン（社内目標日、12-11 再計画後）：R1 取引コア 2027-01-19 / R2 締め・訂正・監査 01-27 / R3 精算・完納奨励金 02-26 / R4 本番移行 03-02 |

> 本報告は演習用の模擬スプリントです。数値は `backlog/sprint1-simulation.yaml` の模擬実績から集計しています。

## 1. サマリー

- Sprint 1 の計画 **24 タスク・63 SWP** のうち **18 タスク・44 SWP（70%）が完了**しました。
- 遅れの主因は DB 移行のバックフィル [#10](https://github.com/tinhtt-0743/sakura-market-lab5/issues/10) です。荷主の暫定登録ルールが不明確で 1.5 日停止し、見積 16h に対して実績 22h でした。後続の制約付与 [#11](https://github.com/tinhtt-0743/sakura-market-lab5/issues/11) と共通ヘルパ [#14](https://github.com/tinhtt-0743/sakura-market-lab5/issues/14)・[#15](https://github.com/tinhtt-0743/sakura-market-lab5/issues/15) が Sprint 2 に持ち越しです。
- 顧客確認 6 件（C-01・C-03・C-04・C-05・C-07・C-17）のうち 4 件が回答済みです。**C-01（完納判定の税込／税抜）は未回答**で、R3 のクリティカルパス上にあります。
- Sprint 2 以降を**再計画**しました（§5）。持ち越し（残作業 15h）を Sprint 2 初日に優先着手とし、開発チームの休日（1/1、旧正月）を稼働から差し引きました。
- その結果、マイルストーンは **R1 01-14 → 01-19（3 営業日後ろ倒し）**、R2 01-22 → 01-27、**R3 02-15 → 02-26（旧正月の影響）**、R4 02-23 → 03-02 となります。12-21 の定例でご説明し、お約束日をご相談します（§4 R-8）。

## 2. ステータス別（Sprint 1 のタスク）

| ステータス | 件数 | SWP 合計 | 見積時間 | 実績時間 | 備考 |
|---|---|---|---|---|---|
| Closed | 18 | 44 | 88h | 96h | 実績が見積を 9%（+8h）超過。主因はバックフィル 1 件（+6h、顧客確認待ち）。[#29](https://github.com/tinhtt-0743/sakura-market-lab5/issues/29) は Technical Review Failed を 1 回経て完了 |
| In Review | 1 | 5 | 10h | 9h | [#11](https://github.com/tinhtt-0743/sakura-market-lab5/issues/11) 制約付与・索引。PR レビュー中で 12-14 マージ予定 |
| In Progress | 5 | 14 | 28h | 14h | BE 2 件（[#14](https://github.com/tinhtt-0743/sakura-market-lab5/issues/14)・[#15](https://github.com/tinhtt-0743/sakura-market-lab5/issues/15)）、FE 1 件（[#65](https://github.com/tinhtt-0743/sakura-market-lab5/issues/65)）、顧客回答待ち 2 件（[#202](https://github.com/tinhtt-0743/sakura-market-lab5/issues/202) C-01、[#48](https://github.com/tinhtt-0743/sakura-market-lab5/issues/48) C-17） |
| Investigated & Estimated / New | 0 | 0 | — | — | Sprint 1 の未着手はなし |
| **合計** | **24** | **63** | **126h** | **119h** | |

ストーリー単位では、開発基盤 [#2](https://github.com/tinhtt-0743/sakura-market-lab5/issues/2) の全タスクが完了しました（QA Testing Passed）。着手済みで In Progress のストーリーは 12 件です。エピックは [#1](https://github.com/tinhtt-0743/sakura-market-lab5/issues/1)、[#38](https://github.com/tinhtt-0743/sakura-market-lab5/issues/38)、[#60](https://github.com/tinhtt-0743/sakura-market-lab5/issues/60)、[#91](https://github.com/tinhtt-0743/sakura-market-lab5/issues/91)、[#174](https://github.com/tinhtt-0743/sakura-market-lab5/issues/174)、[#238](https://github.com/tinhtt-0743/sakura-market-lab5/issues/238) が In Progress、残り 7 件は New です。

## 3. バーンダウン

![Sprint 1 burndown](reports/sprint1-burndown.svg)

| 日付 | 理想 | 計画（期日ベース） | 実績 |
|---|---|---|---|
| 開始 | 63 | 63 | 63 |
| 11/30 | 56.7 | 57 | 62 |
| 12/01 | 50.4 | 44 | 54 |
| 12/02 | 44.1 | 34 | 49 |
| 12/03 | 37.8 | 26 | 39 |
| 12/04 | 31.5 | 21 | 30 |
| 12/07 | 25.2 | 21 | 27 |
| 12/08 | 18.9 | 13 | 27 |
| 12/09 | 12.6 | 13 | 27 |
| 12/10 | 6.3 | 8 | 19 |
| 12/11 | 0.0 | 0 | **19** |

**計画との乖離**
- **前半（11/30〜12/04）**: 1〜2 日遅れで計画線を追っていました。インフラ・FE 共通部品・テスト設計・顧客確認は概ね予定どおりです。
- **12/07〜12/09 は横ばい**: バックフィル（8 SWP）が荷主ルールの確認待ちで停止しました。DB 移行は直列のため後続が着手できず、他メンバーに振れる作業もありませんでした。
- **12/10**: バックフィルが完了し 8 SWP が減少しました。後続 3 件は着手しましたが、期内に完了できませんでした。
- **残 19 SWP** の内訳は次のとおりです。
  - BE の持ち越し 11 SWP（移行の制約付与 5 SWP ＋ 共通ヘルパ 6 SWP）
  - 顧客回答待ち 6 SWP
  - FE 2 SWP

  つまり残りの多くは「直列依存」と「顧客回答」です。作業量の見積誤りは +9% にとどまっています。

## 4. 遅延リスク

評価：発生可能性・影響とも 高／中／低。「トリガー」は対応を発動する条件です。

| # | リスク | 関連 Issue | 影響する MS | 可能性・影響 | トリガー | 対応 | 担当・期限 |
|---|---|---|---|---|---|---|---|
| R-1 | **C-01 完納判定（税込／税抜）が未回答**。回答次第で完納判定とテスト期待値（TC-INC 全件）が変わる | [#202](https://github.com/tinhtt-0743/sakura-market-lab5/issues/202) → [#201](https://github.com/tinhtt-0743/sakura-market-lab5/issues/201), [#229](https://github.com/tinhtt-0743/sakura-market-lab5/issues/229) | **R3**（02-26） | 高・高 | 12-18 までに回答なし → 12-21 の定例で判断 | 判定基準を 1 か所で切り替える実装とし、テスト設計は両方の期待値を準備します。12-18 を回答期限として再依頼します。期限を過ぎた場合は税込を暫定採用し、変更時は Change Request（影響：約 2 日） | BrSE1・12-18 |
| R-2 | BE の持ち越しで Sprint 2 の BE が高負荷（BE1 は持ち越し込みで 56h／60h、Sprint 3 は 54h／54h） | [#11](https://github.com/tinhtt-0743/sakura-market-lab5/issues/11), [#14](https://github.com/tinhtt-0743/sakura-market-lab5/issues/14), [#15](https://github.com/tinhtt-0743/sakura-market-lab5/issues/15) | **R1**（01-19） | 高・中 | Sprint 2 の 5 日目時点で BE の残が計画線より 8h 以上多い | FE2 を RLS テスト・Route Handler の補助に回します（Sprint 2 の FE 負荷は 24h／120h）。Low 優先の BE タスクを Sprint 3 へ移します。BE1 は余裕がなく、Sprint 1 並みの超過（+9%）が続くと R1 社内目標日は守れません。その場合の余裕はお約束日（01-26）までの 1 週のみです | PL・12-14 Sprint 2 計画時 |
| R-3 | C-17 外部アカウントの二段階認証が未決（顧客はメール、当社案は TOTP）。登録画面 SCR-002 は未設計 | [#48](https://github.com/tinhtt-0743/sakura-market-lab5/issues/48), [#46](https://github.com/tinhtt-0743/sakura-market-lab5/issues/46) | **R1** | 中・中 | 12-16 定例で決まらない | 決定までは aal2 判定を先行実装します。メール方式の場合は Change Request を起票します | BrSE1・12-16 |
| R-4 | 日次帳票 FT-038（must）が詳細設計の範囲外で、バックログに未登録 | — | **R1/R2 受入** | 高・中 | — （既に顕在化） | Sprint 2 で設計スパイクを行い、Story を起票して再見積します。R2 に入らない場合は顧客と受入範囲を調整します | BrSE1・PL・12-25 |
| R-5 | 見積に対して実績がやや多い（Sprint 1 で +9%。母数 18 件、外れ値 1 件） | 全体 | **R3・R4** | 中・中 | Sprint 2 も +10% を超える | Sprint 2 の実績で見積を見直し、マイルストーンへの影響があれば 12-25 にご報告します | PL・12-25 |
| R-6 | 顧客側の年末年始休み（12/29〜1/3）で回答・確認が止まる | [#203](https://github.com/tinhtt-0743/sakura-market-lab5/issues/203)（C-02）, [#216](https://github.com/tinhtt-0743/sakura-market-lab5/issues/216)（C-18） | **R3** | 高・中 | 12-25 時点で未回答の質問が残る | 年内に回答が必要な質問を 12-18 までに前倒しで送付します | BrSE1・12-18 |
| R-7 | 開発チームの旧正月休み（02-04〜02-10 を想定、5 営業日）。再計画に織り込み済みで、R3 は 02-26 に移動。休暇が想定より長い場合はさらに遅れる。FE が担当するテスト設計 7 件（うち R3 は 3 件）の品質 | [#173](https://github.com/tinhtt-0743/sakura-market-lab5/issues/173), [#228](https://github.com/tinhtt-0743/sakura-market-lab5/issues/228), [#229](https://github.com/tinhtt-0743/sakura-market-lab5/issues/229) | **R3**（02-26） | 中・高 | 社内の休暇日程の確定（12 月末） | 休暇確定後に再計画を更新します。FE 担当分のテスト設計は QA1 がレビューします | PL・12-28 |
| R-8 | 社内目標日にバッファがない（各 MS の最終タスク期日 ＝ MS 日付） | — | **R1〜R4** | 中・高 | どのタスクでも 1 日遅延 | お約束日は社内目標日 ＋1 週（R1 01-26 / R2 02-03 / R3 03-05 / R4 03-09）とすることを 12-21 の定例でご相談します | PL・12-21 |

## 5. 再計画（2026-12-11）

| | 当初計画 | 再計画 | 理由 |
|---|---|---|---|
| Sprint 1 | 63 SWP | 63 SWP（変更なし） | 実施済み |
| Sprint 2 | 94 SWP | 85 SWP ＋ 持ち越し 15h | 持ち越しを初日に優先 |
| Sprint 3（9 営業日） | 96 SWP | 63 SWP | 1/1 休日。BE の直列依存 |
| Sprint 4 | 102 SWP | 108 SWP | |
| Sprint 5（8 営業日） | 95 SWP | 89 SWP | 旧正月（02-04・05） |
| Sprint 6（7 営業日） | 31 SWP | 45 SWP | 旧正月（02-08〜10） |
| Sprint 7 | 5 SWP | 33 SWP | R3・R4 の残作業 |
| 合計 | 486 SWP | 486 SWP | 範囲・見積は変更なし |

- 担当の変更：QA1 の空きがない Sprint のテスト設計 7 件（R1 1 件・R2 2 件・R3 3 件・R4 1 件）を FE1・FE2 が担当します。QA1 がレビューします。
- Sprint 1 の未完了 6 件は Target Version を Sprint 1 のまま（本報告と一致させるため）とし、期日は Sprint 2 初日（12-14）に設定しています。
- 計画の算出：`scripts/plan-sprints.py`（休日・持ち越しを反映）、結果は `backlog/sprint-plan.json`、GitHub Project の Target Version・Start/Due Date・想定担当に反映済みです。
