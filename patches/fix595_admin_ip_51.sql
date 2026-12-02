-- fix595 (02.12, эгаси «админга доступ очибер»): CEO компьютери 192.168.1.51 — админ саҳифалари рўйхатига қўшилди
UPDATE settings SET value = value || char(13,10) || '192.168.1.51'
 WHERE key='ip_admin_allow' AND instr(value || char(13,10), '192.168.1.51' || char(13,10)) = 0;
