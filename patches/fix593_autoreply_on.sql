-- fix593 (01.12, эгаси «Бошла»): хабарнома аккаунтига автожавоб ёқилди (ўзбекча ва русча матн — эгаси тасдиқлади)
INSERT INTO settings(key, value) VALUES('autoreply_text', 'Assalomu alaykum! Bu Lumberture xabarnoma raqami, bu yerga yozilgan xabarlar o''qilmaydi.
Savol, shikoyat va takliflar uchun:
Bazis (loyiha): +998 33 409-60-70
Raskroy: +998 33 709-60-70
Sex rahbari: +998 77 002-23-12
Hisobot (akt sverki) olish uchun «hisobot» deb yozing.

Здравствуйте! Это номер уведомлений Lumberture, сообщения здесь не читаются.
По вопросам, жалобам и предложениям:
Базис (проект): +998 33 409-60-70
Раскрой: +998 33 709-60-70
Руководитель цеха: +998 77 002-23-12
Чтобы получить отчёт (акт сверки), напишите «отчёт».') ON CONFLICT(key) DO UPDATE SET value=excluded.value;
INSERT INTO settings(key, value) VALUES('autoreply_hours', '12') ON CONFLICT(key) DO UPDATE SET value=excluded.value;
INSERT INTO settings(key, value) VALUES('autoreply_on', '1') ON CONFLICT(key) DO UPDATE SET value=excluded.value;
