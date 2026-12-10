-- fix615: эгаси (10.12) Карта ПСБ 0311 ва Карта ОФБ 1344 ни олиб ташлади — ҳисоблар ўчирилади (қолдиғи 0, касса кунидан йўқолади; тарих сақланади).
UPDATE erp_accounts SET active=0 WHERE id=2 AND name='Карта ПСБ 0311';
UPDATE erp_accounts SET active=0 WHERE id=3 AND name='Карта ОФБ 1344';
