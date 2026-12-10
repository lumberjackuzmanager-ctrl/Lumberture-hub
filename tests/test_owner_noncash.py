"""Шериклар хабари (цех боти): нақд касса ўзгармайди, пастда «Нақдсиз тўловлар (карта / банкдан)» — ойлик ким учун (10.12, эгаси).
Ўрнатишда эски сақланган ҳолат (нақдсиз йўқ) учун ортиқча «Касса ўзгартирилди» хабари кетмайди; кейин нақдсиз қўшилса — кетади."""
import os, sys, json, tempfile
from datetime import date, datetime
os.environ["RENT_DB"] = os.path.join(tempfile.mkdtemp(), "t.db"); os.environ["RENT_UI_LANG"] = "src"
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import app as A, owner as O, botlang as BL

D = date(2026, 12, 8)
O_DAY = dict(filled=True, rate=12130, start=[26495000, 9650], inc=[8652000, 1376], out=[2482000, 1193],
             groups={"wage": [2017000, 0]}, end=[32665000, 9833], fact=[32450000, 9850], diff=0.72)
O.kassa_day = lambda d: dict(o=O_DAY, mc={}, upd="2026-12-08 20:05:00") if d == D else None
sent = []
O._send_all = lambda text: sent.append(text) or 1
O.owners = lambda: [{"bot_uid": 1}]
O.hour = lambda: (23, 59)

with A.app.app_context():
    con = A.db()
    for wid, nm in ((3, "Улмас"), (4, "Жасур ака")):
        con.execute("INSERT INTO k_workers(id,name,salary,cur,sort,active) VALUES(?,?,0,'UZS',0,1)", (wid, nm))
    con.commit()
    t0 = O.kassa_text(D)
    assert "Нақдсиз" not in t0, "нақдсиз йўқ кунда блок чиқмайди"
    old = O.fingerprint(D); old.pop("v")                      # 10.12 гача сақланган ҳолат
    A.set_settings(**{O._snap_key(D): json.dumps(old)})
    for wid, s in ((3, 9067000), (4, 7312000)):
        con.execute("INSERT INTO k_noncash(ym,day,acc_id,kind,ref_id,uzs,usd,note) VALUES('2026-12',8,5,'wage',?,?,0,'')", (wid, s))
    con.commit()
    t = O.kassa_text(D)
    assert t.startswith(t0), "нақд қисм ўзгармайди"
    assert "💳 Нақдсиз тўловлар (карта / банкдан)\n− Жами: 16 379 000 сўм\n   · ойлик/аванс: 16 379 000 сўм (Улмас 9 067 000, Жасур ака 7 312 000)" in t, t
    ru = BL.tr(t, "ru")
    assert "💳 Безнал (оплата с карты / банка)" in ru and "− Итого: 16 379 000 сум" in ru and "зарплата/аванс: 16 379 000 сум" in ru, ru
    # ўрнатишда эски ҳолат — хабар кетмайди
    O.tick(datetime(2026, 12, 10, 10, 0))
    assert not sent, sent
    # кейин янги нақдсиз тўлов қўшилса — хабар кетади ва нима ўзгаргани кўринади
    A.set_settings(**{O._snap_key(D): json.dumps(O.fingerprint(D))})
    con.execute("INSERT INTO k_noncash(ym,day,acc_id,kind,ref_id,uzs,usd,note) VALUES('2026-12',8,5,'exp',68,148000,0,'')"); con.commit()
    O.tick(datetime(2026, 12, 10, 10, 1))
    assert sent and "Нақдсиз · харажат: — → 148 000 сўм" in sent[-1] and "   · харажат: 148 000 сўм" in sent[-1], sent
print("ALL TESTS PASSED")
