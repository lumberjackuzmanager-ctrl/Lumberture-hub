"""Бир марталик хабарлар (02.12, эгаси): «қарзни 15.12 гача ёпиш» — қарздорларга ўз суммаси билан, белгиланган кунларда;
«йил охири дам олиш» — ҳамма мижозга. Кампания давомида оддий эслатма кетмайди; бир кунда бир марта."""
import os, sys, json, tempfile
from datetime import date, datetime
os.environ["RENT_DB"] = os.path.join(tempfile.mkdtemp(), "t.db"); os.environ["RENT_UI_LANG"] = "src"
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import app as A, tguser


class FS:                                   # Telegram аккаунт заглушкаси — тармоққа чиқмайди
    def status(self, *a): return {"authorized": True, "me": {"id": 1, "name": "T", "username": "", "phone": "998900000001"}}
    def send(self, *a, **k): return {"ok": True, "user_id": 5, "status": "ok"}
    def send_chat(self, *a, **k): return {"ok": True}
    def call(self, *a, **k): return None


tguser.set_sender(FS())
A.app.testing = True
c = A.app.test_client()
def post(url, data):
    with c.session_transaction() as s: s["csrf"] = "t"
    return c.post(url, data=dict(data, csrf="t"))
post("/login", {"username": "admin", "password": "admin123"})
with A.app.app_context():
    A.set_settings(tgu_enabled="1", tgu_authorized="1", tgu_api_id="1", tgu_api_hash="h", sms_auto="1", sms_days="0,1,2,3,4,5,6",
                   sms_time="10:00", remind_clients="1", remind_tenants="0", client_min_usd="10", client_company_name="Lumberture")
    A.db().execute("INSERT INTO fx_rates(rate,source,rate_date,fetched_at,raw,is_demo) VALUES(12000,'t','2026-12-01','2026-12-01 09:00:00','',0)")
    A.db().commit()
for nm, ph, on in (("Қарздор", "+998 90 111 22 33", "on"), ("Тоза", "+998 90 222 33 44", "on"), ("Ўчирилган", "+998 90 333 44 55", ""),
                   ("Рақамсиз", "", "on")):
    d = {"name": nm, "phone": ph, "active": "on"}
    if on:
        d["sms_enabled"] = "on"
    post("/clients/new", d)
with A.app.app_context():
    ids = {r["name"]: r["id"] for r in A.q("SELECT id, name FROM clients")}
post(f"/clients/{ids['Қарздор']}/debt", {"amount": "1200", "currency": "USD", "doc_date": "2026-11-01", "kind": "materials"})
post(f"/clients/{ids['Ўчирилган']}/debt", {"amount": "500", "currency": "USD", "doc_date": "2026-11-01", "kind": "materials"})

DEBT = "Yil yopilişi munosabati bilan... {date} holatiga qarzdorligingiz: {amount}\nВаша задолженность на {date}: {amount}"
ALL = "Yil tugaşi munosabati bilan dam oliş kunlari...\nУважаемые клиенты! Цех работает до 28 декабря."
with A.app.app_context():
    A.set_settings(camp_json=json.dumps([dict(id="debt2026", kind="debt", dates=["2026-12-03", "2026-12-08", "2026-12-13"], text=DEBT),
                                         dict(id="rest2026", kind="all", dates=["2026-12-10", "2026-12-20", "2026-12-26"], text=ALL)],
                                        ensure_ascii=False))
    out = lambda: [(r["client_id"], r["kind"], r["text"]) for r in A.q("SELECT client_id, kind, text FROM tg_out ORDER BY id")]
    # соат 10:00 дан олдин — йўқ
    assert A.campaign_due(datetime(2026, 12, 3, 9, 59)) == []
    A.scheduler_tick(datetime(2026, 12, 3, 10, 0))
    o = out()
    assert len(o) == 1 and o[0][0] == ids["Қарздор"] and o[0][1] == "reminder", o           # фақат қарздор, эслатмаси ўчирилмаган
    assert "03.12.2026 holatiga qarzdorligingiz: $1 200" in o[0][2] and "Ваша задолженность на 03.12.2026: $1 200" in o[0][2], o[0][2]
    A.scheduler_tick(datetime(2026, 12, 3, 10, 5))
    assert len(out()) == 1                                                                  # бир кунда бир марта, оддий эслатма ҳам йўқ
    # кампания давомида (15.12 гача) оддий эслатма кетмайди
    assert A.run_client_reminders(date(2026, 12, 7)) == 0
    A.scheduler_tick(datetime(2026, 12, 7, 10, 0))
    assert len(out()) == 1
    # дам олиш хабари — ҳамма фаол мижозга (эслатмаси ўчирилган ва рақамсиз — йўқ)
    A.scheduler_tick(datetime(2026, 12, 10, 10, 0))
    o = out()[1:]
    assert sorted(x[0] for x in o) == sorted([ids["Қарздор"], ids["Тоза"]]) and all(x[1] == "manual" and x[2] == ALL for x in o), o
    A.scheduler_tick(datetime(2026, 12, 10, 11, 0))
    assert len(out()) == 3
    assert json.loads(A.get_setting("camp_done")) == {"debt2026": ["2026-12-03"], "rest2026": ["2026-12-10"]}
    # кампаниядан кейин оддий эслатма қайтади
    A.db().execute("UPDATE tg_out SET created_at='2026-12-10 10:00:00'"); A.db().commit()   # тест 14.12 да юрса — юқоридаги хабарлар «бугун кетган» бўлиб қолмасин
    assert A.camp_debt_until() == "2026-12-13" and A.run_client_reminders(date(2026, 12, 14)) == 1
print("OK campaign")

# ---- 16.12 (эгаси): кечаги эслатма бугун кетса — бугунги сумма ва сана билан; тўлаган мижозга — кетмайди; бугун бошқаси бўлса — кетмайди
import datetime as _dt
OLD = (datetime.now() - _dt.timedelta(days=2)).strftime("%Y-%m-%d 10:00:00")
class _S(FS):
    def send(self, *a, **k): return {"status": "sent"}
A.tgu_sender = lambda: _S()
with A.app.app_context():
    A.db().execute("DELETE FROM tg_out"); A.db().commit()
    q1 = ids["Қарздор"]
    A.db().execute("INSERT INTO tg_out(client_id,kind,phone,name,text,status,created_at) VALUES(?,'reminder','+998901112233','Қарздор',"
                   "'ЭСКИ: на 14.12 $4 018','pending',?)", (q1, OLD)); A.db().commit()
    A.set_settings(tgu_next_at="0", tgu_daily_cap="0")
    A.process_tg_one(datetime.now())
    r = A.q("SELECT * FROM tg_out", one=True)
    assert r["status"] == "sent" and "ЭСКИ" not in r["text"] and A.ddmm(date.today()) in r["text"] and "1 200" in r["text"], dict(r)
    # иккинчиси: бугун эслатма аллақачон кетган — эски навбатдагиси ташланади
    A.db().execute("INSERT INTO tg_out(client_id,kind,phone,name,text,status,created_at) VALUES(?,'reminder','+998901112233','Қарздор','ЭСКИ2','pending',?)", (q1, OLD))
    A.db().commit(); A.set_settings(tgu_next_at="0")
    A.process_tg_one(datetime.now())
    assert A.q("SELECT status FROM tg_out WHERE text='ЭСКИ2'", one=True)["status"] == "expired"
    # учинчиси: мижоз тўлаган (тоза) — ташланади
    A.db().execute("INSERT INTO tg_out(client_id,kind,phone,name,text,status,created_at) VALUES(?,'reminder','+998902223344','Тоза','ЭСКИ3','pending',?)", (ids["Тоза"], OLD))
    A.db().commit(); A.set_settings(tgu_next_at="0")
    A.process_tg_one(datetime.now())
    assert A.q("SELECT status FROM tg_out WHERE text='ЭСКИ3'", one=True)["status"] == "expired"
print("OK stale reminder refresh")
