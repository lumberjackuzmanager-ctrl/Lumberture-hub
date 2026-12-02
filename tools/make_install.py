# -*- coding: utf-8 -*-
"""Бошқа цех учун ўрнатиш пакети (эгаси, 30.11): товарлар/каталог қолади; мижозлар, ходимлар, KPI, ҳужжатлар, касса — бўш.

    python tools/make_install.py <манба rent.db> <чиқиш папкаси>

Манба база ўзгармайди (sqlite backup билан нусха олинади). Натижа: <чиқиш>/data/rent.db (тозаланган) ва hisobot.txt.
Пароль, токен, Telegram сессияси, 1С йўли, IP рўйхатлари ва Lumberture реквизитлари ўтмайди. Кириш: admin / admin123
(биринчи киришда платформа паролни алмаштиришни талаб қилади — weak_pw=1).
"""
import json, os, re, sqlite3, sys

from werkzeug.security import generate_password_hash

# сақланадиган жадваллар (товар, каталог ва умумий созламалар); қолганлари тўлиқ бўшатилади
KEEP = {"cat_decor", "cat_decor_pair", "cat_items", "cat_nodes", "cat_norms", "cat_wh", "erp_goods", "eman_goods", "eman_nodes",
        "eman_kv", "ks_goods", "ks_nodes", "ks_kv", "fx_rates", "erp_accounts", "erp_methods", "erp_fees", "charge_types", "tariffs",
        "roles", "k_items", "basis_names", "edge_codes", "users", "settings"}
# созламалар: фақат шу қоидаларга мос калитлар қолади (нархлар, ставкалар, хабар шаблонлари, кўриниш, миграция белгилари)
SET_KEEP = re.compile(r"^(basis_(hdf_m2|pct|pris_pct|rate_hdf|rate_main|sheet_m2)|kroy_(m2_hdf|m2_main|rate_hdf|rate_main)|"
                      r"raspil_(hdf_cheap|kusok_m2|m45_rate|sheet_cheap|sheet_price|shift_hours)|pris_(mult|pct|rate)|"
                      r"(oval|utol|kromka)_rate|rover_pct|rover_self_pct|fx_(every|hour|until)|msg_[a-z]+_(ru|uz)|edit_lock_days|client_grace_days|"
                      r"client_min_usd|reminder_min_usd|kassa_day_hours|kassa_norm_days|kassa_rent|remind_(clients|tenants)|"
                      r"cat_(ver|built|mirror|switch|px)|c1_cutover|erp_test_mode|ui_(accent|accent_custom|density|ff|font|header|radius|"
                      r"skin|theme|title|ver|zebra)|mig_currency_v2|docs_sign_v2|credit_init|c1_seen_init|stock_neg_done|"
                      r"online_roles|pickup_roles|raspil_bot_cmds|links_seeded|lg_seeded|lg_routes_v2|ready_on|ready_delay_min|"
                      r"tgu_(daily_cap|delay_max|delay_min|expire_days|hour_from|hour_to))$")
SET_FORCE = {
    "ip_allow": "127.0.0.1\n::1", "ip_admin_allow": "127.0.0.1\n::1",          # аввал фақат шу компьютердан; тармоқ — Безопасность'да
    "eman_auto": "0", "ks_auto": "0",            # Telegram аккаунти уланмаган; уланса ҳам каталог 1С'сиз қайта қурилиб бузилмасин
    "tgu_enabled": "0", "bot_enabled": "0", "ui_logo": "", "kassa_rent": "0",
    "ui_title": "Мебельный цех", "client_company_name": "",      # ном ва реквизитлар — цех ўзиники («Внешний вид», «Документы → Бланк»)
    "blank_cfg": json.dumps(dict(name="", tagline="", phone="", phone2="", site="", tg="", address="", legal="", requisites="",
                                 signer_title="", signer_name="", city="", signer_name_ru=""), ensure_ascii=False),
}
# касса ҳисоблари: умумий «Нақд касса» ва «Банк ҳисоби» қолади (Lumberture карталари ва «Инвестиция» — йўқ)
ACC_KEEP_KIND = ("cash", "bank")


def clean(src, out_dir):
    os.makedirs(os.path.join(out_dir, "data"), exist_ok=True)
    dst = os.path.join(out_dir, "data", "rent.db")
    if os.path.exists(dst):
        os.remove(dst)
    s = sqlite3.connect(src)
    d = sqlite3.connect(dst)
    s.backup(d)
    s.close()
    d.row_factory = sqlite3.Row
    rep = []
    tabs = [r[0] for r in d.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")]
    for t in tabs:
        if t not in KEEP:
            n = d.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0]
            d.execute(f'DELETE FROM "{t}"')
            if n:
                rep.append(f"бўшатилди {t}: {n}")
    try:
        d.execute("DELETE FROM sqlite_sequence WHERE name NOT IN (%s)" % ",".join("?" * len(KEEP)), sorted(KEEP))
    except sqlite3.Error:
        pass
    # товарлар: эски 1С товарлари (src='1c') — йўқ; кирим нархлари (Lumberture'нинг таннархи) — тозаланади
    n = d.execute("DELETE FROM erp_goods WHERE COALESCE(src,'1c')='1c'").rowcount
    rep.append(f"1С товарлари олиб ташланди: {n}")
    gcols = {r[1] for r in d.execute("PRAGMA table_info(erp_goods)")}
    for col in ("price_in", "price_last", "cstock", "cstock_at"):
        if col in gcols:
            d.execute(f"UPDATE erp_goods SET {col}=NULL")
    icols = {r[1] for r in d.execute("PRAGMA table_info(cat_items)")}
    if "c1_src" in icols:
        d.execute("UPDATE cat_items SET c1_src=NULL")
    # фойдаланувчилар: фақат admin, пароль admin123 (биринчи киришда алмаштирилади)
    d.execute("DELETE FROM users WHERE username<>'admin'")
    if not d.execute("SELECT 1 FROM users WHERE username='admin'").fetchone():
        d.execute("INSERT INTO users(username, password_hash, full_name, role, active) VALUES('admin','', 'Администратор','admin',1)")
    d.execute("UPDATE users SET password_hash=?, full_name='Администратор', role='admin', active=1, weak_pw=1, ui_lang=NULL WHERE username='admin'",
              (generate_password_hash("admin123"),))
    # созламалар
    keys = [r[0] for r in d.execute("SELECT key FROM settings")]
    drop = [k for k in keys if not SET_KEEP.match(k)]
    d.executemany("DELETE FROM settings WHERE key=?", [(k,) for k in drop])
    for k, v in SET_FORCE.items():
        d.execute("INSERT INTO settings(key, value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value", (k, v))
    rep.append(f"созламалар: қолди {len(keys) - len(drop)}, олиб ташланди {len(drop)}")
    # касса ҳисоблари ва тўлов усуллари
    keep_acc = [r[0] for r in d.execute("SELECT id FROM erp_accounts WHERE kind IN (%s)" % ",".join("?" * len(ACC_KEEP_KIND)), ACC_KEEP_KIND)]
    if keep_acc:
        q = ",".join("?" * len(keep_acc))
        d.execute(f"DELETE FROM erp_accounts WHERE id NOT IN ({q})", keep_acc)
        d.execute("UPDATE erp_accounts SET c1_ext='', note=''")
        mcols = [r[1] for r in d.execute("PRAGMA table_info(erp_methods)")]
        acc_col = next((c for c in mcols if c not in ("id", "name", "active", "sort")), None)
        if acc_col:
            d.execute(f"DELETE FROM erp_methods WHERE {acc_col} NOT IN ({q})", keep_acc)
        d.execute("DELETE FROM erp_fees WHERE method_id NOT IN (SELECT id FROM erp_methods)")
    rep.append("ҳисоблар: " + ", ".join(r[0] for r in d.execute("SELECT name FROM erp_accounts ORDER BY sort")))
    rep.append("тўлов усуллари: " + ", ".join(r[0] for r in d.execute("SELECT name FROM erp_methods ORDER BY sort")))
    # каталог манбалари: юклагичлар тўхтаган ҳолатда
    for t in ("eman_kv", "ks_kv"):
        d.execute(f"UPDATE {t} SET value='' WHERE key IN ('err','msg','resume_at','stop')")
        d.execute(f"UPDATE {t} SET value='done' WHERE key='state' AND value NOT IN ('done','')")
    d.commit()
    for t in sorted(KEEP):
        try:
            rep.append(f"қолди {t}: {d.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0]}")
        except sqlite3.Error:
            pass
    d.execute("VACUUM")
    d.close()
    with open(os.path.join(out_dir, "hisobot.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(rep) + "\n")
    return rep


if __name__ == "__main__":
    print("\n".join(clean(sys.argv[1], sys.argv[2])))
