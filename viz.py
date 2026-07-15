"""Static figures for The Deflection Dividend -> paper/figs/*.png. Reads results/summary.json."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch

plt.rcParams["font.family"] = "AppleGothic"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.dpi"] = 140

ROOT = Path(__file__).parent
FIGS = ROOT / "paper" / "figs"
FIGS.mkdir(parents=True, exist_ok=True)
R = json.loads((ROOT / "results" / "summary.json").read_text())

BRAND, BASE, CONS, OPT = "#0E8A6B", "#12a37f", "#9aa8b8", "#38BDF8"
INK, GREY, AMBER, RED = "#222831", "#8a8f98", "#c9962a", "#c0392b"
man = lambda n: n / 1e4  # to 만원


# ── fig1: money shot — annual saving by team size (base, with cons/opt band) ──
def fig1_money():
    prof = R["savings_by_profile"]
    order = ["owner_1", "team_3", "team_5", "team_10"]
    labels = ["소상공인\n(1인 겸업)", "소형 CS\n3인팀", "중소 CS\n5인팀", "CS\n10인팀"]
    base = [man(prof[k]["annual_saving"]["base"]) for k in order]
    cons = [man(prof[k]["annual_saving"]["conservative"]) for k in order]
    opt = [man(prof[k]["annual_saving"]["optimistic"]) for k in order]
    x = np.arange(len(order))
    fig, ax = plt.subplots(figsize=(8.6, 5.2))
    ax.bar(x, base, color=BRAND, width=0.56, zorder=3, label="기본 (자동응답 55%)")
    ax.errorbar(x, base, yerr=[np.array(base) - np.array(cons), np.array(opt) - np.array(base)],
                fmt="none", ecolor=INK, elinewidth=1.4, capsize=6, zorder=4)
    for xi, b in zip(x, base):
        ax.text(xi, b + 400, f"{b:,.0f}만원", ha="center", fontsize=11, weight="bold", color=INK)
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=10.5)
    ax.set_ylabel("연간 인건비 절감 (만원)")
    ax.set_title("AI 상담 자동화의 연간 절감 — 고객 규모별\n오차막대 = 보수(40%)~낙관(70%) 자동응답률 구간",
                 fontsize=13, weight="bold")
    ax.set_ylim(0, max(opt) * 1.15)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.grid(axis="y", alpha=0.25); ax.legend(frameon=False, fontsize=9.5, loc="upper left")
    ax.text(0.99, -0.14, "단가 = 정규 상담원 완전부담 3,750만원/인·년 · 모델(실측 아님)",
            transform=ax.transAxes, ha="right", fontsize=8, color=GREY)
    fig.tight_layout(); fig.savefig(FIGS / "fig1_money.png", bbox_inches="tight"); plt.close(fig)
    print("fig1_money.png")


# ── fig2: deflection sensitivity — savings vs deflection rate, per team ──
def fig2_deflection():
    ac = R["meta"]["agent_unit_cost"]
    d = np.linspace(0.30, 0.75, 100)
    fig, ax = plt.subplots(figsize=(8.2, 5.2))
    for n, c, lab in [(3, BRAND, "3인팀"), (5, "#1b7fb0", "5인팀"), (10, "#7a5cc0", "10인팀")]:
        ax.plot(d * 100, man(n * d * ac), color=c, lw=2.4, zorder=3, label=lab)
    for band, xd in [("보수 40%", 0.40), ("기본 55%", 0.55), ("낙관 70%", 0.70)]:
        ax.axvline(xd * 100, color=GREY, ls="--", lw=1, alpha=0.6, zorder=1)
        ax.text(xd * 100, ax.get_ylim()[1] * 0.02, band, rotation=90, fontsize=8,
                color=GREY, va="bottom", ha="right")
    ax.axvspan(41.2, 41.2, color=AMBER)  # noop keeps color used
    ax.set_xlabel("자동응답률 (%)"); ax.set_ylabel("연간 절감 (만원)")
    ax.set_title("절감은 자동응답률에 선형 비례한다\n세로선 = 이 연구의 보수·기본·낙관 가정",
                 fontsize=13, weight="bold")
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.grid(alpha=0.22); ax.legend(frameon=False, fontsize=10, title="상담 인력")
    fig.tight_layout(); fig.savefig(FIGS / "fig2_deflection.png", bbox_inches="tight"); plt.close(fig)
    print("fig2_deflection.png")


# ── fig3: fully-loaded cost breakdown (why '급여'는 진짜 비용이 아니다) ──
def fig3_loaded():
    # regular agent 3,000만 gross -> components (illustrative split within 1.25x)
    gross = 3000
    ins = gross * 0.10      # 4대보험
    sev = gross * 0.10      # 퇴직금(DC 8.3%~10%)
    ben = gross * 0.05      # 복리후생
    comps = [("급여(세전)", gross, BASE), ("4대보험", ins, "#5aa9c9"),
             ("퇴직금", sev, "#7a5cc0"), ("복리후생", ben, AMBER)]
    fig, ax = plt.subplots(figsize=(8.4, 3.0))
    left = 0
    for lab, val, c in comps:
        ax.barh(0, val, left=left, color=c, height=0.5, zorder=3, edgecolor="white")
        ax.text(left + val / 2, 0, f"{lab}\n{val:,.0f}", ha="center", va="center",
                fontsize=9.5, color="white", weight="bold")
        left += val
    ax.text(left + 30, 0, f"= {left:,.0f}만원\n완전부담", va="center", fontsize=11,
            weight="bold", color=INK)
    ax.set_xlim(0, left * 1.22); ax.set_ylim(-0.5, 0.5); ax.axis("off")
    ax.set_title("상담원 1인의 '진짜' 비용 — 급여는 80%뿐\n(정규 상담원 예시, 총부담 배수 1.25x)",
                 fontsize=13, weight="bold", pad=14)
    fig.tight_layout(); fig.savefig(FIGS / "fig3_loaded.png", bbox_inches="tight"); plt.close(fig)
    print("fig3_loaded.png")


# ── fig4: break-even vs subscription price ──
def fig4_breakeven():
    b = R["breakeven"]
    prices = [r["price_month"] for r in b["rows"]]
    nets = [man(r["net_saving"]) for r in b["rows"]]
    rois = [r["roi_multiple"] for r in b["rows"]]
    anchor = man(b["anchor_saving_team3"])
    x = np.arange(len(prices))
    fig, ax = plt.subplots(figsize=(8.0, 5.0))
    ax.axhline(anchor, color=GREY, ls="--", lw=1.2, zorder=1)
    ax.text(len(prices) - 0.5, anchor, f" 총 절감 {anchor:,.0f}만원", va="bottom", ha="right",
            fontsize=9, color=GREY)
    ax.bar(x, nets, color=BRAND, width=0.5, zorder=3)
    for xi, n, r in zip(x, nets, rois):
        ax.text(xi, n + 120, f"순 {n:,.0f}만원\nROI {r:.0f}배", ha="center", fontsize=10,
                weight="bold", color=INK)
    ax.set_xticks(x); ax.set_xticklabels([f"월 {p//10000}만원" for p in prices], fontsize=10.5)
    ax.set_ylabel("연간 순 절감 (만원)")
    ax.set_title("구독료를 빼도 남는 것 — 3인팀 기준\n(구독료는 가정, 절감은 자동응답 55% 모델)",
                 fontsize=13, weight="bold")
    ax.set_ylim(0, anchor * 1.15)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout(); fig.savefig(FIGS / "fig4_breakeven.png", bbox_inches="tight"); plt.close(fig)
    print("fig4_breakeven.png")


# ── fig5: sensitivity heatmap (deflection x team size) ──
def fig5_heatmap():
    s = R["sensitivity"]
    grid = np.array(s["grid"]) / 1e4  # 만원
    fig, ax = plt.subplots(figsize=(8.2, 5.6))
    im = ax.imshow(grid, aspect="auto", cmap="BuGn", origin="lower")
    ax.set_xticks(range(len(s["teams"]))); ax.set_xticklabels([f"{t}인" for t in s["teams"]])
    ax.set_yticks(range(len(s["deflections"]))); ax.set_yticklabels([f"{int(d*100)}%" for d in s["deflections"]])
    ax.set_xlabel("상담 인력 규모"); ax.set_ylabel("자동응답률")
    for i in range(grid.shape[0]):
        for j in range(grid.shape[1]):
            v = grid[i, j]
            ax.text(j, i, f"{v:,.0f}", ha="center", va="center", fontsize=8,
                    color="white" if v > grid.max() * 0.55 else INK)
    ax.set_title("연간 절감 민감도 (만원) — 자동응답률 × 인력\n두 변수만 알면 절감액이 정해진다",
                 fontsize=13, weight="bold")
    cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03); cb.set_label("연간 절감 (만원)")
    fig.tight_layout(); fig.savefig(FIGS / "fig5_heatmap.png", bbox_inches="tight"); plt.close(fig)
    print("fig5_heatmap.png")


# ── fig6: deflection benchmark landscape (where 55% sits, honesty) ──
def fig6_benchmarks():
    items = [
        ("미묘한 불만·항의", 20, RED),
        ("엔터프라이즈 중앙값", 41.2, GREY),
        ("이 연구 '기본' 가정", 55, BRAND),
        ("엔터프라이즈 상위 25%", 58.7, "#1b7fb0"),
        ("구조화 의도\n(예약·주문·인증)", 72, "#7a5cc0"),
        ("리더 챗봇 상한", 90, OPT),
    ]
    fig, ax = plt.subplots(figsize=(8.6, 4.8))
    y = np.arange(len(items))[::-1]
    for yi, (lab, val, c) in zip(y, items):
        ax.barh(yi, val, color=c, height=0.6, zorder=3)
        ax.text(val + 1, yi, f"{val:.0f}%".replace("41%", "41.2%").replace("59%", "58.7%"),
                va="center", fontsize=10, weight="bold", color=INK)
        ax.text(-1, yi, lab, va="center", ha="right", fontsize=9.5, color=INK)
    ax.axvspan(0, 100, color="none")
    ax.set_xlim(0, 100); ax.set_ylim(-0.6, len(items) - 0.4)
    ax.set_yticks([]); ax.set_xlabel("자동응답률 (%)")
    ax.set_title("자동응답률 벤치마크 지형 — 우리는 어디에 섰나\n구조화 문의는 65~80%대지만, 기본값을 55%로 낮춰 잡았다",
                 fontsize=13, weight="bold")
    ax.axvline(55, color=BRAND, ls=":", lw=1.2, alpha=0.7)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.grid(axis="x", alpha=0.2)
    ax.text(0.99, -0.16, "출처: Decagon · eesel · Alhena (2026). '45% 자동응답 ≈ 실해결 14%' 경고 반영",
            transform=ax.transAxes, ha="right", fontsize=8, color=GREY)
    fig.tight_layout(); fig.savefig(FIGS / "fig6_benchmarks.png", bbox_inches="tight"); plt.close(fig)
    print("fig6_benchmarks.png")


if __name__ == "__main__":
    fig1_money(); fig2_deflection(); fig3_loaded()
    fig4_breakeven(); fig5_heatmap(); fig6_benchmarks()
    print("all figures done")
