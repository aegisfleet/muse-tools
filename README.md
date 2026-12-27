# muse-tools

Muse（MetaのパーソナルAIエージェント）が使える道具を管理・保守するリポジトリです。カスタムコネクタとカスタムスキルを、認証情報や個人の運用事情を含まない形で公開しています。

## 道具一覧

一覧と各道具の状態（用途・認証要否・出典・最終確認日・テスト方法）は [catalog.yaml](catalog.yaml) が正本です。

| 道具 | 種別 | 概要 |
|---|---|---|
| [custom.x_thread](connectors/custom.x_thread/README.md) | コネクタ | Xの投稿・スレッド・返信・引用・長文・記事を、ブラウザもログインもAPIキーもなしに読む |
| [x_post_fetch](skills/x_post_fetch/SKILL.md) | スキル | Xリンクを渡されたときに、ブラウザより先にx_threadを使うための手順 |
| [podcast_quality_gate](skills/podcast_quality_gate/SKILL.md) | スキル | ポッドキャスト納品前の生音声・文字起こし・ミックス仕様チェック |
| [rendered_media_quality_gate](skills/rendered_media_quality_gate/SKILL.md) | スキル | レンダリング済み動画・画像を公開前に実物で検査する |
| [verify_rendered_site](skills/verify_rendered_site/SKILL.md) | スキル | 変更を読者が見る全ての面で実地確認してから完了と言う |
| [verify_connector_steps_live](skills/verify_connector_steps_live/SKILL.md) | スキル | 接続手順を実画面で確認してから公開する |
| [scheduled_job_duty_audit](skills/scheduled_job_duty_audit/SKILL.md) | スキル | 定期ジョブの義務が実行可能か点検する |
| [name_lead_after_audit](skills/name_lead_after_audit/SKILL.md) | スキル | 候補全体と入力の鮮度を監査してから本命を名指しする |

## コネクタ・レシピ

カスタムコネクタのクライアント本体はMeta公式テンプレートを使うため、ここには再掲しない。代わりに、サービス固有の実測知識（認証パラメータ、テンプレートからの差分、allowlist、癖、既知の問題）だけをレシピとして置く。

| レシピ | 内容 |
|---|---|
| [custom.25ch_muse](recipes/custom.25ch_muse/README.md) | 2.5ちゃんねるRemote MCP。403回避の設定と検索の癖 |
| [custom.amazon-hikaku](recipes/custom.amazon-hikaku/README.md) | amazon-hikaku公開MCP。認証なし、価格・販売元の読み方 |

## 使い方（Muse）

このリポジトリをcloneし、同期スクリプトで実働側へ配置します。

```text
python3 scripts/sync.py            # リポジトリ → ~/workspace/custom-connectors, custom-skills
python3 scripts/sync.py --check    # 差分があるかだけ確認（書き込まない）
python3 scripts/sync.py --import   # 実働側で直した内容をリポジトリへ取り込む
```

編集はこのリポジトリ側で行い、`sync.py` で反映するのが原則です。実働側で直接直した場合は `--import` で取り込んでからコミットしてください。

Museなしでも、コネクタ配下のスクリプトは単体のコマンドラインツールとして使えます（Python標準ライブラリのみ）。

## 保守の方針

- 認証情報はリポジトリに入れません。必要な道具はSecure Vault等の外部保管を前提とし、手順だけを文書化します。
- 壊れやすい外部仕様への依存は、オフラインで固定できる部分をテストに固定し、実地確認はGitHub Actionsの定期スモークテストで検知します。失敗したらIssueが立ちます。
- 他人の道具を取り込むときは、出典とライセンスを明記し、必要な部分だけを取り込みます。
- 個人の運用事情・実行時の入出力ファイルは入れません。

## ライセンス

MIT。ただし取り込んだ道具は原典のライセンスと出典表記に従います（各道具のREADME参照）。
