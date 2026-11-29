-- fix579: Кастамону — нархсиз товарларнинг қолдиғини ҳам ёзиш учун бир марта қайта юклаш (Eman ҳозир ишламаяпти)
UPDATE ks_nodes SET done=0;
INSERT INTO ks_kv(key,value) VALUES('run', (SELECT CAST(value AS INTEGER)+1 FROM ks_kv WHERE key='run')) ON CONFLICT(key) DO UPDATE SET value=excluded.value;
INSERT INTO ks_kv(key,value) VALUES('state','tree') ON CONFLICT(key) DO UPDATE SET value=excluded.value;
INSERT INTO ks_kv(key,value) VALUES('msg','папкалар ўқилмоқда') ON CONFLICT(key) DO UPDATE SET value=excluded.value;
INSERT INTO ks_kv(key,value) VALUES('finished','') ON CONFLICT(key) DO UPDATE SET value=excluded.value;
INSERT INTO ks_kv(key,value) VALUES('err','') ON CONFLICT(key) DO UPDATE SET value=excluded.value;
INSERT INTO ks_kv(key,value) VALUES('started', datetime('now','localtime')) ON CONFLICT(key) DO UPDATE SET value=excluded.value;
