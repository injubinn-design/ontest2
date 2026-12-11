# -*- coding: utf-8 -*-
"""ontest2 빌드: 인용문 원문 대조 → CSV·SQLite·ERD·graph.html·README 생성.
실행: <venv>/python -X utf8 build.py"""
import csv, json, re, sqlite3, datetime, pathlib, sys
import pymupdf
from data import *
for _x in T:
    _x['note'] = _x['note'].replace('P01','논문1').replace('P02','논문2').replace('P03','논문3').replace('P04','논문4')

HERE = pathlib.Path(__file__).parent
RAW = HERE.parent / "llm-wiki" / "raw"
TODAY = "2026-12-11"
PL = {"P01": "논문1", "P02": "논문2", "P03": "논문3", "P04": "논문4"}

# ---------- 1. 원문 대조 ----------
def norm_pages(pdf):
    d = pymupdf.open(next(RAW.glob(pdf)) if "*" in pdf else RAW / pdf)
    return [d[i].get_text().replace("­\n", "").replace("­", "") for i in range(d.page_count)]

pages = {pid: norm_pages(p["pdf"]) for pid, p in PAPERS.items()}
strip = lambda s: re.sub(r"\s+", "", s)
pages_s = {pid: [strip(x) for x in v] for pid, v in pages.items()}
fulltext = {pid: re.sub(r"\s+", " ", " ".join(v)) for pid, v in pages.items()}
full_s = {pid: "".join(v) for pid, v in pages_s.items()}

term = {x["id"]: x for x in T}
for i, x in enumerate(F, 1):
    x["id"] = f"F{i:03d}"
    q = strip(x["quote"])
    ps = pages_s[x["paper"]]
    if 1 <= x["page"] <= len(ps) and q in ps[x["page"] - 1]:
        x["verified"], x["note"] = 1, ""
    else:
        hit = [n + 1 for n, p in enumerate(ps) if q in p]
        x["verified"] = 0
        x["note"] = f"쪽 불일치: 실제 {hit}" if hit else "원문에서 찾지 못함"
    x["ext"] = next(c[2] for c in CONDITIONS if c[0] == x["cond"])
    x["sys"] = next(c[3] for c in CONDITIONS if c[0] == x["cond"])
bad = [x for x in F if not x["verified"]]
for x in bad:
    print("확인 필요:", x["id"], x["paper"], term[x["term"]]["ko"], x["note"], "|", x["quote"][:60])

# 변형 표기(시소러스) 원문 출현 확인
def attested(v):
    out = []
    for pid in PAPERS:
        if len(v) <= 5:
            ok = re.search(r"(?<![A-Za-z0-9])" + re.escape(v) + r"(?![A-Za-z0-9])", fulltext[pid]) is not None
        else:
            ok = v.lower() in fulltext[pid].lower() or strip(v).lower() in full_s[pid].lower()
        if ok:
            out.append(pid)
    return out
variant_rows = []
for x in T:
    for v in x["variants"]:
        a = attested(v)
        variant_rows.append((x["id"], v, "|".join(a) if a else "추정(원문에서 못 찾음)"))
unatt = [r for r in variant_rows if r[2].startswith("추정")]
print("변형 표기", len(variant_rows), "개 중 원문 미확인", len(unatt), [r[:2] for r in unatt])

# ---------- 2. CSV ----------
def wcsv(name, header, rows):
    with open(HERE / name, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh); w.writerow(header); w.writerows(rows)

DIR = {"up": "↑", "down": "↓", "ns": "＝", "mix": "↕"}
wcsv("발견.csv", ["발견ID", "문헌", "조건ID", "추출물", "시험계", "마커ID", "마커", "방향", "수준", "쪽", "원문대조", "근거(원문)", "비고"],
     [(x["id"], PL[x["paper"]], x["cond"], next(e[1] for e in EXTRACTS if e[0] == x["ext"]),
       next(s[1] for s in SYSTEMS if s[0] == x["sys"]), x["term"], term[x["term"]]["ko"],
       DIR[x["dir"]], x["level"], x["page"], "완료" if x["verified"] else "확인필요", x["quote"], x["note"]) for x in F])
children = {}
for x in T:
    if x["bt"]:
        children.setdefault(x["bt"], []).append(x["id"])
rtmap = {}
for a, b in RT:
    rtmap.setdefault(a, []).append(b); rtmap.setdefault(b, []).append(a)
vmap = {}
for tid, v, a in variant_rows:
    vmap.setdefault(tid, []).append((v, a))
def lab(i): return f"{term[i]['ko']}({i})"
wcsv("시소러스.csv", ["용어ID", "분류", "대표어(한)", "대표어(영)", "변형·동의어(원문 출현 문헌)", "상위어(BT)", "하위어(NT)", "관련어(RT)", "효과분류", "비고"],
     [(x["id"], x["kind"], x["ko"], x["en"], " | ".join(f"{v}[{a.replace('P01','논문1').replace('P02','논문2').replace('P03','논문3').replace('P04','논문4')}]" for v, a in vmap.get(x["id"], [])),
       lab(x["bt"]) if x["bt"] else "", " | ".join(lab(c) for c in children.get(x["id"], [])),
       " | ".join(lab(c) for c in sorted(rtmap.get(x["id"], []))), CATS[x["cat"]][0] if x["cat"] else "", x["note"]) for x in T])

# ---------- 3. SQLite (스키마가 실제로 동작하는지 검증) ----------
SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE paper (
  paper_id TEXT PRIMARY KEY, title TEXT NOT NULL, journal TEXT, year INTEGER, doi TEXT);
CREATE TABLE plant (
  plant_id TEXT PRIMARY KEY, sci_name TEXT NOT NULL, ko_name TEXT, note TEXT);
CREATE TABLE extract (
  extract_id TEXT PRIMARY KEY, abbr TEXT NOT NULL, name TEXT NOT NULL,
  plant_id TEXT NOT NULL REFERENCES plant(plant_id),
  solvent TEXT, temp_c REAL, hours REAL, yield_pct REAL, post_process TEXT,
  paper_id TEXT NOT NULL REFERENCES paper(paper_id), page INTEGER);
CREATE TABLE compound (
  compound_id TEXT PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE extract_compound (
  extract_id TEXT NOT NULL REFERENCES extract(extract_id),
  compound_id TEXT NOT NULL REFERENCES compound(compound_id),
  content REAL, unit TEXT, paper_id TEXT NOT NULL REFERENCES paper(paper_id), page INTEGER, quote TEXT,
  PRIMARY KEY (extract_id, compound_id));
CREATE TABLE test_system (
  system_id TEXT PRIMARY KEY, name TEXT NOT NULL, kind TEXT CHECK (kind IN ('cell','animal')), strain TEXT);
CREATE TABLE condition (
  condition_id TEXT PRIMARY KEY,
  paper_id TEXT NOT NULL REFERENCES paper(paper_id),
  extract_id TEXT NOT NULL REFERENCES extract(extract_id),
  system_id TEXT NOT NULL REFERENCES test_system(system_id),
  inducer TEXT, treatment TEXT, note TEXT);
CREATE TABLE term (
  term_id TEXT PRIMARY KEY, kind TEXT NOT NULL, ko TEXT NOT NULL, en TEXT,
  broader_id TEXT REFERENCES term(term_id), effect_cat TEXT, note TEXT);
CREATE TABLE term_variant (
  variant_id INTEGER PRIMARY KEY AUTOINCREMENT,
  term_id TEXT NOT NULL REFERENCES term(term_id), text TEXT NOT NULL, attested_in TEXT);
CREATE TABLE related_term (
  term_id TEXT NOT NULL REFERENCES term(term_id), related_id TEXT NOT NULL REFERENCES term(term_id),
  PRIMARY KEY (term_id, related_id));
CREATE TABLE finding (
  finding_id TEXT PRIMARY KEY,
  paper_id TEXT NOT NULL REFERENCES paper(paper_id),
  condition_id TEXT NOT NULL REFERENCES condition(condition_id),
  term_id TEXT NOT NULL REFERENCES term(term_id),
  direction TEXT NOT NULL CHECK (direction IN ('up','down','ns','mix')),
  level TEXT, page INTEGER NOT NULL, quote TEXT NOT NULL, verified INTEGER NOT NULL CHECK (verified IN (0,1)));
CREATE INDEX ix_finding_term ON finding(term_id);
CREATE INDEX ix_finding_cond ON finding(condition_id);
"""
(HERE / "schema.sql").write_text(SCHEMA.strip() + "\n", encoding="utf-8")
dbp = HERE / "온톨로지.sqlite"
dbp.unlink(missing_ok=True)
db = sqlite3.connect(dbp)
db.executescript(SCHEMA)
db.executemany("INSERT INTO paper VALUES (?,?,?,?,?)", [(k, v["title"], v["journal"], v["year"], v["doi"]) for k, v in PAPERS.items()])
db.executemany("INSERT INTO plant VALUES (?,?,?,?)", [(a, b, c, d) for a, b, c, d, _ in PLANTS])
db.executemany("INSERT INTO extract VALUES (?,?,?,?,?,?,?,?,?,?,?)", EXTRACTS)
db.executemany("INSERT INTO compound VALUES (?,?)", COMPOUNDS)
db.executemany("INSERT INTO extract_compound VALUES (?,?,?,?,?,?,?)", EXTRACT_COMPOUND)
db.executemany("INSERT INTO test_system VALUES (?,?,?,?)", SYSTEMS)
db.executemany("INSERT INTO condition VALUES (?,?,?,?,?,?,?)", CONDITIONS)
db.executemany("INSERT INTO term VALUES (?,?,?,?,?,?,?)", [(x["id"], x["kind"], x["ko"], x["en"], None, x["cat"], x["note"]) for x in T])
db.executemany("UPDATE term SET broader_id=? WHERE term_id=?", [(x["bt"], x["id"]) for x in T if x["bt"]])
db.executemany("INSERT INTO term_variant(term_id,text,attested_in) VALUES (?,?,?)", variant_rows)
db.executemany("INSERT INTO related_term VALUES (?,?)", RT)
db.executemany("INSERT INTO finding VALUES (?,?,?,?,?,?,?,?,?)", [(x["id"], x["paper"], x["cond"], x["term"], x["dir"], x["level"], x["page"], x["quote"], x["verified"]) for x in F])
db.commit()
fk = db.execute("PRAGMA foreign_key_check").fetchall()
print("외래키 위반:", fk)
from collections import defaultdict
tp = defaultdict(lambda: defaultdict(set))
for x in F: tp[x["term"]][x["paper"]].add(DIR[x["dir"]])
q_both = [(term[k]["ko"], ",".join(f"{PL[p]}{''.join(sorted(v))}" for p, v in sorted(d.items()))) for k, d in tp.items() if len(d) >= 2]
solo = {p: [term[k]["ko"] for k, d in tp.items() if list(d) == [p]] for p in PAPERS}
only1, only2 = [(n,) for n in solo["P01"]], [(n,) for n in solo["P02"]]
print("둘 이상 논문이 측정:", len(q_both), q_both)
for p in PAPERS: print(PL[p], "만:", solo[p])
db.close()

# ---------- 4. ERD (SVG) ----------
TABLES = {
 "paper": ["paper_id PK", "title", "journal", "year", "doi"],
 "plant": ["plant_id PK", "sci_name", "ko_name", "note"],
 "extract": ["extract_id PK", "abbr", "name", "plant_id FK", "solvent", "temp_c", "hours", "yield_pct", "post_process", "paper_id FK", "page"],
 "compound": ["compound_id PK", "name"],
 "extract_compound": ["extract_id PK,FK", "compound_id PK,FK", "content", "unit", "paper_id FK", "page", "quote"],
 "test_system": ["system_id PK", "name", "kind", "strain"],
 "condition": ["condition_id PK", "paper_id FK", "extract_id FK", "system_id FK", "inducer", "treatment", "note"],
 "term": ["term_id PK", "kind", "ko", "en", "broader_id FK", "effect_cat", "note"],
 "term_variant": ["variant_id PK", "term_id FK", "text", "attested_in"],
 "related_term": ["term_id PK,FK", "related_id PK,FK"],
 "finding": ["finding_id PK", "paper_id FK", "condition_id FK", "term_id FK", "direction", "level", "page", "quote", "verified"],
}
POS = {"plant": (30, 30), "extract": (330, 30), "compound": (650, 30), "extract_compound": (650, 130),
       "paper": (30, 330), "condition": (330, 330), "test_system": (650, 330), "finding": (330, 560),
       "term": (690, 470), "term_variant": (690, 700), "related_term": (990, 470)}
COLORS = {"paper": "#e0e7ff", "plant": "#dcfce7", "extract": "#dcfce7", "compound": "#dcfce7", "extract_compound": "#dcfce7",
          "test_system": "#fef3c7", "condition": "#fef3c7", "finding": "#fee2e2", "term": "#e0f2fe", "term_variant": "#e0f2fe", "related_term": "#e0f2fe"}
W, RH, HH = 250, 18, 26
def box(n):
    x, y = POS[n]; return x, y, W, HH + RH * len(TABLES[n])
def anchor(n, side, frac=0.5):
    x, y, w, h = box(n)
    return {"l": (x, y + h * frac), "r": (x + w, y + h * frac), "t": (x + w * frac, y), "b": (x + w * frac, y + h)}[side]
RELS = [  # (자식 표, 변, 비율, 부모 표, 변, 비율, 라벨)
 ("extract", "l", .2, "plant", "r", .5, "plant_id"), ("extract", "l", .8, "paper", "t", .5, "paper_id"),
 ("extract_compound", "l", .3, "extract", "r", .5, "extract_id"), ("extract_compound", "t", .5, "compound", "b", .5, "compound_id"),
 ("condition", "t", .5, "extract", "b", .5, "extract_id"), ("condition", "r", .3, "test_system", "l", .5, "system_id"),
 ("condition", "l", .4, "paper", "r", .4, "paper_id"),
 ("finding", "t", .5, "condition", "b", .5, "condition_id"), ("finding", "r", .3, "term", "l", .4, "term_id"),
 ("finding", "l", .3, "paper", "b", .5, "paper_id"),
 ("term_variant", "t", .5, "term", "b", .5, "term_id"), ("related_term", "l", .4, "term", "r", .4, "term_id / related_id"),
]
svg = []
svg.append('<defs><marker id="crow" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="12" markerHeight="12" orient="auto">'
           '<path d="M0 0 L11 6 L0 12 M11 0 L11 12" fill="none" stroke="#475569" stroke-width="1.3"/></marker></defs>')
for ch, cs, cf, pa, ps, pf, lb in RELS:
    x1, y1 = anchor(ch, cs, cf)
    x2, y2 = anchor(pa, ps, pf)
    if cs in "lr" and ps in "lr":
        mx = (x1 + x2) / 2
        path = f"M{x1:.0f},{y1:.0f} C{mx:.0f},{y1:.0f} {mx:.0f},{y2:.0f} {x2:.0f},{y2:.0f}"
    elif cs in "tb" and ps in "tb":
        my = (y1 + y2) / 2
        path = f"M{x1:.0f},{y1:.0f} C{x1:.0f},{my:.0f} {x2:.0f},{my:.0f} {x2:.0f},{y2:.0f}"
    elif cs in "lr":
        path = f"M{x1:.0f},{y1:.0f} C{(x1+x2)/2:.0f},{y1:.0f} {x2:.0f},{(y1+y2)/2:.0f} {x2:.0f},{y2:.0f}"
    else:
        path = f"M{x1:.0f},{y1:.0f} C{x1:.0f},{(y1+y2)/2:.0f} {(x1+x2)/2:.0f},{y2:.0f} {x2:.0f},{y2:.0f}"
    svg.append(f'<path d="{path}" fill="none" stroke="#475569" stroke-width="1.3" marker-start="url(#crow)"/>')
    svg.append(f'<text x="{(x1+x2)/2:.0f}" y="{(y1+y2)/2-5:.0f}" font-size="10" fill="#64748b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">{lb}</text>')
# term.broader_id 자기참조
tx, ty, tw, th = box("term")
svg.append(f'<path d="M{tx+tw},{ty+40} h26 v60 h-26" fill="none" stroke="#475569" stroke-width="1.3" marker-end="url(#crow)"/>')
svg.append(f'<text x="{tx+tw+30}" y="{ty+75}" font-size="10" fill="#64748b">broader_id (상위어)</text>')
for n, cols in TABLES.items():
    x, y, w, h = box(n)
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#fffdf8" stroke="#8a8579" stroke-width="1.4"/>')
    svg.append(f'<path d="M{x},{y+HH} V{y+6} a6,6 0 0 1 6,-6 H{x+w-6} a6,6 0 0 1 6,6 V{y+HH} Z" fill="{COLORS[n]}" stroke="#334155" stroke-width="1.4"/>')
    svg.append(f'<text x="{x+10}" y="{y+18}" font-size="13" font-weight="700" fill="#0f172a">{n}</text>')
    for i, c in enumerate(cols):
        name, _, keys = c.partition(" ")
        cy = y + HH + RH * i + 13
        svg.append(f'<text x="{x+10}" y="{cy}" font-size="11.5" fill="#0f172a">{name}</text>')
        if keys:
            svg.append(f'<text x="{x+w-8}" y="{cy}" font-size="10" text-anchor="end" fill="#b45309" font-weight="700">{keys}</text>')
legend = [("논문", "#e0e7ff"), ("재료(식물·추출물·성분)", "#dcfce7"), ("실험 조건(시험계·처리)", "#fef3c7"), ("발견(사실 1건 = 1행)", "#fee2e2"), ("시소러스(용어)", "#e0f2fe")]
lx = ""
for i, (nm, col) in enumerate(legend):
    lx += f'<rect x="{30+i*215}" y="880" width="14" height="14" rx="3" fill="{col}" stroke="#334155"/><text x="{50+i*215}" y="892" font-size="12" fill="#334155">{nm}</text>'
erd = f"""<!doctype html><html lang="ko"><meta charset="utf-8"><title>ERD — 식물 추출물·근위축 온톨로지</title>
<style>body{{margin:0;font-family:'Malgun Gothic',system-ui,sans-serif;color:#3b3a36;background:#fbf8f1}}
header{{padding:18px 28px;border-bottom:1px solid #e8e1d2}}h1{{margin:0;font-size:22px}}p{{margin:6px 0 0;color:#475569;font-size:14px}}
.w{{overflow:auto;padding:10px}}.note{{padding:0 28px 22px;color:#475569;font-size:13px;line-height:1.7}}code{{background:#f1f5f9;padding:1px 5px;border-radius:4px}}</style>
<header><h1>ERD — 논문 3편(논문1·2·3)에서 뽑은 근위축 온톨로지</h1>
<p>표 11개. <b>finding</b>(발견)이 중심이고, 모든 발견은 조건(<code>condition</code>)·용어(<code>term</code>)·논문(<code>paper</code>)에 연결됩니다. 생성 {TODAY}.</p></header>
<div class="w"><svg xmlns="http://www.w3.org/2000/svg" width="1290" height="910" viewBox="0 0 1290 910" font-family="Malgun Gothic, system-ui, sans-serif">
{''.join(svg)}{lx}</svg></div>
<div class="note"><b>읽는 법</b> — 선 끝의 갈래(까마귀발)가 '여러 개' 쪽입니다. 예: 논문 1편에 발견이 여러 건. <code>PK</code> 기본키, <code>FK</code> 외래키.<br>
<code>term</code>은 시소러스입니다. <code>broader_id</code>로 상위어(BT)를 잇고, 같은 뜻의 다른 표기는 <code>term_variant</code>, 관련어(RT)는 <code>related_term</code>에 둡니다.
논문마다 표기가 다른 분자(Akt/AKT, MuRF1/MuRF-1, p70S6K/S6K1)를 한 <code>term</code>으로 묶는 것이 이 구조의 핵심입니다.<br>
<code>finding.quote</code>는 원문 문장이고 <code>verified</code>=1은 PDF 해당 쪽에서 문장을 기계로 찾아 확인했다는 뜻입니다. 실제 DDL은 <code>schema.sql</code>, 데이터가 든 DB는 <code>온톨로지.sqlite</code>.</div></html>"""
(HERE / "erd.html").write_text(erd, encoding="utf-8")

# ---------- 5. graph.html (힘 기반 네트워크) ----------
cat_of = lambda tid: term[tid]["cat"] or "cmp"
sysname = {s_[0]: s_[1] for s_ in SYSTEMS}
EXT_T = {"E1": "T71", "E2": "T73", "E3": "T75", "E4": "T79"}; SYS_T = {"S1": "T82", "S2": "T83", "S3": "T84", "S4": "T85"}
CMP_T = {"CP1": "T74", "CP2": "T77", "CP3": "T86"}
TYPES = [("plant", "원료", "square", "#8da9dc", 1), ("extract", "추출물", "star", "#7b8fd4", 1), ("compound", "성분", "diamond", "#86cfc4", 1),
         ("system", "시험계", "circle", "#a6cdf0", 1), ("inducer", "유도제", "hex", "#f2a7a0", 1),
         ("mk_syn", "합성·분화", "tri", "#9db8ee", 1), ("mk_deg", "분해", "tri", "#f4bb8a", 1), ("mk_aox", "항산화·염증", "tri", "#a3d9aa", 1),
         ("mk_phe", "근육 표현형", "tri", "#cbb0ea", 1), ("group", "분류(넓은 말)", "circle", "#d3d0c8", 0), ("doc", "논문", "circle", "#b9b4a8", 0)]
def ntype(x):
    k = x["kind"]
    if k == "마커": return "mk_" + x["cat"]
    return {"성분": "compound", "원료": "plant", "추출물": "extract", "유도제": "inducer", "시험계": "system"}.get(k, "group")
nodes = []
for x in T:
    nodes.append(dict(id=x["id"], label=x["ko"], en=x["en"], type=ntype(x), variants=[v for v, _ in vmap.get(x["id"], [])], note=x["note"],
                      bt=x["bt"] or "", rt=sorted(rtmap.get(x["id"], [])), kind=x["kind"]))
for k, v in PAPERS.items():
    nodes.append(dict(id="D" + k[-1], label=PL[k], en=v["journal"], type="doc", variants=[], note=v["title"], bt="", rt=[], kind="문헌"))
edges = []
def edge(s_, t_, rel, kind, ev, dir_=""):
    edges.append(dict(id=f"L{len(edges)+1:03d}", s=s_, t=t_, rel=rel, kind=kind, dir=dir_, ev=ev))
RELNAME = {"up": "↑ 증가·회복", "down": "↓ 감소·억제", "ns": "＝ 변화 없음", "mix": "↕ 혼재(농도별 상이)"}
groups = {}
for x in F:
    groups.setdefault((EXT_T[x["ext"]], x["term"], x["dir"]), []).append(x)
for (e_, m_, d_), xs in groups.items():
    edge(e_, m_, RELNAME[d_], "find", [dict(paper=x["paper"], pl=PL[x["paper"]], model=sysname[x["sys"]], level=x["level"], quote=x["quote"], page=x["page"], ok=x["verified"], fid=x["id"]) for x in xs], d_)
for ec_ in EXTRACT_COMPOUND:
    qq = ec_[6]; assert strip(qq) in pages_s[ec_[4]][ec_[5] - 1], ("성분 인용 불일치", qq)
    lbl = f"함유 {ec_[2]:g} {ec_[3].split(' ')[0]}" if ec_[2] is not None else "함유(잠정 동정)"
    lvl = f"{ec_[2]:g} {ec_[3]}" if ec_[2] is not None else ec_[3]
    edge(EXT_T[ec_[0]], CMP_T[ec_[1]], lbl, "find", [dict(paper=ec_[4], pl=PL[ec_[4]], model="", level=lvl, quote=qq, page=ec_[5], ok=1, fid="")], "info")
for x in T:
    if not x["bt"]: continue
    if x["kind"] == "추출물": edge(x["id"], x["bt"], "원료는", "struct", [dict(text="추출 원료")])
    elif x["kind"] == "성분": pass
    else: edge(x["id"], x["bt"], "넓은 말", "bt", [])
seen = set()
for c in CONDITIONS:
    k1 = (EXT_T[c[2]], SYS_T[c[3]])
    if k1 not in seen:
        seen.add(k1); edge(k1[0], k1[1], "적용 대상", "struct", [dict(paper=c[1], pl=PL[c[1]], text=f"처리: {c[5]} · {c[6]}")])
    k2 = ("T80", SYS_T[c[3]])
    if k2 not in seen:
        seen.add(k2); edge("T80", k2[1], "위축 유도", "struct", [dict(paper=c[1], pl=PL[c[1]], text=f"{c[4]}")])
    else:
        next(e for e in edges if (e["s"], e["t"]) == k2)["ev"].append(dict(paper=c[1], pl=PL[c[1]], text=f"{c[4]}"))
for k, v in PAPERS.items():
    edge("D" + k[-1], EXT_T[v["extract"]], "연구함", "doc", [dict(paper=k, pl=PL[k], text=v["journal"])])
gdata = dict(date=TODAY, types=[dict(id=a, label=b, shape=c, color=d, on=bool(e)) for a, b, c, d, e in TYPES],
             papers=[dict(id=k, label=PL[k], short=v["short"], title=v["title"], journal=v["journal"]) for k, v in PAPERS.items()],
             nodes=nodes, edges=edges, nF=len(F) + len(EXTRACT_COMPOUND),
             src=" · ".join(f"{PL[k]} {v['journal'].split(' (')[0]}" for k, v in PAPERS.items()))
tpl = (HERE / "graph_template.html").read_text(encoding="utf-8")
(HERE / "graph.html").write_text(tpl.replace("/*__DATA__*/null", json.dumps(gdata, ensure_ascii=False)), encoding="utf-8")
print("graph nodes", len(nodes), "edges", len(edges))

# ---------- 6. 요약(README 용 숫자) ----------
stats = dict(nF=len(F) + len(EXTRACT_COMPOUND), nV=sum(x["verified"] for x in F) + len(EXTRACT_COMPOUND), nT=len(T), nVar=len(variant_rows), nUn=len(unatt),
             both=q_both, only1=[r[0] for r in only1], only2=[r[0] for r in only2], fk=len(fk), nbad=len(bad))
(HERE / "_stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in stats.items() if k not in ("both", "only1", "only2")}, ensure_ascii=False))

# ---------- 7. thesaurus.html ----------
import html as _h
def tree(tid, depth=0):
    x = term[tid]
    vs = " · ".join(f"{_h.escape(v)}<sup>{a.replace('P0','')}</sup>" for v, a in vmap.get(tid, []))
    rt = ", ".join(_h.escape(term[r]["ko"]) for r in sorted(rtmap.get(tid, [])))
    cat = f'<span class="c" style="background:{CATS[x["cat"]][1]}">{CATS[x["cat"]][0]}</span>' if x["cat"] else ""
    row = (f'<div class="t" style="margin-left:{depth*26}px"><div class="h"><b>{_h.escape(x["ko"])}</b> <span class="en">{_h.escape(x["en"])}</span> '
           f'<span class="k">{x["kind"]}</span>{cat} <span class="id">{tid}</span></div>')
    if vs: row += f'<div class="d">표기: {vs}</div>'
    if rt: row += f'<div class="d">관련어: {rt}</div>'
    if x["note"]: row += f'<div class="d n">{_h.escape(x["note"])}</div>'
    row += "</div>"
    return row + "".join(tree(c, depth + 1) for c in children.get(tid, []))
roots = [x["id"] for x in T if not x["bt"]]
order = {"질환": 0, "분류": 1, "경로": 1, "원료": 2, "유도제": 3, "시험계": 4, "개념": 5}
roots.sort(key=lambda i: (order.get(term[i]["kind"], 9), i))
th = f"""<!doctype html><html lang="ko"><meta charset="utf-8"><title>시소러스 — 식물 추출물·근위축</title>
<style>body{{margin:0;font-family:'Malgun Gothic',system-ui,sans-serif;color:#3b3a36;background:#fbf8f1}}header{{padding:18px 28px;border-bottom:1px solid #e8e1d2}}
h1{{margin:0;font-size:22px}}p{{margin:6px 0 0;color:#475569;font-size:14px}}main{{padding:14px 28px 40px;max-width:980px}}
.t{{padding:6px 0 4px;border-bottom:1px solid #efe9db}}.en{{color:#64748b;font-size:13px}}.k{{font-size:11px;border:1px solid #cbd5e1;border-radius:999px;padding:0 7px;color:#475569;margin-left:4px}}
.c{{font-size:11px;color:#4a4740;border-radius:999px;padding:1px 8px;margin-left:4px}}.id{{font-size:11px;color:#94a3b8;margin-left:6px}}
.d{{font-size:13px;color:#334155;margin-top:2px}}.n{{color:#64748b}}sup{{color:#2563eb;font-size:10px;margin-left:1px}}</style>
<header><h1>시소러스 — 같은 것을 부르는 여러 이름을 하나로</h1>
<p>용어 {len(T)}개 · 표기 변형 {len(variant_rows)}개. 들여쓰기는 상위어→하위어(BT/NT). 표기 뒤 작은 숫자는 그 표기가 원문에 나온 논문(1=논문1 부추, 2=논문2 금목서, 3=논문3 파디나)입니다. 생성 {TODAY}.</p></header>
<div style="padding:12px 28px 0"><input id="q" type="search" placeholder="이름 찾기 (대표어·영문·약어·표기 변형)" style="padding:8px 14px;border:1px solid #d1d5db;border-radius:8px;font:inherit;font-size:15px;width:360px"> <span id="n" style="color:#64748b;font-size:14px"></span></div>
<main>{''.join(tree(r) for r in roots)}</main>
<script>const rows=[...document.querySelectorAll('.t')];const q=document.getElementById('q');
q.oninput=()=>{{const s=q.value.trim().toLowerCase();let n=0;rows.forEach(r=>{{const ok=!s||r.textContent.toLowerCase().includes(s);r.style.display=ok?'':'none';n+=ok}});document.getElementById('n').textContent=s?n+'개 일치':''}}</script></html>"""
(HERE / "thesaurus.html").write_text(th, encoding="utf-8")
print("thesaurus.html", len(th))

# ---------- 8. list.html (목록 탭) ----------
rows = "".join(
    f'<tr data-p="{x["paper"]}" data-c="{cat_of(x["term"])}"><td>{x["id"]}</td><td>{PL[x["paper"]]}</td>'
    f'<td>{_h.escape(next(e[1] for e in EXTRACTS if e[0]==x["ext"]))}</td><td>{_h.escape(next(s[1] for s in SYSTEMS if s[0]==x["sys"]))}</td>'
    f'<td><b>{_h.escape(term[x["term"]]["ko"])}</b></td><td class="d">{DIR[x["dir"]]}</td><td>{_h.escape(x["level"])}</td><td>p.{x["page"]}</td>'
    f'<td class="q">{_h.escape(x["quote"])}</td></tr>' for x in F)
lh = f"""<!doctype html><html lang="ko"><meta charset="utf-8"><title>목록</title>
<style>body{{margin:0;font-family:'Malgun Gothic',system-ui,sans-serif;color:#3b3a36;background:#fbf8f1}}.top{{position:sticky;top:0;background:#fbf8f1;padding:12px 22px;border-bottom:1px solid #e8e1d2;display:flex;gap:10px;align-items:center;flex-wrap:wrap}}
input{{padding:7px 12px;border:1px solid #d1d5db;border-radius:8px;font:inherit;width:260px}}button{{border:1.5px solid #374151;background:#fff;border-radius:999px;padding:4px 13px;font:inherit;cursor:pointer}}button.off{{opacity:.35}}
table{{border-collapse:collapse;width:100%;font-size:13.5px}}th{{text-align:left;background:#f4efe3;padding:8px 10px;border-bottom:1px solid #e5e7eb;position:sticky;top:57px}}
td{{padding:7px 10px;border-bottom:1px solid #efe9db;vertical-align:top}}td.d{{font-size:18px;text-align:center}}td.q{{color:#475569;max-width:520px}}tr:hover{{background:#f6f1e5}}</style>
<div class="top"><input id="q" placeholder="마커·추출물·문장 검색"><span id="bp"></span><span id="n" style="color:#64748b;font-size:14px"></span></div>
<table><thead><tr><th>ID</th><th>논문</th><th>추출물</th><th>시험계</th><th>마커</th><th>방향</th><th>수준</th><th>쪽</th><th>근거(원문)</th></tr></thead><tbody>{rows}</tbody></table>
<script>
const on=new Set(['P01','P02','P03','P04']),tr=[...document.querySelectorAll('tbody tr')],q=document.getElementById('q');
function run(){{const s=q.value.trim().toLowerCase();let n=0;tr.forEach(r=>{{const ok=on.has(r.dataset.p)&&(!s||r.textContent.toLowerCase().includes(s));r.style.display=ok?'':'none';n+=ok}});document.getElementById('n').textContent=n+'건'}}
[['P01','논문1'],['P02','논문2'],['P03','논문3'],['P04','논문4']].forEach(([p,l])=>{{const b=document.createElement('button');b.textContent=l;b.onclick=()=>{{on.has(p)?on.delete(p):on.add(p);b.classList.toggle('off');run()}};document.getElementById('bp').appendChild(b)}});
q.oninput=run;run();</script></html>"""
(HERE / "list.html").write_text(lh, encoding="utf-8")
print("list.html", len(F), "rows")
