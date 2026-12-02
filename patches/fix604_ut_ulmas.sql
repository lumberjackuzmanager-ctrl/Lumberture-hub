-- fix604 (02.12, эгаси): кромка қоғозида «ут» деб белгиланган утолщенкани Улмас қилган — №6878, №6894, №7244, №7380 (тахминий ёзилгани) тўлиқ Улмасга, қоғоздаги кунга.
UPDATE raspil_job SET op_id=3, day=CASE doc_no WHEN '6878' THEN '2026-11-10' WHEN '6894' THEN '2026-11-09' WHEN '7244' THEN '2026-11-24' ELSE '2026-11-30' END,
 at=CASE doc_no WHEN '6878' THEN '2026-11-10 12:00:00' WHEN '6894' THEN '2026-11-09 12:00:00' WHEN '7244' THEN '2026-11-24 12:00:00' ELSE '2026-11-30 12:00:00' END,
 info='fix599 ботга киритилмаган · fix604: кромка қоғозида «ут» — Улмас'
 WHERE id IN (2520,2521,2524,2525,2570,2571,2586,2587) AND machine='utol' AND status='ok' AND info LIKE 'fix599 ботга киритилмаган%';
DELETE FROM k_kpi WHERE ym='2026-11' AND day=7 AND col_id=54;
DELETE FROM k_kpi WHERE ym='2026-11' AND day=7 AND col_id=63;
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',9,63,32.6);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',10,63,3.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',23,54,22.0);
DELETE FROM k_kpi WHERE ym='2026-11' AND day=23 AND col_id=63;
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',24,63,4.2);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',28,54,47.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',28,63,12.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',30,63,15.5);
INSERT INTO erp_log(at, user, doc_id, action, detail) VALUES(datetime('now','localtime'),'тизим',NULL,'kpi_fix','fix604: қоғозда «ут» — утолщенка Улмасга (6878, 6894, 7244, 7380)');
