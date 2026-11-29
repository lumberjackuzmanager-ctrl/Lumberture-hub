-- fix582: «Акрил Кастамону» ичидаги эски 1С папкалари (Кастамону 2800*1220*10/16/18мм) яширилади — эгаси: «керак эмас».
-- 29 товарнинг ҳеч бирида омбор қолдиғи йўқ (29.11 текширилди) — ўтказиладиган нарса йўқ. manual=1 — каталог қайта қурилганда қайтмайди.
UPDATE cat_items SET deleted=1, manual=1 WHERE deleted=0 AND node IN (SELECT id FROM cat_nodes WHERE skey IN ('c1g:2NP','c1g:28W','c1g:28V'));
UPDATE cat_nodes SET deleted=1, manual=1 WHERE skey IN ('c1g:2NP','c1g:28W','c1g:28V');
