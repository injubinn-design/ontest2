# -*- coding: utf-8 -*-
"""온톨로지 원자료: 논문 2편(P01 부추 ATE, P02 금목서 OFWE)의 발견·용어·조건.
인용문(quote)은 build.py 가 원본 PDF 쪽 텍스트와 자동 대조한다(공백·소프트하이픈 무시)."""

PAPERS = {
    "P01": dict(title="Allium tuberosum extract attenuates dexamethasone-induced muscle atrophy by modulating the PI3K/AKT pathway",
                journal="Food Bioscience 85 (2026) 109978", year=2026, doi="", pdf="ate-dex-muscle-atrophy-2026.pdf",
                short="부추 ATE", extract="E1"),
    "P02": dict(title="Fragrant olive (Osmanthus fragrans Lour.) flower extract attenuates dexamethasone-induced muscle atrophy through stimulation of PI3K/Akt pathway in C2C12 myotubes and C57BL/6 mice",
                journal="Journal of Functional Foods 125 (2025) 106694", year=2025, doi="10.1016/j.jff.2025.106694",
                pdf="Fragrant olive (Osmanthus fragrans Lour.) flower extract attenuates.pdf",
                short="금목서 OFWE", extract="E2"),
    "P03": dict(title="Pro-myogenic and anti-atrophic effects of Padina arborescens extract through Akt/mTOR signaling in dexamethasone-induced C2C12 cells and zebrafish model",
                journal="In Vitro Cell. Dev. Biol.–Animal 62 (2026) 801–814", year=2026, doi="10.1007/s11626-026-01181-z",
                pdf="*Padina arborescens*", short="파디나 PAE", extract="E3"),
    "P04": dict(title="Protective Effects of Momordica charantia Extract on Dexamethasone-Induced Sarcopenic Changes in C2C12 Cells: Integrated Network Pharmacology and Experimental Validation",
                journal="Pharmaceuticals 19 (2026) 893", year=2026, doi="10.3390/ph19060893", pdf="pharmaceuticals-19-00893-v2.pdf",
                short="여주 MCE", extract="E4"),
}

PLANTS = [
    ("PL1", "Allium tuberosum", "부추", "garlic chives", "P01"),
    ("PL2", "Osmanthus fragrans Lour.", "금목서(fragrant olive)", "Oleaceae", "P02"),
    ("PL3", "Padina arborescens", "파디나(갈조류)", "brown alga", "P03"),
    ("PL4", "Momordica charantia", "여주(bitter melon)", "Cucurbitaceae", "P04"),
]

# extract_id, 약칭, 이름, plant, 용매, 온도℃, 시간h, 수율%, 후처리, paper
EXTRACTS = [
    ("E1", "ATE", "부추 추출물 (Allium tuberosum extract)", "PL1", "50% 에탄올 1:20", 100, 3, None, "동결건조", "P01", 2),
    ("E2", "OFWE", "금목서 꽃 물추출물 (Osmanthus fragrans water extract)", "PL2", "증류수", 95, 3, 35.5, "여과·감압농축", "P02", 2),
    ("E3", "PAE", "파디나 에탄올 추출물 (Padina arborescens ethanolic extract)", "PL3", "70% 에탄올 1:10, 상온", None, 24, 15.08, "여과·원심·농축·동결건조", "P03", 3),
    ("E4", "MCE", "여주 추출물 (Momordica charantia extract)", "PL4", "50% 에탄올 1:1(w/v), 초음파 3회", 60, 1.5, None, "원심·동결건조", "P04", 18),
]

COMPOUNDS = [("CP1", "acteoside"), ("CP2", "총페놀(TPC)"), ("CP3", "quercetin")]
EXTRACT_COMPOUND = [("E2", "CP1", 5.35, "% (w/w, HPLC 270 nm)", "P02", 3, "acteoside to be the major component"),
                    ("E3", "CP2", 36, "mg GAE/g (Folin-Ciocalteu)", "P03", 3, "The TPC of PAE was 36 ± 0.15 mg GAE/g extract"),
                    ("E4", "CP3", None, "UPLC-Q-TOF-HRMS 잠정 동정(정량 아님)", "P04", 5, "revealing 10 putative compounds, including several cucurbitane-type triterpenoids and quercetin")]

# system_id, 이름, 종류, 계통, 비고
SYSTEMS = [
    ("S1", "C2C12 근관세포", "cell", "C2C12 (mouse myoblast→myotube)"),
    ("S2", "ICR 마우스", "animal", "ICR"),
    ("S3", "C57BL/6 마우스", "animal", "C57BL/6"),
    ("S4", "제브라피시 유생", "animal", "Danio rerio, 5 dpf"),
]

# condition_id, paper, extract, system, 유도(DEX), 추출물 투여, 기간/비고
CONDITIONS = [
    ("C1", "P01", "E1", "S1", "DEX 300 μM 24 h", "ATE 50–200 μg/mL 24 h", "분화 6일 근관 / 근관 처리"),
    ("C2", "P01", "E1", "S2", "DEX 1 mg/kg/일 복강", "ATE 500 mg/kg 경구", "투여 3주(총 6주), 사다리 운동 병행"),
    ("C3", "P02", "E2", "S1", "DEX 10 μM", "OFWE 40·80 μg/mL", "분화 4일 근관"),
    ("C4", "P02", "E2", "S3", "DEX 10 mg/kg/일 복강 10일", "OFWE 100·200 mg/kg/일 경구", "OFWE 17일(DEX 1주 전부터), 군당 10마리"),
    ("C5", "P03", "E3", "S1", "DEXA 100 μM 6일", "PAE 50–200 μg/mL 6일", "분화 6–7일 근관, 독성은 50–400 μg/mL 확인"),
    ("C6", "P03", "E3", "S4", "DEXA 100 μM 2일", "PAE 50–200 μg/mL 2일 선처리", "5 dpf 유생, 군당 10마리"),
    ("C7", "P04", "E4", "S1", "DEX 10 μM 7일", "MCE 50·100 μg/mL 7일(형태 12–100)", "분화 7일 근관, 독성은 1.6–400 μg/mL 확인"),
]

# 효과 분류 (그래프 색상)
CATS = {
    "syn": ("단백질 합성·근분화", "#9db8ee"),
    "deg": ("단백질 분해", "#f4bb8a"),
    "aox": ("항산화·항염증", "#a3d9aa"),
    "phe": ("근육 형태·기능", "#cbb0ea"),
    "cmp": ("성분", "#86cfc4"),
}

# 시소러스: id, 분류(kind), 대표어(ko), 영문, 변형 목록, 상위어 id, 효과분류, 비고
T = []
def t(id, kind, ko, en, variants, bt=None, cat=None, note=""):
    T.append(dict(id=id, kind=kind, ko=ko, en=en, variants=variants, bt=bt, cat=cat, note=note))

t("T01", "질환", "근위축", "muscle atrophy", ["muscle atrophy", "muscle wasting", "muscle loss"], None, None, "단백질 분해가 합성을 넘어 근육량·섬유 크기·기능이 줄어드는 상태(P02 서론)")
t("T02", "질환", "근감소증", "sarcopenia", ["sarcopenia"], "T01", None, "연령성. 두 논문의 DEX 모델은 이것과 다름(P01 명시)")
t("T03", "분류", "단백질 합성 경로", "protein synthesis pathway", [], None, "syn", "분류 노드")
t("T10", "경로", "PI3K/Akt/mTOR 경로", "PI3K/Akt/mTOR pathway", ["PI3K/AKT pathway", "PI3K/Akt pathway", "PI3K/Akt/mTOR", "PI3K/AKT/mTOR"], "T03", "syn", "")
t("T11", "마커", "PI3K", "phosphoinositide 3-kinase", ["PI3K", "p-PI3K", "phosphoinositide 3-kinase"], "T10", "syn", "P01: mRNA / P02: 인산화 단백질")
t("T12", "마커", "Akt", "protein kinase B", ["Akt", "AKT", "p-Akt", "protein kinase B"], "T10", "syn", "대소문자 표기만 다름(P01 AKT, P02 Akt)")
t("T13", "마커", "mTOR", "mammalian target of rapamycin", ["mTOR", "p-mTOR", "mammalian target of rapamycin"], "T10", "syn", "")
t("T14", "마커", "p70S6K", "p70 ribosomal S6 kinase", ["p70S6K", "p-p70S6K", "S6K1", "p70 ribosomal S6 kinase"], "T10", "syn", "S6K1 = p70S6K 는 일반 지식 기반 동일시(두 논문이 다른 표기 사용)")
t("T15", "마커", "4EBP1", "4E-binding protein 1", ["4EBP1", "p-4EBP1", "4E-binding protein 1"], "T10", "syn", "")
t("T04", "분류", "단백질 분해", "protein degradation", [], None, "deg", "분류 노드")
t("T20", "경로", "유비퀴틴–프로테아솜계", "ubiquitin-proteasome system", ["ubiquitin proteasome system", "ubiquitin-proteasome system", "E3 ubiquitin ligase", "E3 ubiquitin ligases"], "T04", "deg", "")
t("T21", "마커", "MuRF1", "muscle RING-finger protein-1", ["MuRF1", "MuRF-1", "muscle RING-finger protein-1", "muscle Ring-finger protein 1"], "T20", "deg", "논문1 MuRF-1, 논문2 MuRF1")
t("T22", "마커", "atrogin-1", "muscle atrophy F-box", ["atrogin-1", "Atrogin-1", "muscle atrophy F-box", "MAFbx"], "T20", "deg", "")
t("T23", "마커", "FoxO3a", "forkhead box O3a", ["FoxO3a", "p-FoxO3a", "forkhead box O3a"], "T04", "deg", "P02만 측정. Akt 인산화가 핵 이동을 막음")
t("T24", "마커", "myostatin", "myostatin", ["myostatin", "Myostatin", "Mstn"], "T04", "deg", "P02만 측정. P01은 논의에서만 언급")
t("T05", "분류", "근분화·근섬유", "myogenic differentiation", [], None, "syn", "분류 노드")
t("T31", "마커", "MyoD", "myoblast determination protein 1", ["MyoD", "myoblast determination protein"], "T05", "syn", "")
t("T32", "마커", "myogenin", "myogenin (MyoG)", ["myogenin", "MyoG"], "T05", "syn", "P01 myogenin, P02 MyoG")
t("T33", "마커", "MHC", "myosin heavy chain", ["MHC", "MyHC", "myosin heavy chain"], "T05", "syn", "")
t("T34", "마커", "근섬유 type 2", "type 2 muscle fiber (Myh2/1/4)", ["type 2", "Myh2"], "T05", "syn", "P01 만 측정(Myh 계열 mRNA). MHC 와 관련어")
t("T06", "분류", "IGF-1 신호", "IGF-1 signaling", [], None, "syn", "분류 노드")
t("T35", "마커", "IGF-1R", "IGF-1 receptor", ["IGF-1R", "IGF-1 receptor"], "T06", "syn", "")
t("T36", "마커", "IGF-1", "insulin-like growth factor 1", ["IGF-1"], "T06", "syn", "")
t("T07", "분류", "항산화 효소", "antioxidant enzymes", ["antioxidant enzymes"], None, "aox", "분류 노드")
t("T41", "마커", "CAT", "catalase", ["CAT", "catalase"], "T07", "aox", "")
t("T42", "마커", "SOD", "superoxide dismutase", ["SOD", "superoxide dismutase"], "T07", "aox", "")
t("T43", "마커", "GPx", "glutathione peroxidase", ["GPx", "glutathione peroxidase"], "T07", "aox", "")
t("T08", "분류", "염증 매개체", "inflammatory mediators", [], None, "aox", "분류 노드")
t("T51", "마커", "NF-κB", "nuclear factor-kappa B", ["NF-κB", "p-NF-κB", "nuclear factor-kappa B"], "T08", "aox", "P02: 인산화 단백질")
t("T52", "마커", "TNF-α", "tumor necrosis factor-alpha", ["TNF-α", "tumor necrosis factor-alpha"], "T08", "aox", "")
t("T53", "마커", "IL-6", "interleukin-6", ["IL-6", "interleukin-6"], "T08", "aox", "")
t("T54", "마커", "IL-1β", "interleukin-1 beta", ["IL-1β", "interleukin-1 beta"], "T08", "aox", "")
t("T55", "마커", "IL-10", "interleukin-10", ["IL-10"], "T08", "aox", "항염증 사이토카인. P01 만 측정")
t("T09", "분류", "근육 표현형", "muscle phenotype", [], None, "phe", "분류 노드")
t("T61", "마커", "근육 무게", "muscle weight", ["muscle weight", "muscle weights", "muscle mass"], "T09", "phe", "")
t("T62", "마커", "근섬유 단면적(CSA)", "cross-sectional area", ["CSA", "cross-sectional area"], "T09", "phe", "")
t("T63", "마커", "악력", "grip strength", ["grip strength"], "T09", "phe", "")
t("T64", "마커", "운동 지구력", "exercise capacity / endurance", ["running distance", "exercise endurance", "running capacity"], "T09", "phe", "P02 트레드밀")
t("T65", "마커", "체중", "body weight", ["body weight"], "T09", "phe", "")
t("T66", "마커", "운동성(이동 거리·활동 시간)", "locomotor activity", ["locomotor activity", "swimming distance", "active time"], "T09", "phe", "논문3 제브라피시 행동 지표")
t("T67", "마커", "근관 직경·길이", "myotube diameter and length", ["myotube diameter", "myotube formation", "morphological index", "myotube length"], "T09", "phe", "논문3 면역형광")
t("T68", "마커", "안전성 지표(생존율·체장·심박)", "survival, body length, heart rate", ["survival rate", "body length", "heart rate"], "T09", "phe", "논문3 제브라피시")
t("T69", "마커", "세포 생존율", "cell viability", ["cell viability"], "T09", "phe", "논문3 CCK-8")
t("T91", "마커", "MMP-2", "matrix metalloproteinase-2", ["MMP-2", "MMP2"], "T04", "deg", "논문4만 측정. 세포외기질 리모델링")
t("T92", "마커", "MMP-9", "matrix metalloproteinase-9", ["MMP-9", "MMP9"], "T04", "deg", "논문4만 측정. 세포외기질 리모델링")
t("T93", "마커", "p38 MAPK", "p38 mitogen-activated protein kinase", ["p38 MAPK", "p-p38", "p38"], "T03", "syn", "논문4만 측정(p-p38). 인과는 미증명")
t("T70", "원료", "부추", "Allium tuberosum", ["Allium tuberosum", "garlic chives", "AT"], None, None, "")
t("T71", "추출물", "부추 추출물(ATE)", "Allium tuberosum extract", ["ATE", "Allium tuberosum extract"], "T70", None, "50% 에탄올 추출")
t("T72", "원료", "금목서", "Osmanthus fragrans", ["Osmanthus fragrans", "fragrant olive", "O. fragrans"], None, None, "")
t("T73", "추출물", "금목서 꽃 물추출물(OFWE)", "Osmanthus fragrans water extract", ["OFWE", "Osmanthus fragrans water extract"], "T72", None, "증류수 추출")
t("T74", "성분", "acteoside", "acteoside", ["acteoside"], "T73", "cmp", "OFWE 표준화 지표 5.35%")
t("T75", "추출물", "파디나 에탄올 추출물(PAE)", "Padina arborescens ethanolic extract", ["PAE", "Padina arborescens extract", "ethanolic extract"], "T76", None, "70% 에탄올 추출")
t("T76", "원료", "파디나 아르보레센스", "Padina arborescens", ["Padina arborescens", "P. arborescens"], None, None, "갈조류")
t("T77", "성분", "총페놀(TPC)", "total phenolic content", ["total phenolic content", "TPC"], "T75", "cmp", "Folin-Ciocalteu, mg GAE/g")
t("T85", "시험계", "제브라피시 유생", "zebrafish larvae", ["zebrafish", "Danio rerio"], None, None, "논문3, 5 dpf")
t("T78", "원료", "여주", "Momordica charantia", ["Momordica charantia", "bitter melon", "M. charantia"], None, None, "박과")
t("T79", "추출물", "여주 추출물(MCE)", "Momordica charantia extract", ["MCE", "Momordica charantia extract"], "T78", None, "50% 에탄올 초음파 추출")
t("T86", "성분", "quercetin", "quercetin", ["quercetin"], "T79", "cmp", "MCE에서 잠정 동정, 함량 미정량")
t("T80", "유도제", "덱사메타손(DEX)", "dexamethasone", ["DEX", "DEXA", "dexamethasone"], None, None, "합성 글루코코르티코이드. 근위축 유도")
t("T81", "분류", "글루코코르티코이드", "glucocorticoids (GCs)", ["GCs", "glucocorticoids", "glucocorticoid"], None, None, "T80 의 상위어")
T[-2]["bt"] = "T81"  # DEX → GCs
t("T82", "시험계", "C2C12 근관세포", "C2C12 myotubes", ["C2C12", "C2C12 myotubes", "C2C12 myotube"], None, None, "")
t("T83", "시험계", "ICR 마우스", "ICR mice", ["ICR mice", "ICR"], None, None, "P01")
t("T84", "시험계", "C57BL/6 마우스", "C57BL/6 mice", ["C57BL/6"], None, None, "P02")
t("T90", "개념", "활성산소종(ROS)", "reactive oxygen species", ["ROS", "reactive oxygen species"], None, None, "P02 논의에서 근위축 기전으로 언급, 직접 측정은 없음")

# 관련어(RT) 쌍
RT = [("T21", "T23"), ("T23", "T12"), ("T24", "T21"), ("T33", "T34"), ("T51", "T52"), ("T51", "T53"), ("T51", "T54"),
      ("T36", "T35"), ("T74", "T73"), ("T80", "T01"), ("T90", "T51"), ("T55", "T52"), ("T10", "T23")]

# 발견: (paper, condition, term, dir, level, quote, page)   dir: up/down/ns
F = []
def f(paper, cond, term, d, level, quote, page):
    F.append(dict(paper=paper, cond=cond, term=term, dir=d, level=level, quote=quote, page=page))

# ---- P01 (ATE) — 관계.csv R16–R30 과 같은 근거 ----
q_mass = "The muscle weights, which were significantly reduced compared with the CON group, were improved in the ATE group"
f("P01", "C2", "T63", "up", "생리 지표", "ATE treatment, particularly at 500 mg/kg, effectively restored DEX-impaired muscle mass, strength, and muscle fiber cross-sectional", 1)
f("P01", "C2", "T61", "up", "생리 지표", q_mass, 4)
f("P01", "C2", "T62", "up", "조직 지표", "the cross-sectional area was significantly increased in the ATE group", 4)
f("P01", "C1", "T21", "down", "mRNA", "were significantly suppressed by ATE, returning to the level of the CON group at concentrations of 100 μg/mL and above", 4)
f("P01", "C1", "T22", "down", "mRNA", "were significantly suppressed by ATE, returning to the level of the CON group at concentrations of 100 μg/mL and above", 4)
q = "The mRNA expression levels of mTOR and AKT, which are related to protein synthesis in myocytes, were significantly decreased by DEX and were restored by ATE in a dose-dependent manner"
f("P01", "C1", "T13", "up", "mRNA", q, 4)
f("P01", "C1", "T12", "up", "mRNA", q, 4)
f("P01", "C2", "T21", "down", "mRNA", "In the ATE group, the gene expression level was effectively suppressed", 5)
f("P01", "C2", "T22", "down", "mRNA", "In the ATE group, the gene expression level was effectively suppressed", 5)
q = "The mRNA expression levels of PI3K, AKT, mTOR, and S6K1, which were significantly decreased in the DEX group, improved in the ATE"
for tm in ("T11", "T12", "T13", "T14"):
    f("P01", "C2", tm, "up", "mRNA", q, 5)
f("P01", "C2", "T31", "up", "mRNA", "The mRNA expression of MyoD was significantly increased in the ATE group", 4)
f("P01", "C2", "T32", "up", "단백질", "the protein expression level of myogenin was significantly increased in the ATE group", 4)
f("P01", "C2", "T34", "up", "mRNA", "it was confirmed that the ATE group significantly restored them", 5)
f("P01", "C1", "T55", "up", "발현", "was significantly decreased by DEX and was dose-dependently up-regulated by ATE treatment", 5)
f("P01", "C1", "T35", "up", "발현", "The reduced expression of IGF-1R was dose-dependently increased by ATE", 5)
f("P01", "C1", "T36", "ns", "발현", "Although ATE did not directly increase IGF-1 expression", 8)

# ---- P02 (OFWE) ----
q = "OFWE significantly upregulated the phosphorylation of PI3K, Akt, mTOR, p70S6K, and 4EBP1"
for tm in ("T11", "T12", "T13", "T14", "T15"):
    f("P02", "C3", tm, "up", "인산화 단백질", q, 5)
q = "OFWE treatment improved the mRNA expression levels in a dose-dependent manner"
for tm in ("T31", "T32", "T33"):
    f("P02", "C3", tm, "up", "mRNA", q, 5)
f("P02", "C3", "T24", "down", "mRNA", "significantly decreased the Mstn expression", 5)
q = "OFWE suppressed the DEX-induced increase in MuRF1 and atrogin-1 expression in a concentration-dependent manner"
f("P02", "C3", "T21", "down", "mRNA", q, 5)
f("P02", "C3", "T22", "down", "mRNA", q, 5)
f("P02", "C3", "T23", "up", "인산화 단백질", "the phosphorylation of FoxO3a that is regulated by the PI3K/Akt signaling pathway was significantly diminished in the DEX-treated group but was increased by OFWE", 5)
for tm in ("T41", "T42", "T43"):
    f("P02", "C3", tm, "up", "mRNA", "these reductions were ameliorated by OFWE treatment", 5)
f("P02", "C3", "T51", "down", "인산화 단백질", "but this increase was markedly inhibited by OFWE", 6)
q = "the increased mRNA expression levels of tumor necrosis factor-alpha (TNF-α), interleukin-6 (IL-6), and interleukin-1 beta (IL-1β) were also reduced by OFWE"
for tm in ("T52", "T53", "T54"):
    f("P02", "C3", tm, "down", "mRNA", q, 6)
f("P02", "C4", "T65", "ns", "생리 지표", "OFWE increased body weight compared to that of the DEX group, but the difference was not", 6)
f("P02", "C4", "T61", "up", "생리 지표", "OFWE treatment inhibited muscle weight loss", 7)
f("P02", "C4", "T62", "up", "조직 지표", "OFWE treatment increased the CSA in a dose-dependent manner", 7)
f("P02", "C4", "T63", "up", "생리 지표", "OFWE significantly recovered muscle strength loss similar to that in the CON group", 7)
f("P02", "C4", "T64", "up", "생리 지표", "the DEX group showed reduced running distance and time to exhaustion, which were further sustained by OFWE supplementation", 7)
q = "such decreases were restored through the administration of OFWE"
for tm in ("T11", "T12", "T13"):
    f("P02", "C4", tm, "up", "인산화 단백질", q, 8)
f("P02", "C4", "T14", "up", "인산화 단백질", "p70S6K and p-4EBP1 levels were significantly higher in the OFWE-treated groups", 8)
f("P02", "C4", "T15", "up", "인산화 단백질", "p70S6K and p-4EBP1 levels were significantly higher in the OFWE-treated groups", 8)
q = "the expression of all these mRNA in the 200 mg/kg OFWE-administered group was as high as that in the CON group"
for tm in ("T31", "T32", "T33"):
    f("P02", "C4", tm, "up", "mRNA", q, 8)
q = "the mRNA expression levels of Mstn, MuRF1, and atrogin-1 were markedly elevated in the DEX group, but OFWE suppressed their expression"
for tm in ("T24", "T21", "T22"):
    f("P02", "C4", tm, "down", "mRNA", q, 8)
f("P02", "C4", "T23", "up", "인산화 단백질", "but OFWE significantly restored this protein level compared to that in the DEX group", 8)
for tm in ("T41", "T42", "T43"):
    f("P02", "C4", tm, "up", "mRNA", "OFWE treatment dramatically restored the mRNA expression", 8)
f("P02", "C4", "T51", "down", "인산화 단백질", "OFWE considerably suppressed this expression in a dose-dependent manner", 8)
q = "the expression levels of inflammatory cytokines, including TNF-α, IL-6, and IL-1β, were downregulated by OFWE treatment"
for tm in ("T52", "T53", "T54"):
    f("P02", "C4", tm, "down", "mRNA", q, 8)

# ---- P03 (PAE) — PDF 쪽 기준 ----
q = "co-treatment with PAE effectively restored the modulation of the Akt/ mTOR pathway and upregulated the expression level of myogenic regulatory proteins in a concentration-dependent manner"
for tm in ("T12", "T13", "T31", "T32"):
    f("P03", "C5", tm, "up", "단백질(웨스턴)", q, 5)
f("P03", "C5", "T12", "up", "인산화 단백질", "PAE treatment markedly enhanced Akt phosphorylation and increased mTOR", 5)
f("P03", "C5", "T13", "up", "총 단백질(인산화 아님)", "PAE treatment markedly enhanced Akt phosphorylation and increased mTOR", 5)
f("P03", "C5", "T31", "up", "단백질(웨스턴)", "Western blot analysis revealed that PAE treatment significantly upregulated MyoD", 5)
f("P03", "C5", "T33", "up", "단백질(웨스턴)", "PAE treatment significantly upregulated MyHC protein synthesis compared with the untreated control", 4)
f("P03", "C5", "T67", "up", "면역형광", "Treatment with PAE markedly enhanced myotube formation, as reflected by a dose-dependent increase in myotube diameter and length", 4)
f("P03", "C5", "T33", "up", "단백질(웨스턴)", "co-treatment with PAE restored MyHC protein levels to near-control values", 5)
f("P03", "C5", "T67", "up", "면역형광", "these reductions were effectively reversed by PAE in a dose- dependent manner", 5)
q = "the observed dose-dependent reduction of MuRF1 and Atrogin-1 expression levels strongly indicates suppressed UPS activity"
f("P03", "C5", "T21", "down", "단백질(웨스턴)", q, 5)
f("P03", "C5", "T22", "down", "단백질(웨스턴)", q, 5)
f("P03", "C5", "T69", "ns", "CCK-8", "did not significantly reduce cell viability compared with the untreated control", 4)
f("P03", "C6", "T66", "up", "행동(영상 분석)", "the active time and total swimming distance were markedly increased in the PAE-treatment groups compared with the DEXA group", 5)
f("P03", "C6", "T68", "ns", "생존율·체장·심박", "PAE did not cause cardiotoxicity or developmental abnormalities in zebrafish", 5)

# ---- P04 (MCE) — PDF 쪽 기준 ----
f("P04", "C7", "T67", "up", "H&E 형태 지수(근관 길이)", "MCE treatment increased the index value in a concentration-dependent manner", 6)
f("P04", "C7", "T69", "ns", "세포 생존율", "does not induce significant inhibition of cell viability under the experimental conditions", 6)
f("P04", "C7", "T92", "down", "단백질(웨스턴)", "whereas MCE treatment reduced its expression by 13.4%", 7)
f("P04", "C7", "T91", "down", "단백질(웨스턴)", "whereas MCE treatment reduced its expression by 21.1%", 7)
f("P04", "C7", "T31", "up", "단백질(웨스턴), 100 μg/mL에서만", "increased MyoD expression by 1.6% relative to the N.T. group", 7)
f("P04", "C7", "T32", "up", "단백질(웨스턴), 100 μg/mL에서만 대조 초과", "MCE treatment increased myogenin expression", 7)
f("P04", "C7", "T93", "up", "단백질(웨스턴), 부분 회복", "MCE treatment partially restored this decrease", 7)
f("P04", "C7", "T22", "mix", "단백질(웨스턴), 50 μg/mL 증가·100 μg/mL 감소", "MAFbX expression decreased by 8.6% in the MCE 100", 7)
