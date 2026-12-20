# Requisitos — uti-ops

Versão de 20/12/2026 (segunda). Cada item tem uma de três origens, e só estas:

- **Palavra dele:** o que o Dr. Nícholas disse, com a data.
- **Medido:** o que foi verificado no código, nos testes ou na auditoria do plantão de 19/12/2026 noturno.
- **Proposta:** sugestão de engenharia, ainda sem aprovação dele.

Os documentos antigos do `plantao-ao-vivo` (`CLAUDE.md`, `BRIEFING.md`, `DECISOES.md`) não são fonte (palavra dele,
20/12/2026). O que valia deles está no código e nos testes, e é por aí que entra.

## 1. O que é

Refazer o `plantao-ao-vivo` com estrutura de engenharia de dados (palavra dele, 20/12/2026). O que o sistema faz não
muda: recebe o material do plantão de UTI e devolve a ficha-cola, a evolução e a admissão, prontas para imprimir.
Muda como é construído.

- **Quem usa:** só ele, em plantão de UTI, de 4 a 12 leitos.
- **Quando:** ficha-cola no começo do plantão; evolução no fim; admissão quando chega paciente.
- **Primeira versão:** tudo o que o `plantao-ao-vivo` faz hoje (palavra dele, 20/12/2026).
- **Onde roda:** em aberto (seção 5).

## 2. O que entra e o que sai

| Entra (pasta do plantão no OneDrive) | Sai (pasta `outputs` do plantão) |
|---|---|
| Evoluções anteriores (Word ou texto) | Ficha-cola só em PDF, 1 folha paisagem por leito |
| Folhas de controle (PDF escaneado) | Evolução em Word |
| Prescrições do dia (PDF escaneado) | Admissão em Word |
| Exames (planilha da internação ou Banco de Resultados) | Lista "Conferir", no chat |
| Material de admissão (PDF), quando houver | Alertas de segurança, no chat |
| O que ele dita no chat (vale por cima de tudo) | |

O formato dos documentos é o que o código atual gera e os 390 testes cobrem (medido), com as mudanças de RF6.

## 3. Requisitos funcionais

| # | Requisito | Origem |
|---|---|---|
| RF1 | Um comando por entrega e uma rodada só. Nenhum script escrito na hora do plantão. | Medido em 19/12: script de 245 linhas feito durante o plantão; a ficha precisou de 3 rodadas. Palavra dele, 19/12 ("por que segunda rodada?") |
| RF2 | Conta é do código: balanço pela soma das células, dias de antibiótico e de UTI, doses por kg. | Medido: o código atual já calcula assim e os testes cobrem |
| RF3 | O modelo de IA trabalha só em dois passos, com saída em formato fixo: ler o material e rascunhar impressão e plano. Saída fora do formato é recusada. No plano, o modelo deve propor conduta dentro do bloco. | Proposta (os dois passos). Palavra dele, 20/12 (conduta no bloco) |
| RF4 | Zero invenção: ilegível vira `?`; campo sem fonte é omitido. Cada valor extraído guarda de que arquivo e página saiu. | Regra permanente dele (zero alucinação). Medido em 19/12: a extração não deixou registro. Proposta (guardar arquivo e página) |
| RF5 | Nenhum arquivo chega à pasta `outputs` sem passar pela validação e pela conferência. Não existe caminho por fora. | Medido em 19/12: a evolução final saiu sem o conferidor |
| RF6 | Formato mora em código versionado e testado. Evolução: sem traço, sem quebra de página, sem recuo, com os exames do dia e o exame físico. Ficha-cola: sem exame físico, entregue só em PDF. | Palavra dele, 19/12 (evolução; ficha só em PDF) e 20/12 (ficha sem exame físico) |
| RF7 | O que passa de um plantão para o outro fica num banco: série de exames de 72 h, peso, exame físico, plano anterior, início de antibiótico. | Proposta. Medido em 20/12: hoje esse estado é relido do Word de ontem |
| RF8 | Antes de extrair, usar o que já está pronto na pasta (planilha de exames já conferida). | Palavra dele, 19/12 |
| RF9 | Uma versão só de cada documento no OneDrive, salva por cima; as anteriores ficam fora do OneDrive. | Palavra dele, 19/12 e 20/12 |

## 4. Requisitos de qualidade

| # | Requisito | Origem |
|---|---|---|
| RQ1 | O trabalho roda sempre no mesmo ambiente dos testes: Python 3.12, LibreOffice 24.2 e fontes fixas. | Medido em 20/12: onde a fonte é outra, testes da ficha falham (causa provável) |
| RQ2 | O material do plantão não mora na pasta do projeto: o trabalho lê da pasta do plantão e devolve para ela. O repositório tem só código e exemplos fictícios de teste. | Palavra dele, 20/12 (é como normalmente funciona). Medido: no `plantao-ao-vivo` as pastas de entrada e saída ficavam dentro do projeto (549 MB) |
| RQ3 | Nada decide pela data do arquivo ou pelo relógio do computador. | Medido em 19/12: o relógio do Tijolão estava mais de 3 dias atrasado |
| RQ4 | Mudança de código entra por ramo separado, com pedido de revisão e conferência automática. Nada de editar código no meio do plantão. | Medido em 19/12: código editado às 22:30, durante o plantão. Proposta |
| RQ5 | Sem meta de tempo por enquanto. Cada rodada registra quanto demorou, para ele decidir a meta com número. | Palavra dele, 20/12 (nunca tinha pensado nisso). Proposta (registrar o tempo) |

## 5. Em aberto

- **Onde o trabalho roda.** Ideia dele em 20/12: o Tijolão como âncora (dá a ordem e guarda as chaves) e o trabalho
  na nuvem. Falta escolher a nuvem.

## 6. Pronto quando

1. Com o material de um plantão já feito, o `uti-ops` gera ficha-cola e evolução com um comando cada.
2. Os dois documentos passam em todas as travas, sem nenhum passo manual.
3. O que os 390 testes do `plantao-ao-vivo` cobrem está coberto aqui.
4. Ele usa o `uti-ops` num plantão real e o `plantao-ao-vivo` pode ser aposentado.

## 7. Decisões dele em 20/12/2026

| Pergunta | Resposta |
|---|---|
| O modelo pode escrever conduta nova dentro do bloco do plano? | Deve (RF3) |
| O que entra na primeira versão? | Tudo o que o `plantao-ao-vivo` tem hoje (seção 1) |
| Quantos minutos do material até a ficha pronta? | Nunca pensou nisso: sem meta por enquanto (RQ5) |
| Ficha-cola sem o exame físico embaixo? | Sim (RF6) |
| Arquivo refeito no OneDrive? | Uma versão só (RF9) |
| Os documentos antigos valem como regra? | Não |
