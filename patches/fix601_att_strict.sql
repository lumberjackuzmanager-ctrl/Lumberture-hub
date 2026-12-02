-- fix601 (02.12, эгаси): декабрдан — ишчи ботда «✅ Ишга келдим»ни тасдиқламаса, у кун ишламаган ҳисобланади (табел ва KPI йўқ).
-- Ноябр ўзгармайди. 01–02.12 даги мавжуд белгилар — тасдиқланган (қоида ишчиларга ҳали айтилмаган эди).
INSERT OR REPLACE INTO settings(key,value) VALUES('att_strict_from','2026-12-01');
INSERT INTO erp_log(at, user, doc_id, action, detail) VALUES(datetime('now','localtime'),'тизим',NULL,'settings','fix601: att_strict_from=2026-12-01 («Ишга келдим» тасдиқланмаган кун — ишламаган)');
