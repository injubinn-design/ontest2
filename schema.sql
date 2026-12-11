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
