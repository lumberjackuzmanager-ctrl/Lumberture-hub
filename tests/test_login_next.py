"""19.12 (эгаси): ҳисобот ҳаволаси ?days=353 сеанс тугаб, қайта киргандан кейин 45 кунлик бўлиб қолди — next параметрлари сақланади."""
import os,sys,tempfile
os.environ["RENT_DB"]=os.path.join(tempfile.mkdtemp(),"t.db")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import app as A
c=A.app.test_client()
r=c.get("/clients/1/report.pdf?days=353"); loc=r.headers["Location"]; print(loc)
from urllib.parse import urlsplit,parse_qs
nxt=parse_qs(urlsplit(loc).query)["next"][0]; assert nxt=="/clients/1/report.pdf?days=353", nxt
with c.session_transaction() as s: s["csrf"]="t"
r=c.post("/login?next="+__import__('urllib.parse').parse.quote(nxt,safe=''),data={"username":"admin","password":"admin123","csrf":"t"})
print(r.status_code, r.headers["Location"]); assert r.headers["Location"].endswith("/clients/1/report.pdf?days=353")
r=c.get("/clients"); print("plain ok")
print("LOGIN NEXT OK")
