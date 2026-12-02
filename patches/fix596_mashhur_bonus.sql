-- fix596 (02.12, эгаси): Машхурбек — шогирд, фақат фикса ойлик; ноябрда тунда ишлагани учун бонус 500 000 сўм (k_ws.extra)
UPDATE k_ws SET extra = 500000 WHERE ym='2026-11' AND worker_id=(SELECT id FROM k_workers WHERE name='Машхурбек') AND COALESCE(extra,0)=0;
