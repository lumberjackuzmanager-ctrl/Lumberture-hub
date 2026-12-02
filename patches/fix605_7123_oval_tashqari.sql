-- fix605 (02.12, эгаси): 1) №7123 — қоғозда сони аниқ эмас, платформадаги накладной бўйича: распил 1 лист (19.11, ўша пайтда аррада Жасур ака).
INSERT INTO raspil_job(at, day, crew_id, op_id, helper_id, text, photo, iddoc, doc_no, client, sheets, m45, detail, status, info, mats, sh_main, sh_hdf, sh_extra, machine, items, pr_pcs, pr_sum)
 SELECT '2026-11-19 16:50:00','2026-11-19',NULL,4,NULL,'Распил ЛДСП/ЛМДФ — 1 (қоғоз, платформа накладнойи бўйича)','','pf:16482','7123','',1,0,'','ok','fix605 қоғоз (платформа бўйича)','',1,0,0,'arra','{}',0,0
 WHERE NOT EXISTS(SELECT 1 FROM raspil_job WHERE doc_no='7123' AND machine='arra' AND status='ok');
-- 2) 25 та овал — цех ташқарисида қилдирилган, ишчиларга ёзилмайди (тахминий ёзилгани бекор).
UPDATE raspil_job SET status='cancelled', info=info||' · fix605: ташқарида қилдирилган'
 WHERE machine='oval' AND status='ok' AND info LIKE 'fix599 ботга киритилмаган%' AND doc_no IN
 ('6757','6770','6773','6777','6781','6804','6805','6826','6854','6891','6892','6923','6933','6981','6990','6991','7028','7077','7267','7331','7345','7346','7347','7426','7447');
-- 3) KPI катаклари
DELETE FROM k_kpi WHERE ym='2026-11' AND day=2 AND col_id=58;
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',3,58,6.0);
DELETE FROM k_kpi WHERE ym='2026-11' AND day=4 AND col_id=58;
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',5,58,9.3);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',7,58,9.5);
DELETE FROM k_kpi WHERE ym='2026-11' AND day=9 AND col_id=58;
DELETE FROM k_kpi WHERE ym='2026-11' AND day=10 AND col_id=58;
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',12,58,6.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',13,58,3.3);
DELETE FROM k_kpi WHERE ym='2026-11' AND day=16 AND col_id=58;
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',18,58,8.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',19,1,71.2);
DELETE FROM k_kpi WHERE ym='2026-11' AND day=24 AND col_id=58;
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',26,58,12.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',27,58,9.3);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',29,58,13.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',30,58,28.0);
INSERT INTO erp_log(at, user, doc_id, action, detail) VALUES(datetime('now','localtime'),'тизим',NULL,'kpi_fix','fix605: №7123 распил 1 лист (Жасур ака); 25 та овал — ташқарида, ишчиларга ёзилмайди');
