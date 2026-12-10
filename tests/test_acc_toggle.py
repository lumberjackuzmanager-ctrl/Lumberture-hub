"""Ҳисобни ўчириш (10.12, эгаси: «карта 0311 ва 1344 ни олиб ташладим — касса кунидан учмади»):
ўчирилган, қолдиғи 0 ва шу куни ҳаракати йўқ ҳисоб касса кунидаги «Карта / банк / инвестиция»дан йўқолади;
қолдиғи ёки ҳаракати бўлса — кўринади (тарих бузилмайди). Ҳисоблар саҳифасида «Ўчириш/Ёқиш» тугмаси."""
import os, sys, tempfile
from datetime import date
os.environ["RENT_DB"] = os.path.join(tempfile.mkdtemp(), "t.db"); os.environ["RENT_UI_LANG"] = "src"
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import app as A, kassa as K

A.app.testing = True
c = A.app.test_client()
def post(url, data):
    with c.session_transaction() as s: s["csrf"] = "t"
    return c.post(url, data=dict(data, csrf="t"))
post("/login", {"username": "admin", "password": "admin123"})
c.get("/erp/accounts")
with A.app.app_context():
    accs = {r["name"]: r for r in A.q("SELECT * FROM erp_accounts")}
    psb, ofb = accs["Карта ПСБ 0311"]["id"], accs["Карта ОФБ 1344"]["id"]
    A.db().execute("INSERT INTO k_acc_open(acc_id,date,uzs,usd,set_by,set_at) VALUES(?,?,0,500,'t','t')", (ofb, "2026-10-01")); A.db().commit()
r = post("/erp/accounts", {"act": "acc_toggle", "acc_id": psb}); assert r.status_code == 302
post("/erp/accounts", {"act": "acc_toggle", "acc_id": ofb})
with A.app.app_context():
    names = [x["acc"]["name"] for x in K.day_accs(date(2026, 12, 10))]
    assert "Карта ПСБ 0311" not in names, names                     # ўчирилган, 0 — йўқолади
    assert "Карта ОФБ 1344" in names, names                         # ўчирилган, лекин $500 қолдиқ — кўринади
    assert "Карта АСАКА 05-76" in names
h = c.get("/erp/accounts").get_data(as_text=True)
assert h.count("acc_toggle") >= 4 and "Ёқиш" in h
post("/erp/accounts", {"act": "acc_toggle", "acc_id": psb})
with A.app.app_context():
    assert "Карта ПСБ 0311" in [x["acc"]["name"] for x in K.day_accs(date(2026, 12, 10))]
print("ALL TESTS PASSED")
