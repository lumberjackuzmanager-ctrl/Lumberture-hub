-- fix586: Lumberture реквизитлари кодда эмас, созламада (платформа бошқа цехга ҳам ўрнатилади). Накладной манзили аввалгидек қолиши учун:
INSERT INTO settings(key,value) VALUES('nakl_address_ru','Ташкент, ул. Жомий, 5') ON CONFLICT(key) DO NOTHING;
INSERT INTO settings(key,value) VALUES('nakl_address_uz','Toshkent, Jomiy ko''chasi, 5') ON CONFLICT(key) DO NOTHING;
INSERT INTO settings(key,value) VALUES('client_company_name','Lumberture, +998 33 409-60-70') ON CONFLICT(key) DO NOTHING;
