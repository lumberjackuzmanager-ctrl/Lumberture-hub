-- fix597 (02.12, эгаси): ноябр распил KPI — қоғоз журнал бўйича тузатиш (raspil_job)
-- 11.11 тун: Жамшид ака + Улмас (ботда Огабек)
UPDATE raspil_job SET helper_id=3, info=info||' · fix597' WHERE day='2026-11-11' AND machine='arra' AND status='ok' AND at>='2026-11-11 14:45' AND helper_id=5;
-- 19.11: Жасур ака + Огабек бутун кун (ботда Улмас ёки ёлғиз)
UPDATE raspil_job SET helper_id=5, info=info||' · fix597' WHERE day='2026-11-19' AND machine='arra' AND status='ok' AND op_id=4 AND COALESCE(helper_id,0) IN (0,3);
-- 24.11 кундуз: Жасур ака + Машхурбек (шогирд — KPI йўқ; ботда Аброр)
UPDATE raspil_job SET helper_id=NULL, info=info||' · fix597' WHERE day='2026-11-24' AND machine='arra' AND status='ok' AND op_id=4 AND helper_id=32;
-- 24.11 тун: Жамшид ака + Огабек (ботда Аброр); 7297 — 23.11 тун (Жамшид ака + Аброр)
UPDATE raspil_job SET helper_id=5, info=info||' · fix597' WHERE day='2026-11-24' AND machine='arra' AND status='ok' AND op_id=20 AND helper_id=32 AND doc_no<>'7297';
-- 25.11 тун: Жамшид ака + Машхурбек (ботда Аброр)
UPDATE raspil_job SET helper_id=NULL, info=info||' · fix597' WHERE day='2026-11-25' AND machine='arra' AND status='ok' AND op_id=20 AND helper_id=32;
-- 7153: 10 лист 22.11 кундуз Жасур ака + Аброр (ботда 21.11 тун Жамшид ака)
UPDATE raspil_job SET day='2026-11-22', at='2026-11-22 13:00:00', op_id=4, helper_id=32, info=info||' · fix597' WHERE id=1748 AND doc_no='7153';
-- Жамшид ака Founder ўз листлари (лист ташқаридан, 2=1): 23.11 кун 45 (Жасур+Аброр), 23.11 тун 255 (Жамшид+Аброр, 7238 дан 30 таси шу ерда),
-- 24.11 кун 225 (Жасур+Машхурбек), 24.11 тун 150 (Жамшид+Огабек), 25.11 тун 34 (7305, оддий распил, Жамшид+Машхурбек)
UPDATE raspil_job SET op_id=4, helper_id=32, at='2026-11-23 15:00:00', sheets=22.5, sh_main=22.5, items='{"o1": 45.0}',
  text='Мижоз листи: ЛДСП Голый 2440*1220 — 45 та (қоғоз, 2=1)', info=info||' · fix597' WHERE id=1854 AND doc_no='7238';
INSERT INTO raspil_job(at, day, op_id, helper_id, text, iddoc, doc_no, client, sheets, sh_main, status, info, machine, items)
  SELECT '2026-11-23 20:22:31', '2026-11-23', 20, 32, 'Мижоз листи: ЛДСП Голый 2440*1220 — 30 та (қоғоз, 2=1)', iddoc, '7238', client, 15, 15, 'ok', 'fix597 қоғоз', 'arra', '{"o1": 30.0}'
  FROM raspil_job WHERE id=1854 AND NOT EXISTS(SELECT 1 FROM raspil_job WHERE info='fix597 қоғоз' AND doc_no='7238');
UPDATE raspil_job SET day='2026-11-23', at='2026-11-23 23:00:00', sheets=112.5, sh_main=112.5, items='{"o1": 225.0}',
  text='Мижоз листи (ташқаридан) — 225 та (қоғоз 23.11 тун, 2=1)', info=info||' · fix597' WHERE id=2161 AND doc_no='7297';
UPDATE raspil_job SET at='2026-11-24 17:50:00', sheets=112.5, sh_main=112.5, items='{"o1": 225.0}',
  text='Мижоз листи (ташқаридан) — 225 та (қоғоз 24.11 кун, 2=1)', info=info||' · fix597' WHERE id=2160 AND doc_no='7295';
UPDATE raspil_job SET sheets=75, sh_main=75, items='{"o1": 150.0}',
  text='Мижоз листи (ташқаридан) — 150 та (қоғоз 24.11 тун, 2=1)', info=info||' · fix597' WHERE id=2162 AND doc_no='7298';
UPDATE raspil_job SET status='dup', info=info||' · fix597: қоғозда 7238/7295/7297/7298 ичида' WHERE id=2163 AND doc_no='7299';
-- қоғозда 30.11, ботда 01.12 — 30.11 га
UPDATE raspil_job SET day='2026-11-30', at='2026-11-30 22:30:00', info=info||' · fix597' WHERE id IN (2322, 2326, 2372) AND day='2026-12-01';
-- қоғозда бор, ботда йўқ ишлар
INSERT INTO raspil_job(at, day, op_id, helper_id, text, doc_no, client, sheets, sh_main, sh_hdf, status, info, machine, items)
  SELECT v.at, substr(v.at,1,10), v.op, v.hp, v.txt, v.no, '', v.sh, v.m, v.h, 'ok', 'fix597 қоғоз', 'arra', '{}' FROM (
    SELECT '2026-11-25 21:00:00' at, 20 op, NULL hp, 'Распил ЛДСП — 34 та (қоғоз: голый подлон)' txt, '7305' no, 34.0 sh, 34.0 m, 0.0 h UNION ALL
    SELECT '2026-11-02 18:00:00', 4, 5, 'ХДФ — 3 та (қоғоз)', '6599', 1.5, 0, 1.5 UNION ALL
    SELECT '2026-11-03 18:30:00', 4, 5, 'ЛДСП — 5 та (қоғоз)', '6755', 5, 5, 0 UNION ALL
    SELECT '2026-11-06 12:00:00', 4, 5, 'ХДФ — 2 та (қоғоз)', '6755', 1, 0, 1 UNION ALL
    SELECT '2026-11-06 13:00:00', 4, 5, 'ЛМДФ — 1 та (қоғоз)', '6828', 1, 1, 0 UNION ALL
    SELECT '2026-11-06 17:00:00', 4, 5, 'ХДФ — 2 та (қоғоз)', '6779', 1, 0, 1 UNION ALL
    SELECT '2026-11-07 15:00:00', 4, 5, 'ЛДСП — 1 та (қоғоз)', '6875', 1, 1, 0 UNION ALL
    SELECT '2026-11-11 10:30:00', 20, 5, 'ХДФ — 1 та (қоғоз)', '6945', 0.5, 0, 0.5 UNION ALL
    SELECT '2026-11-11 11:00:00', 20, 5, 'ХДФ — 2 та (қоғоз)', '6870', 1, 0, 1 UNION ALL
    SELECT '2026-11-12 16:00:00', 4, 3, 'ХДФ — 1 та (қоғоз)', '6943', 0.5, 0, 0.5 UNION ALL
    SELECT '2026-11-13 14:00:00', 4, NULL, 'ХДФ — 3 та (қоғоз)', '6937', 1.5, 0, 1.5 UNION ALL
    SELECT '2026-11-16 18:00:00', 4, NULL, 'Лист ташқаридан — 5 та (қоғоз)', '7023', 5, 5, 0 UNION ALL
    SELECT '2026-11-25 20:30:00', 20, NULL, 'ЛМДФ — 2 та (қоғоз)', '7268', 2, 2, 0 UNION ALL
    SELECT '2026-11-26 21:00:00', 20, 32, 'Лист ташқаридан — 1 та (қоғоз)', '7320', 1, 1, 0 UNION ALL
    SELECT '2026-11-26 21:10:00', 20, 32, 'ХДФ — 3 та (қоғоз)', '6803', 1.5, 0, 1.5 UNION ALL
    SELECT '2026-11-26 13:30:00', 4, 32, 'ХДФ — 2 та (қоғоз)', '7133', 1, 0, 1 UNION ALL
    SELECT '2026-11-28 15:30:00', 4, 32, 'ЛДСП — 2 та (қоғоз)', '7361', 2, 2, 0
  ) v WHERE NOT EXISTS(SELECT 1 FROM raspil_job WHERE info='fix597 қоғоз' AND doc_no=v.no AND at=v.at);
-- KPI (распил) — янги смена қоидаси (арра: тунги бригада ботда рўйхатга олингандан ёки 9 соат) ва юқоридаги тузатишлар бўйича қайта ҳисобланган
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',2,1,24.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',2,2,30.19);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',2,37,24.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',2,38,30.19);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',3,1,63.5);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',3,37,63.5);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',4,1,69.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',4,2,36.9);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',4,37,69.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',4,38,36.9);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',6,1,45.878);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',6,37,45.878);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',7,1,32.5);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',7,37,32.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',10,37,34.6);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',10,38,39.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',11,3,71.1);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',11,9,47.6);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',11,10,25.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',11,37,23.5);
DELETE FROM k_kpi WHERE ym='2026-11' AND day=11 AND col_id=38;
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',12,1,44.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',12,9,44.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',12,10,6.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',13,1,24.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',13,2,21.491);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',14,3,1.5);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',14,4,36.5);
DELETE FROM k_kpi WHERE ym='2026-11' AND day=14 AND col_id=9;
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',14,10,36.5);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',16,1,32.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',18,3,2.098);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',18,4,81.2);
DELETE FROM k_kpi WHERE ym='2026-11' AND day=19 AND col_id=10;
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',19,37,70.2);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',19,38,27.5);
DELETE FROM k_kpi WHERE ym='2026-11' AND day=21 AND col_id=3;
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',21,4,60.5);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',21,39,50.0);
DELETE FROM k_kpi WHERE ym='2026-11' AND day=21 AND col_id=40;
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',22,1,48.5);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',22,39,48.5);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',23,1,56.0);
DELETE FROM k_kpi WHERE ym='2026-11' AND day=23 AND col_id=3;
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',23,4,135.5);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',23,39,56.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',23,40,135.5);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',24,1,133.5);
DELETE FROM k_kpi WHERE ym='2026-11' AND day=24 AND col_id=2;
DELETE FROM k_kpi WHERE ym='2026-11' AND day=24 AND col_id=3;
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',24,4,93.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',24,38,93.0);
DELETE FROM k_kpi WHERE ym='2026-11' AND day=24 AND col_id=39;
DELETE FROM k_kpi WHERE ym='2026-11' AND day=24 AND col_id=40;
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',25,1,28.8);
DELETE FROM k_kpi WHERE ym='2026-11' AND day=25 AND col_id=3;
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',25,4,71.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',25,39,28.8);
DELETE FROM k_kpi WHERE ym='2026-11' AND day=25 AND col_id=40;
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',26,1,24.0);
DELETE FROM k_kpi WHERE ym='2026-11' AND day=26 AND col_id=3;
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',26,4,73.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',26,39,24.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',26,40,46.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',27,3,59.896);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',27,4,11.5);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',28,1,39.06);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',28,39,39.06);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',30,2,53.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',30,40,53.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-12',1,1,50.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-12',1,39,50.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-12',1,40,11.0);
