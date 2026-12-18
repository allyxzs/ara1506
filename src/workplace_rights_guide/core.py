
"""ARA 1506 Workplace Rights Guide — labor-rights explainer with a payslip
checker. Local, deterministic, zero dependencies.
Educational planning tool: not legal advice, does not replace a lawyer."""

def _r2(v):
    return round(float(v) + 1e-9, 2)

def analyze(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    salary = float(data.get("monthlySalary", 0))
    weekly = float(data.get("weeklyHours", 44))
    ot_hours = float(data.get("overtimeHoursMonth", 0))
    ot_paid = float(data.get("overtimePaid", 0))
    deductions = float(data.get("deductionsTotal", 0))
    months = float(data.get("monthsWorked", 0))
    vacation_taken = float(data.get("vacationDaysTaken", 0))
    contract = bool(data.get("hasWrittenContract", False))
    payslip = bool(data.get("payslipReceived", False))
    if salary <= 0:
        raise ValueError("monthlySalary must be > 0")
    if weekly <= 0 or weekly > 80:
        raise ValueError("weeklyHours must be between 1 and 80")
    if min(ot_hours, ot_paid, deductions, months, vacation_taken) < 0:
        raise ValueError("hours, amounts and months must be >= 0")
    monthly_hours = weekly * 52 / 12
    hourly = salary / monthly_hours
    expected_ot = hourly * 1.5 * ot_hours
    shortfall = max(0.0, expected_ot - ot_paid)
    deduction_rate = deductions / salary * 100
    entitlement = min(30.0, months * 2.5)
    vacation_remaining = max(0.0, entitlement - vacation_taken)
    score = 100
    if not contract: score -= 25
    if not payslip: score -= 15
    if shortfall > 0.01: score -= 20
    if deduction_rate > 50: score -= 25
    elif deduction_rate > 30: score -= 15
    if weekly > 44: score -= 15
    score = max(0, score)
    flags = []
    if not contract: flags.append("no_written_contract")
    if not payslip: flags.append("no_payslip")
    if shortfall > 0.01: flags.append("overtime_underpaid")
    if deduction_rate > 30: flags.append("deductions_high")
    if weekly > 44: flags.append("weekly_hours_over")
    if not flags: flags.append("looks_in_order")
    def st(ok): return "ok" if ok else "attention"
    rows = [
        {"topic": "written_contract", "status": st(contract), "detail": "contract_note"},
        {"topic": "payslip", "status": st(payslip), "detail": "payslip_note"},
        {"topic": "overtime_premium", "status": st(shortfall <= 0.01), "detail": "overtime_note"},
        {"topic": "weekly_limit", "status": st(weekly <= 44), "detail": "weekly_note"},
        {"topic": "vacation", "status": st(vacation_remaining <= 30), "detail": "vacation_note"},
        {"topic": "deductions", "status": st(deduction_rate <= 30), "detail": "deductions_note"},
    ]
    return {
        "score": score, "hourlyRate": _r2(hourly),
        "expectedOvertime": _r2(expected_ot), "overtimeShortfall": _r2(shortfall),
        "deductionRate": _r2(deduction_rate),
        "vacationEntitlement": _r2(entitlement),
        "vacationRemaining": _r2(vacation_remaining),
        "flags": flags, "rows": rows,
    }

DEMO_INPUT = {
    "monthlySalary": 3200, "weeklyHours": 44, "overtimeHoursMonth": 12,
    "overtimePaid": 180, "deductionsTotal": 640, "monthsWorked": 14,
    "vacationDaysTaken": 0, "hasWrittenContract": True, "payslipReceived": True,
    "referenceDate": "2026-12-18",
}

def demo():
    return analyze(DEMO_INPUT)

def grafico_series():
    d = demo()
    return [
        {"label": "Score", "value": d["score"]},
        {"label": "Expected OT", "value": d["expectedOvertime"]},
        {"label": "Shortfall", "value": d["overtimeShortfall"]},
        {"label": "Deduction %", "value": d["deductionRate"]},
    ]
