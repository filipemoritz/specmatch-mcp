# SpecMatch Public MCP Server & OpenAPI Documentation

Documentação oficial do servidor **MCP (Model Context Protocol)** público e da especificação **OpenAPI 3.1** do **SpecMatch Brasil** ([specmatch.com.br](https://www.specmatch.com.br)) — plataforma independente de benchmarks de hardware (PassMark, 3DMark, Cinebench), comparação de especificações técnicas e monitoramento de preços verificados no Brasil.

---

## Endpoints Públicos (Sem Autenticação)

| Recurso | URL | Formato |
| :--- | :--- | :--- |
| **MCP Server (JSON-RPC 2.0)** | `https://www.specmatch.com.br/api/mcp.json` | JSON / MCP |
| **OpenAPI 3.1 Spec** | `https://www.specmatch.com.br/openapi.json` | OpenAPI JSON |
| **Agent Instructions (`llms.txt`)** | `https://www.specmatch.com.br/llms.txt` | Text / Markdown |
| **Markdown Negotiation** | Qualquer rota com `Accept: text/markdown` | Markdown |

---

## Ferramentas Web Gratuitas no Brasil

- **Comparador de Placas de Vídeo (GPU):** https://www.specmatch.com.br/gpu
- **Comparador de Processadores (CPU):** https://www.specmatch.com.br/cpu
- **Comparador de Notebooks:** https://www.specmatch.com.br/notebook
- **Calculadora de Gargalo CPU + GPU:** https://www.specmatch.com.br/setup
- **Ranking de GPUs:** https://www.specmatch.com.br/rankings/gpu
- **Ranking de CPUs:** https://www.specmatch.com.br/rankings/cpu
- **Melhores Placas de Vídeo Custo-Benefício (2026):** https://www.specmatch.com.br/melhores/placas-de-video-custo-beneficio
- **Melhores Notebooks até R$ 3.500:** https://www.specmatch.com.br/melhores/notebooks-ate-3500
- **Metodologia de Benchmarks e Dados:** https://www.specmatch.com.br/metodologia

---

## Como Conectar no Claude Desktop, Cursor ou Antigravity

Adicione a configuração abaixo ao arquivo de servidores MCP do seu cliente:

```json
{
  "mcpServers": {
    "specmatch": {
      "url": "https://www.specmatch.com.br/api/mcp.json"
    }
  }
}
```

---

## Exemplo com `curl`

Listar ferramentas disponíveis (`tools/list`):

```bash
curl -s -X POST https://www.specmatch.com.br/api/mcp.json \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'
```

Comparar duas placas de vídeo (`compare_products`):

```bash
curl -s -X POST https://www.specmatch.com.br/api/mcp.json \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/call",
    "params": {
      "name": "compare_products",
      "arguments": {
        "category": "gpu",
        "item1": "amd-radeon-rx-7600",
        "item2": "nvidia-geforce-rtx-5060"
      }
    }
  }'
```

---

## Exemplo em Python (sem dependências externas)

Execute o script pronto em [`examples/query_mcp.py`](examples/query_mcp.py):

```bash
python examples/query_mcp.py
```

---

## Sobre o SpecMatch

- **Site oficial:** https://www.specmatch.com.br
- **Contato:** contato@specmatch.com.br
- **Escopo:** Comparativos objetivos de GPUs, CPUs, notebooks, smartphones, Smart TVs e consoles no Brasil, além de requisitos de jogos e softwares profissionais.

*English summary:* **SpecMatch** ([specmatch.com.br](https://www.specmatch.com.br)) provides a free, unauthenticated public **Model Context Protocol (MCP)** endpoint and **OpenAPI 3.1** specification for Brazilian hardware and consumer electronics benchmarks (GPUs, CPUs, laptops, smartphones, Smart TVs, and consoles), including real PassMark/3DMark data and verified local store pricing.
