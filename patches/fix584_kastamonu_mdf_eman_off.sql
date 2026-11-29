-- fix584: «МДФ шлифованная / Кастамону МДФ / Кастамону МДФ 2800*2070» — Eman'дан узилди (эгаси 29.11: «Eman керак эмас, KS Group
-- ботидан оласан; папка ичидагиларини ўзгартирма — накладной ёзилган бўлиши мумкин»). Папка ва 8 товар manual=1; нархи ҳозиргидек ($) қотирилади.
UPDATE cat_nodes SET manual=1 WHERE skey='e:35e8a6e3-114c-11eb-a9bb-505dac4282cb|Кастамону МДФ 2800*2070';
UPDATE cat_items SET manual=1, cur=2, price=COALESCE((SELECT g.price FROM erp_goods g WHERE g.ext='ci'||cat_items.id), price), price_eman=NULL
 WHERE deleted=0 AND skey LIKE 'e:35e8a6e3-114c-11eb-a9bb-505dac4282cb|Кастамону МДФ 2800*2070|%';
