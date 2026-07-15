"""
The Deflection Dividend — a transparent economic model of AI customer-service
automation for Korean small and medium businesses (SMBs).

This is a MODEL, not a measurement. Every input is a published 2026 benchmark,
listed with its source below. The output is "what the arithmetic says an SMB
saves", not an observed customer outcome. Run it, change the assumptions, and
the numbers move — that is the point.

Reproduce:  python model.py   ->  results/summary.json  (+ printed table)
"""
import json
from pathlib import Path

OUT = Path(__file__).parent / "results"
OUT.mkdir(exist_ok=True)

# ─────────────────────────────────────────────────────────────────────────────
# INPUTS (all public 2026 benchmarks; sources in README / paper)
# ─────────────────────────────────────────────────────────────────────────────

# [1] Korean customer-service agent gross annual salary (KRW).
#     고용노동부 임금통계 · 경향신문(2026): 월 200만원대 초반, 금융권 인바운드 <3천만,
#     고용노동부 적정임금 추산 4,199만원.
SALARY = {
    "part_time":  2400_0000,   # 파트/알바 상담 (월 200만원대)
    "regular":    3000_0000,   # 정규 상담원 (대표값)
    "moel_fair":  4199_0000,   # 고용노동부 적정임금 추산
}

# [2] Fully-loaded multiplier over gross salary.
#     사업주 4대보험 9~11% + 퇴직금 ~8.3~10% + 복리후생 2~5%  ->  1.20~1.25x
MULT = {"conservative": 1.20, "base": 1.25}

# [3] Deflection rate = share of inquiries fully resolved by AI with no human.
#     엔터프라이즈 중앙값 41.2% / 상위25% 58.7% / 구조화 의도(예약·주문·인증) 65~80%.
#     경고: "45% deflection may equal only 14% true resolution" -> we discount hard.
DEFLECT = {"conservative": 0.40, "base": 0.55, "optimistic": 0.70}

# Representative unit cost = regular agent, base multiplier.
AGENT_COST = SALARY["regular"] * MULT["base"]   # 37,500,000 / FTE·yr

# SMB owner self-service case
OWNER_HOURS_PER_DAY = 2.0     # 사장이 문의 응대에 쓰는 시간 (보수적 가정)
WORK_DAYS_PER_MONTH = 26
MIN_WAGE_HOURLY = 10320       # 2026 최저시급 가정 (확인 필요)

# Reference subscription prices to test break-even (assumption, not confirmed).
SUB_PRICES_MONTHLY = [10_0000, 20_0000, 30_0000]

# Customer profiles: number of agents currently fielding all inquiries.
PROFILES = {
    "owner_1":  1,   # 소상공인, 사장 1인 겸업
    "team_3":   3,
    "team_5":   5,
    "team_10": 10,
}


def loaded_cost_table():
    rows = {}
    for k, s in SALARY.items():
        rows[k] = {
            "gross": s,
            "loaded_low":  round(s * MULT["conservative"]),
            "loaded_high": round(s * MULT["base"]),
        }
    return rows


def savings_by_profile():
    rows = {}
    for name, n in PROFILES.items():
        fte = {band: round(n * d, 2) for band, d in DEFLECT.items()}
        rows[name] = {
            "agents": n,
            "fte_reduced": fte,
            "annual_saving": {band: round(n * d * AGENT_COST) for band, d in DEFLECT.items()},
        }
    return rows


def owner_case():
    saved_h_month = OWNER_HOURS_PER_DAY * WORK_DAYS_PER_MONTH * DEFLECT["base"]
    val_month = saved_h_month * MIN_WAGE_HOURLY
    return {
        "hours_recovered_month": round(saved_h_month, 1),
        "value_month": round(val_month),
        "value_year": round(val_month * 12),
    }


def breakeven():
    save_team3 = 3 * DEFLECT["base"] * AGENT_COST   # base-case anchor
    rows = []
    for p in SUB_PRICES_MONTHLY:
        yr = p * 12
        rows.append({
            "price_month": p,
            "price_year": yr,
            "net_saving": round(save_team3 - yr),
            "roi_multiple": round(save_team3 / yr, 1),
        })
    return {"anchor_saving_team3": round(save_team3), "rows": rows}


def sensitivity_grid():
    """Annual saving (KRW) over deflection x team-size — for the heatmap."""
    deflections = [round(x / 100, 2) for x in range(30, 76, 5)]  # 0.30..0.75
    teams = [1, 2, 3, 5, 7, 10]
    grid = []
    for d in deflections:
        grid.append([round(n * d * AGENT_COST) for n in teams])
    return {"deflections": deflections, "teams": teams, "grid": grid,
            "agent_cost": round(AGENT_COST)}


def main():
    result = {
        "meta": {
            "title": "The Deflection Dividend",
            "note": "Model, not measurement. Inputs are public 2026 benchmarks.",
            "agent_unit_cost": round(AGENT_COST),
            "inputs": {"SALARY": SALARY, "MULT": MULT, "DEFLECT": DEFLECT,
                       "owner_hours_day": OWNER_HOURS_PER_DAY,
                       "min_wage_hourly": MIN_WAGE_HOURLY},
        },
        "loaded_cost": loaded_cost_table(),
        "savings_by_profile": savings_by_profile(),
        "owner_case": owner_case(),
        "breakeven": breakeven(),
        "sensitivity": sensitivity_grid(),
    }
    (OUT / "summary.json").write_text(json.dumps(result, ensure_ascii=False, indent=2))

    # printed summary
    man = lambda n: f"{n/1e4:,.0f}만원"
    print("=== Fully-loaded agent cost / FTE·yr ===")
    for k, v in result["loaded_cost"].items():
        print(f"  {k:12} gross {man(v['gross'])}  loaded {man(v['loaded_low'])}~{man(v['loaded_high'])}")
    print(f"\n  Representative unit cost = {man(AGENT_COST)} / FTE·yr\n")
    print("=== Annual saving by profile (base 55%) ===")
    for name, r in result["savings_by_profile"].items():
        print(f"  {name:9} agents {r['agents']:2}  FTE- {r['fte_reduced']['base']:>4}  "
              f"save {man(r['annual_saving']['base'])}")
    b = result["breakeven"]
    print(f"\n=== Break-even (team_3 anchor {man(b['anchor_saving_team3'])}) ===")
    for r in b["rows"]:
        print(f"  sub {man(r['price_month'])}/mo  net {man(r['net_saving'])}  ROI {r['roi_multiple']}x")
    o = result["owner_case"]
    print(f"\n=== Owner case === {o['hours_recovered_month']}h/mo recovered, "
          f"{man(o['value_year'])}/yr")
    print("\nwrote results/summary.json")


if __name__ == "__main__":
    main()
