# Requisitos — uti-ops

Rascunho de 20/12/2026, à espera da revisão do Dr. Nícholas. Nada aqui foi inventado: cada item cita de onde veio
(decisão dele no `plantao-ao-vivo`, com a data, ou a auditoria do plantão de 19/12/2026 noturno).

## 1. O que é

Refazer o `plantao-ao-vivo` com estrutura de engenharia de dados (pedido dele, 20/12/2026). O que o sistema faz não
muda: recebe o material do plantão de UTI e devolve a ficha-cola, a evolução e a admissão, prontas para imprimir.
Muda como é construído.

- **Quem usa:** só ele, em plantão de UTI, de 4 a 12 leitos.
- **Quando:** ficha-cola no começo do plantão; evolução no fim; admissão quando chega paciente.
- **Onde roda:** no Tijolão (Linux Mint 22.3, 8 GB de memória). Ele não digita comando: o agente executa.

## 2. O que entra e o que sai

| Entra (pasta do plantão no OneDrive) | Sai (pasta `outputs` do plantão) |
|---|---|
| Evoluções anteriores (Word ou texto) | Ficha-cola em PDF, 1 folha paisagem por leito |
| Folhas de controle (PDF escaneado) | Evolução em Word, 6 seções por leito |
| Prescrições do dia (PDF escaneado) | Admissão em Word, A4 |
| Exames (planilha da internação ou Banco de Resultados) | Lista "Conferir", no chat: no máximo 5 itens por leito |
| Material de admissão (PDF), quando houver | Alertas de segurança, no chat, uma vez só |
| O que ele dita no chat (vale por cima de tudo) | |

O formato do texto clínico e dos documentos é o que já está aprovado em `plantao-ao-vivo/docs/BRIEFING.md` e
`docs/formato-entrega.md`, com as duas ordens de 19/12/2026 (RF6).

## 3. Requisitos funcionais

| # | Requisito | De onde veio |
|---|---|---|
| RF1 | Um comando por entrega (ficha, evolução, admissão). Nenhum script escrito na hora do plantão. | Auditoria 19/12: `montar.py` de 245 linhas feito e remendado durante o plantão |
| RF2 | Conta é do código, nunca do modelo de IA: balanço pela soma das células, dias de antibiótico e de UTI, doses por kg. | Decisões de 11/10, 19/10 e 01/11/2026 |
| RF3 | O modelo de IA trabalha só em dois passos, com saída em formato fixo: ler o material (extração) e rascunhar impressão e plano (análise). Saída fora do formato é recusada. | Decisão de 28/11/2026 (quem extrai não analisa) |
| RF4 | Zero invenção: ilegível vira `?`; campo sem fonte é omitido; cada valor extraído guarda de que arquivo e página saiu. | BRIEFING; auditoria 19/12: a extração não deixou registro |
| RF5 | Nenhum arquivo chega à pasta `outputs` sem passar pela validação e pela conferência. Não existe caminho por fora. | Auditoria 19/12: a evolução final saiu sem o conferidor |
| RF6 | Formato mora em código versionado e testado: evolução sem traço, sem quebra de página e sem recuo; ficha-cola sem exame físico. Cada regra do BRIEFING vira teste. | Evolução: ordem dele em 19/12/2026. Ficha: registro da sessão de 19/12 (confirmar). As duas mudanças hoje estão fora da versão principal |
| RF7 | O que passa de um plantão para o outro fica num banco: série de exames de 72 h, peso, exame físico, plano anterior, início de antibiótico. Nada de reler o Word de ontem. | Diagnóstico de 20/12: estado relido por texto a cada plantão |
| RF8 | Antes de extrair, usar o que já está pronto na pasta (planilha de exames já conferida). | Ordem dele em 19/12, no começo do plantão |
| RF9 | Uma versão de cada documento no OneDrive; as anteriores ficam só no Tijolão. | Ordem de 19/12/2026 (não encher o OneDrive). Conflita com o sufixo `-v2` de 21/11: confirmar qual vale |

## 4. Requisitos de qualidade

| # | Requisito | De onde veio |
|---|---|---|
| RQ1 | Mesmo ambiente no Tijolão e na conferência automática: Python 3.12, LibreOffice 24.2 e fontes fixas. | Diagnóstico de 20/12: onde a fonte é outra, testes da ficha falham (causa provável) |
| RQ2 | Dado real de plantão fica fora do repositório. Nos testes, só exemplo fictício. | Regra do `plantao-ao-vivo` |
| RQ3 | Nada decide pela data do arquivo ou pelo relógio do computador. | Auditoria 19/12: o relógio do Tijolão estava mais de 3 dias atrasado |
| RQ4 | Mudança de código entra por ramo separado, com pedido de revisão e conferência automática. Nada de editar código no meio do plantão. | Decisão de 19/10/2026; auditoria 19/12 |
| RQ5 | Tempo do envio do material até a ficha-cola pronta: meta a definir por ele. | Em 19/12 a ficha precisou de 3 rodadas |

## 5. Fora do escopo

Já decidido por ele no `plantao-ao-vivo`:

- Processamento rodando no GitHub e a esteira do Airtable (desativada em 27/11/2026).
- Supabase (fora do fluxo padrão).

## 6. Pronto quando

1. Com o material de um plantão já feito, o `uti-ops` gera ficha-cola e evolução com um comando cada.
2. Os dois documentos passam em todas as travas, sem nenhum passo manual.
3. As regras cobertas pelos 390 testes do `plantao-ao-vivo` estão cobertas aqui.
4. Ele usa o `uti-ops` num plantão real e o `plantao-ao-vivo` pode ser aposentado.

## 7. Perguntas em aberto (só ele responde)

1. **Plano:** o modelo pode propor conduta nova dentro do bloco, ou no bloco entra só o que ele ditou e o plano
   anterior dele, com as propostas do modelo fora, no chat?
2. **Primeira versão:** a leitura de exames no site, a página de extração no navegador e as calculadoras
   (hemodinâmica, eco) ficam para depois?
3. **Tempo (RQ5):** quantos minutos são aceitáveis do envio do material até a ficha-cola pronta?
