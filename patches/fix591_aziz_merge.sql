-- fix591 (30.11, эгаси): «Азиз (Бегзод Сабб)» (F1) тарихи ва аванси «Aziz» (P17, 95 863 33 36) га ўтказилди, F1 ўчиришга белгиланди.
-- Бир марта: F1 аллақачон белгиланган бўлса, ҳеч нарса қилмайди.
-- 1) аванс: F1 нинг 1С қолдиғи (debt1c, минус — аванс) P17 га қўшилади
UPDATE erp_clients SET debt1c = ROUND(COALESCE(debt1c,0) + (SELECT COALESCE(debt1c,0) FROM erp_clients WHERE ext='F1'), 2)
 WHERE ext='P17' AND EXISTS(SELECT 1 FROM erp_clients WHERE ext='F1' AND deleted=0);
-- 2) тарих: накладнойлар ва тўлов қаторлари
UPDATE erp_docs SET client='P17' WHERE client='F1' AND EXISTS(SELECT 1 FROM erp_clients WHERE ext='F1' AND deleted=0);
UPDATE erp_lines SET client='P17' WHERE client='F1' AND EXISTS(SELECT 1 FROM erp_clients WHERE ext='F1' AND deleted=0);
INSERT INTO erp_log(at, user, doc_id, action, detail)
 SELECT datetime('now','localtime'), 'тизим', NULL, 'client_merge', 'F1 «Азиз (Бегзод Сабб)» -> P17 «Aziz»: тарих ва аванс $' || printf('%.2f', -COALESCE(debt1c,0)) || ' ўтказилди'
 FROM erp_clients WHERE ext='F1' AND deleted=0;
-- 3) F1: қолдиқ 0, ўчиришга белгиланди (src='pf' — 1С синхронизацияси қайта тикламайди)
UPDATE erp_clients SET debt1c=0, deleted=1, src='pf' WHERE ext='F1' AND deleted=0;
