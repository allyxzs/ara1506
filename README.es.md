# ARA 1506 · Workplace Rights Guide

**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

![ARA 1506 Workplace Rights Guide demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1506 logo" width="96" align="left">

**Un muro de tarjetas de fichaje con derechos laborales básicos y un verificador de recibos que hace las cuentas.**

ARA 1506 explica derechos laborales centrales y revisa tus números: contrato escrito, recibo detallado, recargo por horas extra (+50%), límite de jornada semanal, acumulación de vacaciones y peso de los descuentos — devolviendo una puntuación de derechos de 0–100, las horas extra esperadas, la diferencia y una lista tema por tema. Todo se ejecuta en tu máquina: sin cuenta, sin telemetría, sin red externa, cero dependencias (solo biblioteca estándar de Python).

<br clear="left">

![ARA 1506 interface](assets/print.png)

## Qué hace

- **Puntuación de derechos (0–100)** — penalizaciones transparentes por falta de contrato/recibo, horas extra mal pagadas, descuentos pesados y jornadas demasiado largas.
- **Cuenta de horas extra** — valor de la hora desde el salario y la jornada semanal, horas extra esperadas al +50% y la diferencia exacta.
- **Acumulación de vacaciones** — unos 2,5 días por mes trabajado, tope de 30, menos los días ya tomados.
- **Muro trilingüe** — interfaz completa en inglés (predeterminado), portugués y español, con selector EN/PT/ES visible y preferencia guardada en `localStorage`.

![Gráfico generado por el propio agente desde la demo](assets/grafico.svg)

## Ejemplo real (demo determinista)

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

## Cómo ejecutar

```console
./bin/ara1506 demo                     # demo offline determinista (datos ficticios)
./bin/ara1506 check exemplo/payslip.json       # analiza tu propio archivo JSON
./bin/ara1506 grafico assets/grafico.svg
./bin/ara1506 serve                    # http://127.0.0.1:15060
make check                           # pruebas + diff del gráfico + demo + ejemplo
```
Requiere Python 3.10+. Cero dependencias — solo biblioteca estándar.

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1506","porta":15060}`
- `GET /api/demo` → el resultado de la demo determinista en JSON
- `POST /api/check` → envía el mismo formato JSON de `exemplo/payslip.json` y recibe el análisis

## Pruebas

`make check` ejecuta la suite completa en una copia limpia: cálculos del
núcleo, validación, demo determinista, diff byte a byte del gráfico, el
archivo de ejemplo y las comprobaciones trilingües (mismo conjunto de claves
i18n en EN/PT/ES, selector visible, preferencia guardada, tres README enlazados).

## Privacidad

Todo se ejecuta en tu máquina. El servidor escucha solo en
`127.0.0.1:15060`; no hay cuenta, telemetría, CDN ni llamadas de red externa.
Tus números nunca salen de la computadora.

## Límites honestos

**Aviso honesto: esta es una herramienta educativa de planificación, no es asesoramiento legal y no sustituye a un abogado, contador u organismo oficial.** Usa reglas de referencia simplificadas (jornada de 44h, horas extra al +50%, 2,5 días de vacaciones/mes); los convenios colectivos y tu contrato pueden definir términos distintos. Confirma tu caso con un sindicato, inspección laboral o profesional cualificado.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Ver [LICENSE](LICENSE).
