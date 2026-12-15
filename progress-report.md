# 進捗報告書 — 運営支援システム開発 Sprint 1

| 項目 | 内容 |
|---|---|
| 対象 Iteration（GitHub Project「Target Version」） | **Sprint 1** |
| 期間（模擬） | **2026-11-30（月）〜 2026-12-11（金）**（10 営業日） |
| 報告日 | 2026-12-11 |
| GitHub Project | https://github.com/users/tinhtt-0743/projects/1 |
| 計画全体 | 7 Sprint（〜2027-03-05）、4 マイルストーン：R1 取引コア 2027-01-14 / R2 締め・訂正・監査 01-22 / R3 精算・完納奨励金 02-15 / R4 本番移行 02-23 |

> 本報告は演習用の模擬スプリントです。数値は `backlog/sprint1-simulation.yaml` の模擬実績から集計しています。

## 1. サマリー

- Sprint 1 の計画 **24 タスク・63 SWP** のうち **18 タスク・44 SWP（70%）が完了**しました。
- 遅れの主因は DB 移行のバックフィル [#10](https://github.com/tinhtt-0743/sakura-market-lab5/issues/10) です。荷主の暫定登録ルールが不明確で 1.5 日停止し、見積 16h に対して実績 22h でした。後続の制約付与 [#11](https://github.com/tinhtt-0743/sakura-market-lab5/issues/11) と共通ヘルパ [#14](https://github.com/tinhtt-0743/sakura-market-lab5/issues/14)・[#15](https://github.com/tinhtt-0743/sakura-market-lab5/issues/15) が Sprint 2 に持ち越しです。
- 顧客確認 6 件（C-01・C-03・C-04・C-05・C-07・C-17）のうち 4 件が回答済みです。**C-01（完納判定の税込／税抜）は未回答**で、R3 のクリティカルパス上にあります。
- マイルストーン R1（2027-01-14）は現時点で **達成見込み**です。持ち越し 19 SWP は Sprint 2 の計画 94 SWP に追加しますが、BE の負荷調整が必要です（§4 R-2）。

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
| R-1 | **C-01 完納判定（税込／税抜）が未回答**。回答次第で完納判定とテスト期待値（TC-INC 全件）が変わる | [#202](https://github.com/tinhtt-0743/sakura-market-lab5/issues/202) → [#201](https://github.com/tinhtt-0743/sakura-market-lab5/issues/201), [#229](https://github.com/tinhtt-0743/sakura-market-lab5/issues/229) | **R3**（02-15） | 高・高 | 12-18 までに回答なし → 12-21 の定例で判断 | 判定基準を 1 か所で切り替える実装とし、テスト設計は両方の期待値を準備します。12-18 を回答期限として再依頼します。期限を過ぎた場合は税込を暫定採用し、変更時は Change Request（影響：約 2 日） | BrSE1・12-18 |
| R-2 | BE の持ち越し 11 SWP で Sprint 2 の BE が過負荷（BE1 は計画だけで 60h／60h） | [#11](https://github.com/tinhtt-0743/sakura-market-lab5/issues/11), [#14](https://github.com/tinhtt-0743/sakura-market-lab5/issues/14), [#15](https://github.com/tinhtt-0743/sakura-market-lab5/issues/15) | **R1**（01-14） | 高・中 | Sprint 2 の 5 日目時点で BE の残が計画線より 8h 以上多い | FE2 を RLS テスト・Route Handler の補助に回します（Sprint 2 の FE 負荷は 26h／120h）。Low 優先の BE タスクを Sprint 3 へ移します | PL・12-14 Sprint 2 計画時 |
| R-3 | C-17 外部アカウントの二段階認証が未決（顧客はメール、当社案は TOTP）。登録画面 SCR-002 は未設計 | [#48](https://github.com/tinhtt-0743/sakura-market-lab5/issues/48), [#46](https://github.com/tinhtt-0743/sakura-market-lab5/issues/46) | **R1** | 中・中 | 12-16 定例で決まらない | 決定までは aal2 判定を先行実装します。メール方式の場合は Change Request を起票します | BrSE1・12-16 |
| R-4 | 日次帳票 FT-038（must）が詳細設計の範囲外で、バックログに未登録 | — | **R1/R2 受入** | 高・中 | — （既に顕在化） | Sprint 2 で設計スパイクを行い、Story を起票して再見積します。R2 に入らない場合は顧客と受入範囲を調整します | BrSE1・PL・12-25 |
| R-5 | 見積に対して実績がやや多い（Sprint 1 で +9%。母数 18 件、外れ値 1 件） | 全体 | **R3・R4** | 中・中 | Sprint 2 も +10% を超える | Sprint 2 の実績で見積を見直し、マイルストーンへの影響があれば 12-25 にご報告します | PL・12-25 |
| R-6 | 顧客側の年末年始休み（12/29〜1/3）で回答・確認が止まる | [#203](https://github.com/tinhtt-0743/sakura-market-lab5/issues/203)（C-02）, [#216](https://github.com/tinhtt-0743/sakura-market-lab5/issues/216)（C-18） | **R3** | 高・中 | 12-25 時点で未回答の質問が残る | 年内に回答が必要な質問を 12-18 までに前倒しで送付します | BrSE1・12-18 |
| R-7 | **開発チームの旧正月休み（2027-02-06 前後、約 5 営業日）**。Sprint 5・6 の稼働が減り、R3 直前の QA が詰まる（QA1 の Sprint 6 計画 52h に対し稼働は約 42h） | [#174](https://github.com/tinhtt-0743/sakura-market-lab5/issues/174) のテスト設計 | **R3**（02-15） | 高・高 | 社内の休暇日程確定時（12 月末） | R3 向けテスト設計の一部を Sprint 4・5 に前倒しし、FE 1 名が QA を補助します。それでも不足する場合は R3 を Sprint 6 末（02-19）とするようご相談します | PL・12-28 |
| R-8 | マイルストーン日付にバッファがない（各 MS の最終タスク期日 ＝ MS 日付） | — | **R1〜R4** | 中・高 | どのタスクでも 1 日遅延 | 社内目標日（現 MS 日付）と顧客へのお約束日を分け、お約束日は各 MS ＋1 週とすることを 12-21 の定例でご相談します | PL・12-21 |
