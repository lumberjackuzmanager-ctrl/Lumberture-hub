"""Кастамону (30.11, эгаси): KS Group ботида нархи йўқ товар — нархи сотувда накладнойга ёзилади ва сақланиб қолади
(кейинги накладнойда шу нарх). Ботда нархи бор товар — бот нархи (накладнойдаги нарх уни ўзгартирмайди). Приход ва возврат — нарх сақланмайди."""
import os, sys, tempfile, re, datetime
os.environ["RENT_DB"] = os.path.join(tempfile.mkdtemp(), "t.db"); os.environ["RENT_UI_LANG"] = "src"
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import app as A, erp, catalog as C, c1

c1.journal = lambda: {}
c1.table = lambda name: []
c1.clients = lambda: {}
c1.goods = lambda: {}
erp.stock_now = lambda: {}
A.app.testing = True
c = A.app.test_client()
def tok():
    with c.session_transaction() as s: s["csrf"] = "t"
tok(); c.post("/login", data={"username": "admin", "password": "admin123", "csrf": "t"})
today = datetime.date.today().isoformat()
with A.app.app_context():
    con = A.db()
    A.set_settings(erp_test_mode="0", credit_init="1")
    con.execute("INSERT INTO cat_nodes(id,parent,name,wh,svc,skey,deleted,manual) VALUES(10,0,'ЛМДФ',1,0,'e:lm',0,0)")
    con.execute("INSERT INTO cat_nodes(id,parent,name,wh,svc,skey,deleted,manual) VALUES(11,10,'Кастамону ЛМДФ',NULL,0,'ks:lmdf',0,0)")
    for iid, nm, pe, sk in ((201, "МДФ ЛАМ (FM) 18X2070X2800 ОС БМ", None, "ks:5027568"), (202, "МДФ ЛАМ (FM) 16X2070X2800 ОС БМ", 723000, "ks:5027566"),
                            (203, "ЛМДФ Эман Белый 16мм", None, "e:x1")):
        con.execute("INSERT INTO cat_items(id,node,name,lc,unit,cur,price,price_eman,svc,kind,skey,deleted,manual,src_manual) "
                    "VALUES(?,11,?,?,'шт',1,NULL,?,0,'good',?,0,0,0)", (iid, nm, C.lc(nm), pe, sk))
    con.execute("INSERT INTO fx_rates(rate,source,rate_date,fetched_at,raw,is_demo) VALUES(12050,'bot',?,?,'',0)", (today, today + " 09:00:00"))
    C.mirror(con)
    con.execute("INSERT INTO erp_clients(ext,code,name,full,phones,parent,folder,deleted,lc,src,debt1c,lim,blocked) "
                "VALUES('C1','C1','Азиз мебель','','','0',0,0,' азиз мебель ','1c',0,100000,0)")
    con.commit()
    g = {r["ext"]: (r["cur"], r["price"]) for r in A.q("SELECT ext, cur, price FROM erp_goods WHERE ext IN ('ci201','ci202','ci203')")}
    assert g == {"ci201": (2, 0), "ci202": (2, 60), "ci203": (2, 0)}, g                 # нархсиз — $ да, 0; бот нархи 723 000 / 12 050


def sale(lines, act="draft"):
    tok()
    r = c.post("/erp/sale/new", data={"csrf": "t", "act": act, "client": "C1", "nal": "1", "date": today, "rate": "12050", "disc_lvl": "", "minus_ok": "1",
                                      "good": [x[0] for x in lines], "qty": [x[1] for x in lines], "price": [x[2] for x in lines], "lnote": [""] * len(lines)})
    assert r.status_code == 302, re.findall(r'class="flash[^>]*>([^<]*)', r.get_data(as_text=True))


def goods():
    with A.app.app_context():
        return {r["ext"]: r["price"] for r in A.q("SELECT ext, price FROM erp_goods WHERE ext IN ('ci201','ci202','ci203')")}


# 1) ботда нархсиз Кастамону товарига сотувда $66 — сақланди; ботда нархи борига $70 ёзилди — бот нархи ($60) қолди; Eman товарига — тегилмади
sale([("ci201", "2", "66"), ("ci202", "1", "70"), ("ci203", "1", "50")])
assert goods() == {"ci201": 66, "ci202": 60, "ci203": 0}, goods()
with A.app.app_context():
    assert A.q("SELECT price, cur FROM cat_items WHERE id=201", one=True)["price"] == 66
    C.mirror(A.db()); A.db().commit()                                                     # каталог янгиланганда ҳам сақланади
    assert A.q("SELECT price FROM erp_goods WHERE ext='ci201'", one=True)["price"] == 66
    assert A.q("SELECT COUNT(*) n FROM erp_log WHERE action='ks_price'", one=True)["n"] == 1
# 2) кейинги накладнойда шу нарх; бошқа нарх ёзилса — охиргиси
gl = c.get("/erp/api/goods?q=МДФ ЛАМ").get_json()
assert next(x for x in gl if x["ext"] == "ci201")["price"] == 66, gl
sale([("ci201", "1", "67.5")])
assert goods()["ci201"] == 67.5
# 3) ботда нарх пайдо бўлса — бот нархи устун
with A.app.app_context():
    A.db().execute("UPDATE cat_items SET price_eman=843500 WHERE id=201"); C.mirror(A.db()); A.db().commit()
assert goods()["ci201"] == 70, goods()
# накладнойлар рўйхатида тўлов тури (30.11, эгаси): нақд $ ва Click — қаторда кўринади
with A.app.app_context():
    _ck = A.q("SELECT id FROM erp_methods WHERE name='Click'", one=True)["id"]
tok()
r = c.post("/erp/sale/new", data={"csrf": "t", "act": "draft", "client": "C1", "nal": "1", "date": today, "rate": "12050", "disc_lvl": "", "minus_ok": "1",
                                  "good": ["ci202"], "qty": ["1"], "price": ["60"], "lnote": [""], "pay_usd": "20", "pm_method": [str(_ck)], "pm_amount": ["120500"], "pm_cur": ["uzs"]})
assert r.status_code == 302, re.findall(r'class="flash[^>]*>([^<]*)', r.get_data(as_text=True))
h = c.get("/erp?kind=sale").get_data(as_text=True)
m = re.findall(r'<td class="small pm">([^<]*)</td>', h)
assert "Нақд $, Click" in m and "Тўлов тури" in h, m
print("OK ks_price")
