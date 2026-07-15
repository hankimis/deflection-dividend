"""Animated GIFs for The Deflection Dividend -> paper/figs/gif*.gif. Reads results/summary.json."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

plt.rcParams["font.family"] = "AppleGothic"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.dpi"] = 110

ROOT = Path(__file__).parent
FIGS = ROOT / "paper" / "figs"
R = json.loads((ROOT / "results" / "summary.json").read_text())
BRAND, GREY, INK, AMBER = "#0E8A6B", "#8a8f98", "#222831", "#c9962a"
AC = R["meta"]["agent_unit_cost"]
man = lambda n: n / 1e4


def _save(frames, name, ms=90, hold=10):
    frames = frames + [frames[-1]] * hold
    frames[0].save(FIGS / name, save_all=True, append_images=frames[1:],
                   duration=ms, loop=0, optimize=True)
    print(name)


def _grab(fig):
    fig.canvas.draw()
    img = Image.fromarray(np.asarray(fig.canvas.buffer_rgba())).convert("P", palette=Image.ADAPTIVE)
    plt.close(fig)
    return img


# gif1: deflection sweep 30->70%, 3인팀 절감 막대가 자라남
def gif1_sweep():
    frames = []
    for d in np.linspace(0.30, 0.70, 34):
        fig, ax = plt.subplots(figsize=(6.6, 4.6))
        save = man(3 * d * AC)
        ax.bar([0], [save], color=BRAND, width=0.5, zorder=3)
        ax.text(0, save + 150, f"{save:,.0f}만원", ha="center", fontsize=15, weight="bold", color=INK)
        ax.axvline(0, color="none")
        ax.set_xlim(-0.7, 0.7); ax.set_ylim(0, man(3 * 0.72 * AC))
        ax.set_xticks([]); ax.set_ylabel("연간 절감 (만원)")
        ax.set_title(f"자동응답률 {d*100:4.0f}%  →  3인팀 연간 절감", fontsize=13, weight="bold")
        for band, xd, c in [("보수", 0.40, GREY), ("기본", 0.55, BRAND), ("낙관", 0.70, AMBER)]:
            on = abs(d - xd) < 0.008
            ax.text(0.42, man(3 * 0.72 * AC) * (0.92 - [0.40, 0.55, 0.70].index(xd) * 0.09),
                    f"{'● ' if on else '○ '}{band} {int(xd*100)}%", fontsize=10,
                    color=c if on else GREY, weight="bold" if on else "normal")
        for s in ("top", "right"): ax.spines[s].set_visible(False)
        ax.grid(axis="y", alpha=0.2)
        fig.tight_layout(); frames.append(_grab(fig))
    _save(frames, "gif1_sweep.gif")


# gif2: team size 1->10, FTE 절감이 쌓이며 절감액 상승
def gif2_teamscale():
    frames = []
    for n in range(1, 11):
        fig, ax = plt.subplots(figsize=(6.8, 4.6))
        # stack of person-blocks; deflected share highlighted
        d = R["meta"]["inputs"]["DEFLECT"]["base"]
        fte = n * d
        ax.barh([0], [n], color="#d8dee6", height=0.5, zorder=2)
        ax.barh([0], [fte], color=BRAND, height=0.5, zorder=3)
        ax.text(fte / 2 if fte > 0.6 else fte + 0.15, 0, f"AI 흡수\n{fte:.1f} FTE",
                ha="center" if fte > 0.6 else "left", va="center", fontsize=10,
                color="white" if fte > 0.6 else INK, weight="bold")
        ax.text(n + 0.15, 0, f"{n}인", va="center", fontsize=11, color=INK)
        save = man(fte * AC)
        ax.set_xlim(0, 11); ax.set_ylim(-0.5, 0.9); ax.set_yticks([])
        ax.set_xlabel("상담 인력 규모")
        ax.set_title(f"{n}인 상담팀 → AI가 {fte:.1f}명분 흡수 → 연 {save:,.0f}만원 절감",
                     fontsize=12.5, weight="bold")
        for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
        fig.tight_layout(); frames.append(_grab(fig))
    _save(frames, "gif2_teamscale.gif", ms=280, hold=6)


# gif3: break-even — 구독료를 절감에서 빼도 거의 안 줄어듦
def gif3_breakeven():
    frames = []
    anchor = man(R["breakeven"]["anchor_saving_team3"])
    for price_m in np.linspace(0, 60_0000, 30):  # 0 ~ 60만원/월
        fig, ax = plt.subplots(figsize=(6.8, 4.6))
        yr = man(price_m * 12)
        net = anchor - yr
        ax.bar([0], [anchor], color="#d8dee6", width=0.5, zorder=2, label="총 절감")
        ax.bar([0], [net], color=BRAND, width=0.5, zorder=3, label="순 절감")
        ax.text(0, net / 2, f"순 절감\n{net:,.0f}만원", ha="center", va="center",
                fontsize=13, weight="bold", color="white")
        ax.text(0, anchor + 150, f"구독료 월 {price_m/1e4:,.0f}만원 → 연 {yr:,.0f}만원 차감",
                ha="center", fontsize=11, color=INK)
        ax.set_xlim(-0.7, 0.7); ax.set_ylim(0, anchor * 1.2); ax.set_xticks([])
        ax.set_ylabel("3인팀 연간 절감 (만원)")
        ax.set_title("구독료를 빼도 절감은 거의 그대로", fontsize=13, weight="bold")
        for s in ("top", "right"): ax.spines[s].set_visible(False)
        ax.grid(axis="y", alpha=0.2); ax.legend(frameon=False, fontsize=9, loc="upper right")
        fig.tight_layout(); frames.append(_grab(fig))
    _save(frames, "gif3_breakeven.gif", ms=110)


if __name__ == "__main__":
    gif1_sweep(); gif2_teamscale(); gif3_breakeven()
    print("all gifs done")
