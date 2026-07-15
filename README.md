<h1 align="center">The Deflection Dividend</h1>

<p align="center"><em>대기업 콜센터의 AI 자동화는 다들 말한다. 정작 레버리지가 가장 큰 소상공인·중소기업의 경제성은 아무도 계산하지 않았다. 공개 벤치마크 두 개만으로 계산해 봤다.</em></p>

<p align="center">
  <img alt="status" src="https://img.shields.io/badge/status-model-c0392b">
  <img alt="type" src="https://img.shields.io/badge/type-economic%20model-0E8A6B">
  <img alt="segment" src="https://img.shields.io/badge/segment-Korean%20SMB-2e6fb0">
  <img alt="license" src="https://img.shields.io/badge/license-MIT-2a7f3f">
  <img alt="reproducible" src="https://img.shields.io/badge/reproducible-benchmark--grounded-c9962a">
</p>

<p align="center"><strong>IOV Labs (아이오브연구소)</strong> · 한국 SMB AI 상담 자동화의 투명한 경제 모델</p>

---

> **이해관계 명시.** 저자는 한국형 AI 상담 자동화 제품(TALK, `talk.rai.kr`)을 운영하는 IOV 소속입니다. 본 연구는 제품 성과 광고가 **아니라** 공개 벤치마크로 구성한 시장 경제 모델이며, TALK는 이 계층에 속하는 한 구현 사례로만 등장합니다. **어떤 자사 제품의 실측 고객 데이터도 사용하지 않았습니다.** 이것은 측정이 아니라 모델입니다.

<p align="center"><img alt="money shot" src="paper/figs/fig1_money.png" width="92%"></p>
<p align="center"><sub>고객 규모별 연간 인건비 절감. 오차막대는 자동응답률 보수(40%)~낙관(70%) 구간. 단가는 정규 상담원 완전부담 3,750만원/인·년.</sub></p>

<table>
<tr>
<td width="33%"><img alt="deflection sweep" src="paper/figs/gif1_sweep.gif"><br><sub>자동응답률이 오르면 절감이 선형으로 커진다.</sub></td>
<td width="33%"><img alt="team scale" src="paper/figs/gif2_teamscale.gif"><br><sub>상담팀이 클수록 AI가 흡수하는 인력(FTE)이 쌓인다.</sub></td>
<td width="33%"><img alt="break-even" src="paper/figs/gif3_breakeven.gif"><br><sub>구독료를 빼도 절감은 거의 그대로.</sub></td>
</tr>
</table>

## 질문

한국 사업체의 절대다수는 상담 전담 인력이 1인 이하인 소상공인·중소기업(SMB)이다. 이들에게 상담은 사장이 장사 중간에 직접 받거나, 1~5인이 겸업으로 처리하는 일이다. **자동화 레버리지가 가장 큰 집단인데, 그 경제성은 가장 덜 측정됐다.** 이 공백을 겨냥해, 공개 벤치마크 두 개로 절감을 계산한다.

## 핵심 결과

1. **상담원의 진짜 비용은 급여의 1.2~1.25배.** 4대보험·퇴직금·복리후생을 더하면 정규 상담원 1인의 완전부담은 약 **3,750만원/년**이다. 급여는 그중 80%뿐이다.
2. **3인팀 기준 연 6,188만원 절감.** 자동응답률을 구조화 문의의 하한선인 55%로 보수적으로 잡을 때, 3인팀은 1.65 FTE·연 6,188만원, 5인팀은 1억 312만원, 10인팀은 2억 625만원을 절감한다.
3. **결론은 자동응답률 하나에 선형으로 달려 있다.** 그래서 낙관적으로 쓰지 않았다. 구조화 문의는 벤치마크상 65~80%지만, "45% 자동응답 ≈ 실해결 14%"라는 경고를 반영해 기본값을 55%로 낮췄다.
4. **구독료를 빼도 회수 배수 17~52배.** 3인팀 절감 대비, 월 10~30만원 구독료를 차감해도 순 절감은 5,828~6,068만원이다.
5. **소상공인에겐 인력이 아니라 시간.** 상담 직원이 없는 가게는 사장의 시간을 되돌려 받는다(월 약 29시간). 심야·주말 문의의 매출 전환은 절감이 아니라 매출이라 모델에서 뺐다(보수 처리).

> **한 줄.** 자동화의 절감은 "자동응답률 × 필요 인력 × 완전부담 단가"라는 세 숫자로 결정된다. 셋 다 공개 벤치마크로 알 수 있고, 그래서 SMB 절감은 산술이다. 남은 불확실성은 오직 자동응답률 하나이며, 우리는 그것을 보수적으로 잡았다.

## 그림

<table>
<tr>
<td width="50%"><img alt="loaded cost" src="paper/figs/fig3_loaded.png"><br><sub><b>Fig 1.</b> 상담원 1인의 완전부담 비용: 급여는 80%뿐.</sub></td>
<td width="50%"><img alt="benchmarks" src="paper/figs/fig6_benchmarks.png"><br><sub><b>Fig 2.</b> 자동응답률 벤치마크 지형: 기본값 55%는 구조화 대역보다 보수적.</sub></td>
</tr>
<tr>
<td width="50%"><img alt="deflection linear" src="paper/figs/fig2_deflection.png"><br><sub><b>Fig 3.</b> 절감은 자동응답률에 선형 비례.</sub></td>
<td width="50%"><img alt="heatmap" src="paper/figs/fig5_heatmap.png"><br><sub><b>Fig 4.</b> 절감 민감도: 자동응답률 × 인력 규모.</sub></td>
</tr>
</table>

## 스코어보드

**연간 인건비 절감 (단가 3,750만원/인·년):**

| 고객 프로필 | 상담 인력 | 절감 FTE (보수/기본/낙관) | 연 절감 (기본 55%) |
|---|---:|---:|---:|
| 소상공인(1인 겸업) | 1 | 0.4 / 0.6 / 0.7 | 2,062만원 |
| **소형 CS 3인팀** | **3** | **1.2 / 1.7 / 2.1** | **6,188만원** |
| 중소 CS 5인팀 | 5 | 2.0 / 2.8 / 3.5 | 10,312만원 |
| CS 10인팀 | 10 | 4.0 / 5.5 / 7.0 | 20,625만원 |

**입력값 (전부 공개 벤치마크, 2026):**

| 축 | 값 | 근거 |
|---|---|---|
| 상담원 완전부담 | 3,750만원/인·년 | 급여 3,000만 × 1.25 |
| 총부담 배수 | 1.20~1.25 | 4대보험 9~11% + 퇴직금 8.3~10% + 복리후생 2~5% |
| 자동응답률(기본) | 55% | 구조화 문의 65~80%를 보수적 하향 |

## 방법

새 실험 데이터를 만들지 않는다. 두 공개 벤치마크(한국 상담원 완전부담 인건비, AI 상담 자동응답률)를 결합하면 SMB 절감이 산술적으로 결정된다는 점을 보이고, 그 산술을 완전히 공개한다. 절감 FTE = 상담 인력 × 자동응답률, 절감액 = 절감 FTE × 완전부담 단가. 보수/기본/낙관 3구간과 민감도 격자를 함께 보고한다. 사전 가정과 confound는 [DESIGN.md](DESIGN.md)에 있다.

## 재현

```bash
python model.py    # 경제 모델 -> results/summary.json
python viz.py      # 정적 그림 -> paper/figs/*.png
python gifs.py     # 애니메이션 GIF
```

입력값(`model.py` 상단)을 바꾸면 결론이 바뀐다. 그게 요점이다.

## 정직한 한계

- **모델이지 측정이 아니다.** 실제 자동응답률은 업종·지식품질·문의구성에 따라 이 범위를 벗어날 수 있다.
- **자동응답률 ≠ 완전해결률.** 넘긴 문의의 실제 해결 여부는 별도 측정이 필요하며, 그래서 기본값을 하향했다.
- **가정 두 개가 남아 있다:** 실제 구독료, 소상공인 응대시간(2h/일).
- **절감이 곧 해고를 뜻하지 않는다.** 성장 흡수나 인력 재배치가 현실적 형태다.

## 다음 단계: 모델을 실증으로

필요한 것은 대규모 연구가 아니라 **단일 측정**이다. 실제 SMB 고객 한 곳에서 한 달간 (i) 총 문의 수, (ii) 자동응답률, (iii) 완전해결률, (iv) 상담원 이관율을 기록하면 55%라는 단일 가정이 실측값으로 대체되고, 전체 결론이 실증 데이터로 승격된다.

## 논문

기술 + 경제 논문은 [`paper/`](paper/)에 있다 (Typst). SMB 자동화가 왜 덜 측정됐는지, 에스컬레이션 구조가 왜 절감의 형태를 결정하는지 다룬다.

## 인용

```bibtex
@misc{kim2026deflection,
  title  = {The Deflection Dividend: The Economics of AI Customer-Service Automation for Korean SMBs},
  author = {Kim, Han},
  year   = {2026},
  note   = {IOV Labs. https://github.com/hankimis/deflection-dividend}
}
```

MIT (see [LICENSE](LICENSE)).
