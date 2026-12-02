-- fix600 (02.12, эгаси): ботга киритилмаган присадка — ботда ким турган бўлса шунга. №7032 (16.11) — 16.11 да присадкада ҳеч ким йўқ, кейинги смена 17.11 Улмас.
UPDATE raspil_job SET op_id=3, day='2026-11-17', at='2026-11-17 13:30:00', info='fix599 ботга киритилмаган · fix600: ботда присадкада Улмас'
 WHERE id=2554 AND doc_no='7032' AND machine='pris' AND op_id=18 AND info='fix599 ботга киритилмаган';
DELETE FROM k_kpi WHERE ym='2026-11' AND day=16 AND col_id=52;
DELETE FROM k_kpi WHERE ym='2026-11' AND day=16 AND col_id=53;
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',17,65,2427.0);
INSERT OR REPLACE INTO k_kpi(ym,day,col_id,qty) VALUES('2026-11',17,66,143000.0);
INSERT INTO erp_log(at, user, doc_id, action, detail) VALUES(datetime('now','localtime'),'тизим',NULL,'kpi_fix','fix600: №7032 присадкаси Улмасга (ботда присадкада турган)');
