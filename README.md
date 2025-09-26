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
