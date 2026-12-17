"""17.12 (эгаси): Юрий 90 953-46-07 «Отчёт» деди — «рақамингиз топилмади». Рақами Telegram'да яширин, боғланиш (tg_user_id)
тозаланган эди; лекин шу одамга аввал мижоз номидан хабар юборганмиз (tg_out.out_peer) — ўша мижоз топилади ва қайта боғланади."""
import os, sys, tempfile
os.environ["RENT_DB"] = os.path.join(tempfile.mkdtemp(), "t.db"); os.environ["RENT_UI_LANG"] = "src"
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import app as A, report as R

with A.app.app_context():
    cid = A.db().execute("INSERT INTO clients(name,phone,company,notes,active,sms_enabled,tg_code,is_demo,created_at,onec_code) "
                         "VALUES('Юрий','+998 90 953 46 07','','',1,1,'y1',0,?,'1c77:2J')", (A.now(),)).lastrowid
    A.db().execute("INSERT INTO tg_out(client_id,kind,phone,name,text,status,created_at,sent_at,out_peer,chat) VALUES(?,'invoice','','Юрий','x','sent',?,?,'222333045','@YriyEdzaev')",
                   (cid, A.now(), A.now()))      # хабарлар карточкадаги username орқали кетган (чат майдони тўла)
    A.db().execute("INSERT INTO tg_out(client_id,kind,phone,name,text,status,created_at,out_peer,chat) VALUES(?,'invoice','','g','x','sent',?,'777','-100')",
                   (cid, A.now()))
    A.db().commit()
    c = R.find_client(dict(user=True, eid=222333045, phone="", title="Юрий", key="222333045"))
    assert c and c["id"] == cid, c
    assert A.q("SELECT tg_user_id FROM clients WHERE id=?", (cid,), one=True)["tg_user_id"] == 222333045
    assert R.find_client(dict(user=True, eid=999, phone="", title="Бегона", key="999")) is None
    A.db().execute("UPDATE clients SET tg_user_id=NULL, tg_chat='@YriyEdzaev' WHERE id=?", (cid,)); A.db().commit()
    c = R.find_client(dict(user=True, eid=55, phone="", username="yriyedzaev", title="Юрий", key="55"))   # username бўйича
    assert c and c["id"] == cid, c
print("REPORT PEER OK")
