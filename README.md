# uti-ops

Operações de UTI: pipeline de dados do plantão (extração, validação, evolução e ficha-cola).

**Estado:** fundação. Ainda não há funcionalidade; só a estrutura do projeto, o teste de fumaça e a conferência
automática a cada envio.

## Estrutura

| Caminho | O que é |
|---|---|
| `src/uti_ops/` | O código do projeto (pacote Python instalável) |
| `tests/` | Testes automáticos |
| `pyproject.toml` | Ficha do projeto: nome, versão, dependências e regras de estilo |
| `uv.lock` | Versões exatas de cada dependência (igual em todo computador) |
| `.python-version` | Versão do Python do projeto (3.12) |
| `.github/workflows/ci.yml` | Conferência automática no GitHub (estilo, formatação e testes) |

## Como conferir

Precisa do [uv](https://docs.astral.sh/uv/) instalado.

```bash
uv sync                    # instala o projeto e as ferramentas
uv run ruff check .        # estilo
uv run ruff format --check .   # formatação
uv run pytest              # testes
```

## Onde ficam os dados

Fora daqui. O repositório tem só o código. O material do plantão fica na pasta do plantão (OneDrive): o trabalho lê
de lá e devolve para lá.
