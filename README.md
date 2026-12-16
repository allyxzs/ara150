# ARA 150 — Corpo em Movimento

![Demonstração do ARA 150](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="Logo: figura se alongando dentro de um círculo laranja">

**Postura, mobilidade e exercícios para iniciantes — 12 minutos por dia, sem sair do lugar e sem sair da sua máquina.**

> ⚠️ **Pare se doer.** Este é um conteúdo **educacional** para iniciantes e
> não substitui orientação de profissional de saúde ou educação física. Se
> você tem dor, lesão ou alguma condição clínica, procure um profissional
> antes de começar.

O ARA 150 monta rotinas leves a partir de um catálogo de 18 exercícios
(mobilidade, alongamento, força leve, respiração e energia), ajusta os
tempos ao seu nível e à semana do plano, e guia você passo a passo com um
temporizador na tela. Tudo local e privado, em Python só com biblioteca
padrão: nenhuma conta, nenhuma nuvem, nenhuma telemetria.

## O que ele faz

- **Montador de rotina** — objetivo (mobilidade, postura, alongamento ou
  energia), minutos (3–60), nível e semana do plano; alterna regiões do
  corpo, conta 10s de transição entre exercícios e repete em voltas quando
  o tempo pede.
- **Progressão suave** — +5% de tempo por semana, com teto de +40%, e escala
  por nível (iniciante 0,8×, intermediário 1×, avançado 1,25×).
- **Rotina guiada** — temporizador grande, anel de progresso, instrução e
  cuidado de cada exercício, botões de anterior/próximo.
- **Checklist de postura** — 6 itens do posto de trabalho (pés, joelhos,
  lombar, tela, cotovelos, pausas) pontuados de 0 a 100 com dicas práticas.
- **Demo determinística** offline, com data de referência fixa.

## Demonstração (valores conferidos)

```console
$ ./bin/ara150 demo
```

Resultado: rotina de **mobilidade para iniciante, 12,3 min, 18 exercícios**
(9 movimentos em 2 voltas, transição de 10s) — pernas 180s, quadril 160s,
coluna 130s, ombros 50s e braços 50s. O checklist de postura do exemplo
marca **40/100** ("vale ajustar já"), com dicas para lombar, altura da tela
e pausas.

![Interface: dashboard escuro laranja queimado com figura se alongando e temporizador](assets/print.png)

![Gráfico da demo: segundos por região do corpo](assets/grafico.svg)

## Como rodar

Requer Python 3.10+ (só biblioteca padrão).

```console
./bin/ara150 demo                          # rotina demo
./bin/ara150 rotina exemplo/perfil.json    # rotina a partir de um perfil JSON
./bin/ara150 grafico assets/grafico.svg    # regenera o gráfico (determinístico)
./bin/ara150 serve                         # http://127.0.0.1:1500
make check                                 # testes + gráfico byte a byte + demo + exemplo
```

O perfil é um JSON simples: `{"objetivo": "postura", "minutos": 10,
"nivel": "iniciante", "semana": 2}`.

## API local (127.0.0.1:1500)

| Rota | O que devolve |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara150", "porta": 1500}` |
| `GET /api/demo` | rotina demo + postura + progressão |
| `POST /api/rotina` | `{objetivo, minutos, nivel, semana}` → rotina montada |
| `POST /api/postura` | `{respostas: {item: true/false}}` → pontos, faixa e dicas |

## Testes

```console
python3 -m unittest discover -s tests -v
```

11 testes cobrindo montador (tempo, determinismo, progressão com teto,
validação), checklist de postura, demo/gráfico determinísticos e o servidor
(health, página, demo e POSTs).

## Privacidade

Servidor só em `127.0.0.1:1500`, zero dependências, zero rede externa. Suas
respostas do checklist não saem do seu navegador/máquina.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
