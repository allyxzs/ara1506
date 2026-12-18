# ARA 1506 · Workplace Rights Guide

**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

![ARA 1506 Workplace Rights Guide demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1506 logo" width="96" align="left">

**Um mural de cartões de ponto com direitos trabalhistas básicos e um conferente de holerite que faz as contas.**

O ARA 1506 explica direitos trabalhistas centrais e confere seus números: contrato escrito, holerite detalhado, adicional de hora extra (+50%), limite de jornada semanal, acúmulo de férias e peso dos descontos — devolvendo uma pontuação de direitos de 0–100, a hora extra esperada, a diferença e um checklist tema a tema. Tudo roda na sua máquina: sem conta, sem telemetria, sem rede externa, zero dependências (só biblioteca padrão do Python).

<br clear="left">

![ARA 1506 interface](assets/print.png)

## O que faz

- **Pontuação de direitos (0–100)** — penalidades transparentes por falta de contrato/holerite, hora extra subpaga, descontos pesados e jornada longa demais.
- **Conta da hora extra** — valor da hora a partir do salário e da jornada semanal, hora extra esperada a +50% e a diferença exata.
- **Acúmulo de férias** — cerca de 2,5 dias por mês trabalhado, teto de 30, menos os dias já tirados.
- **Mural trilíngue** — interface completa em inglês (padrão), português e espanhol, com seletor EN/PT/ES visível e preferência salva em `localStorage`.

![Gráfico gerado pelo próprio agent a partir da demo](assets/grafico.svg)

## Exemplo real (demo determinística)

```console
$ ./bin/ara1506 demo
{
  "score": 80,
  "hourlyRate": 16.78,
  "expectedOvertime": 302.1,
  "overtimeShortfall": 122.1,
  "deductionRate": 20.0,
  "vacationEntitlement": 30.0,
  "vacationRemaining": 30.0,
  "flags": [
    "overtime_underpaid"
  ],
  "rows": [
    {
      "topic": "written_contract",
      "status": "ok",
      "detail": "contract_note"
    },
    {
      "topic": "payslip",
      "status": "ok",
      "detail": "payslip_note"
    },
    {
      "topic": "overtime_premium",
      "status": "attention",
      "detail": "overtime_note"
    },
    {
      "topic": "weekly_limit",
      "status": "ok",
      "detail": "weekly_note"
    },
    {
      "topic": "vacation",
      "status": "ok",
      "detail": "vacation_note"
    },
    {
      "topic": "deductions",
      "status": "ok",
      "detail": "deductions_note"
    }
  ]
}
```

## Como rodar

```console
./bin/ara1506 demo                     # demo offline determinística (dados fictícios)
./bin/ara1506 check exemplo/payslip.json       # analisa seu próprio arquivo JSON
./bin/ara1506 grafico assets/grafico.svg
./bin/ara1506 serve                    # http://127.0.0.1:15060
make check                           # testes + diff do gráfico + demo + exemplo
```
Requer Python 3.10+. Zero dependências — só biblioteca padrão.

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1506","porta":15060}`
- `GET /api/demo` → o resultado da demo determinística em JSON
- `POST /api/check` → envie o mesmo formato JSON de `exemplo/payslip.json` e receba a análise

## Testes

`make check` roda a suíte completa numa cópia limpa: cálculos do núcleo,
validação, demo determinística, diff byte a byte do gráfico, o arquivo de
exemplo e as checagens trilíngues (mesmo conjunto de chaves i18n em EN/PT/ES,
seletor visível, preferência salva, três READMEs linkados).

## Privacidade

Tudo roda na sua máquina. O servidor escuta só em
`127.0.0.1:15060`; não há conta, telemetria, CDN nem chamada de rede externa.
Seus números nunca saem do computador.

## Limites honestos

**Ressalva honesta: esta é uma ferramenta educacional de planejamento, não é aconselhamento jurídico e não substitui advogado, contador ou órgão oficial.** Usa regras de referência simplificadas (jornada de 44h, hora extra a +50%, 2,5 dias de férias/mês); convenções coletivas e seu contrato podem definir termos diferentes. Confirme seu caso com sindicato, fiscalização do trabalho ou profissional qualificado.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
