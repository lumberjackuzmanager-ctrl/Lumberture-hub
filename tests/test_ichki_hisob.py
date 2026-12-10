"""Ишхона ҳисоблари (10.12, эгаси): шерик, карта/ҳисоб, Райгаз — мижоз қарзи жами ва қарздорлар сонига кирмайди.
Хабарномаси ўчирилган ҳақиқий мижоз (Сардор, Бахром — рақами бошқага ўтган) эса қарзда саналади ва «катта қарздорлар»да кўринади."""
import os, sys, tempfile
os.environ["RENT_DB"] = os.path.join(tempfile.mkdtemp(), "t.db"); os.environ["RENT_UI_LANG"] = "src"
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import app as A

A.app.testing = True
c = A.app.test_client()
def post(url, data):
    with c.session_transaction() as s: s["csrf"] = "t"
    return c.post(url, data=dict(data, csrf="t"))
post("/login", {"username": "admin", "password": "admin123"})
with A.app.app_context():
    con = A.db()
    con.execute("INSERT INTO fx_rates(rate,source,rate_date,fetched_at,raw,is_demo) VALUES(12000,'t','2026-12-01','2026-12-01 09:00:00','',0)")
    rows = [("Инвестиция", "EZ", "account", 0), ("Лочин SEO", "19", "partner", 0), ("Райгаз", "3F", "account", 0),
            ("Сардор", "1T", "client", 0), ("Мижоз 11-22", "Q1", "client", 1)]
    for nm, ext, kind, sms in rows:
        con.execute("INSERT INTO erp_clients(ext,code,name,folder,deleted,src,ckind) VALUES(?,?,?,0,0,'1c',?)", (ext, ext, nm, kind))
        cid = con.execute("INSERT INTO clients(name,phone,active,sms_enabled,is_demo,created_at,onec_code) VALUES(?,?,1,?,0,'2026-12-01',?)",
                          (nm, "", sms, "1c77:" + ext)).lastrowid
        amt = {"Инвестиция": 40000, "Лочин SEO": 9800, "Райгаз": 1900, "Сардор": 234.7, "Мижоз 11-22": 500}[nm]
        con.execute("INSERT INTO client_debts(client_id,doc_date,due_date,order_no,description,kind,amount,created_at,is_demo,currency,onec) "
                    "VALUES(?,?,?,?,?,?,?,?,0,'USD',1)", (cid, "2026-11-01", "2026-11-01", "1", "Накладная", "materials", amt, "2026-12-01"))
    con.commit()
    inner = A.internal_clients()
    names = {r["id"]: r["name"] for r in A.q("SELECT id, name FROM clients")}
    assert {names[i] for i in inner} == {"Инвестиция", "Лочин SEO", "Райгаз"}, inner

h = c.get("/").get_data(as_text=True)
# жами: фақат Сардор + Мижоз = 734.70 $; қарздорлар 2 та
assert "$734.70" in h.replace(" ", " ").replace(",", ""), "жами қарз нотўғри"
assert "Сардор" in h, "хабарномаси ўчирилган мижоз катта қарздорларда кўриниши керак"
assert "Инвестиция" not in h and "Лочин SEO" not in h
h2 = c.get("/clients").get_data(as_text=True)
assert "40 000" not in h2.split("Должник")[0] if "Должник" in h2 else True
print("ALL TESTS PASSED")
