# custom.amazon-hikaku レシピ

[amazon-hikaku.com](https://www.amazon-hikaku.com/)（Amazon商品の調査レポートサイト）の公開MCPサーバーへ、Museのカスタムコネクタとして接続するための実測レシピ。クライアント本体はMeta公式テンプレート（`custom_connector_setup` スキルの `templates/mcp_client.py`）を基にし、ここにあるのはテンプレートからの差分と運用知識だけ。

最終確認: 2026-12-27

## 接続パラメータ

- エンドポイント: `https://mcp.amazon-hikaku.com/mcp`（Streamable HTTP、読み取り専用）
- 認証: **不要**。公開サーバーなので資格情報を持たず、`credentials.request_api_access` の登録もしない（あの経路はAPIキー／OAuth前提）
- プロトコルは `2025-11-25` まで交渉できる

## テンプレートからの差分

1. 資格情報の付加を外す（`dynamic_credentials` のimportと `add_surrogate_to_request` 呼び出し、`DynamicCredentialError` の捕捉を削除）
2. `User-Agent: Muse/1.0 (MCP client)` を送る
3. allowlistに読み取りツール11件を設定する

```python
PROVIDER = "custom.amazon-hikaku"
ENDPOINT = "https://mcp.amazon-hikaku.com/mcp"
ALLOWED_TOOLS = {
    "search_products", "get_product", "get_price", "compare_products",
    "find_similar_products", "list_categories", "list_brands",
    "list_spec_keys", "get_deals", "get_bargain", "get_recommendations",
}
```

## 結果の読み方

- 出典は各商品の `citation`（レポートページへのMarkdownリンク）をそのまま使う。AmazonのURLは返らない
- 価格は2種類ある。`price` は最新価格で `price_as_of` がその時点、`investigated_price` は調査時点の価格で `investigated_price_as_of` が調査日。現在価格として提示するのは `price` の方で、調査時価格は乖離が大きいときの補足に留める
- 販売元は `seller_name` / `is_amazon_direct` / `seller_as_of` で返る。不明は `seller_unknown`、出品自体が無い場合は `seller_no_listing` と区別される。「Amazon直販」と「メーカー公式ストア」は別物なので混ぜない
- 調査済み商品と未調査商品（`uninvestigated_results`）は混ぜて提示しない。未調査にはスコアが無く、参考価格には時点が付く
- ブランドの和英表記ゆれ（ソニー↔Sony等）と同義語（ノイキャン、モババ等）はサーバー側で解決される

## 既知の問題

- コールドスタート（scale-to-zero）では初回呼び出しに数秒かかる。遅い初回応答は失敗ではないので、ループで再試行しない。`https://mcp.amazon-hikaku.com/health` で稼働状態を確認できる
- 2026-12-27実測: Muse VMからPython urllibで呼ぶと、initialize応答（約13KB）が途中で切れて `http.client.IncompleteRead` になることが頻発した（6回中5回）。curlとrequests（urllib3）では毎回完全に応答が返り、サーバー側の `/health` も正常だったため、経路側の切り捨てと見られる。対策は、クライアントの転送にrequestsを優先し、urllibへ落ちた場合だけ `IncompleteRead` を捕捉して再試行すること（読み取り専用サーバーなので再送は安全）。再試行だけでは成功率が低く不十分だった
