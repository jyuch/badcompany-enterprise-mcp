Badcompany Enterprise MCP
===

生成AIに購買業務を行わせる際のダミーAPIを提供するMCPサーバ

## 動かし方

```sh
# MCP Inspector
uv run mcp dev main.py
```

```sh
# サブプロセスとして実行
uv run --directory /path/to/badcompany-enterprise-mcp --with mcp mcp run main.py
```

```jsonc
// Cline
{
  "mcpServers": {
    "Badcompany Enterprise MCP": {
      "disabled": false,
      "timeout": 60,
      "type": "stdio",
      "command": "uv",
      "args": [
        "--directory",
        "C:\\Path\\to\\badcompany-enterprise-mcp",
        "run",
        "--with",
        "mcp",
        "mcp",
        "run",
        "main.py"
      ],
      "env": {},
      "autoApprove": [
        "query_stock",
        "query_item_required",
        "order_item",
        "query_pending_orders",
        "query_item_info"
      ]
    }
  }
}
```

## プロンプト例

> rules.mdを読んで以下の指示に従いなさい。
> PRODUCT-Aが10個必要です。
> 足りない分を製造するためのアイテムを発注しなさい。

## 提供されている MCP ツール

このサーバーは、`@mcp.tool` デコレータで定義された以下のツールを提供します。各ツールは AI エージェントが呼び出せるように自動的に公開されます。

| ツール名 | 説明 | 引数 |
|----------|------|------|
| `query_stock` | 指定したアイテムの在庫数を取得します。 | `item_name: str` |
| `query_item_required` | 製造対象アイテムに必要な部品とその数量を取得します。 | `item_name: str`, `qty: int` |
| `order_item` | 指定したアイテムを発注（予約）します。 | `item_name: str`, `qty: int` |
| `query_pending_orders` | 現在保留中の発注リストを取得します。 | なし |
| `query_item_info` | アイテムの基本情報（名前・種別）を取得します。 | `item_name: str` |
