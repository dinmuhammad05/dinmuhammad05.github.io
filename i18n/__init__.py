"""Tillar: o‘zbekcha (asosiy, sayt ildizida) + ru, en, tg (/ru/, /en/, /tg/).

localized(lang) — data.py mazmunini shu tilning tarjimasi (i18n/<lang>.py, CONTENT) bilan
birlashtiradi. Tarjima yo‘q yoki tuzilmasi o‘zbekchadan farq qilsa (masalan, data.py ga yangi
loyiha yoki ko‘nikma qo‘shilgan, tarjimaga hali qo‘shilmagan), o‘sha qism o‘zbekcha qoladi va
build vaqtida ogohlantirish chiqadi.
"""
import copy
import importlib

import data

LANGS = ("uz", "ru", "en", "tg")
DEFAULT = "uz"
WARNINGS = []

# Uzunligi tilga qarab farq qilishi mumkin bo‘lgan ro‘yxatlar.
_FREE = {"keywords"}

_KEYS = ("SITE", "SERVICES", "SUPPORT", "SKILL_LEVELS", "SKILLS", "FAQ", "PROJECTS", "POSTS", "RESUME")


def _warn(lang, what):
    WARNINGS.append(f"[{lang}] tarjima yo‘q yoki mos emas: {what} — o‘zbekchasi ishlatildi")


def _shape(x):
    """Ro‘yxat/kortejlarning tuzilmasi (uzunliklar), matnlarning o‘zisiz."""
    if isinstance(x, (list, tuple)):
        return [_shape(i) for i in x]
    return None


def _merge(lang, base, tr, keys, what):
    """base lug‘atiga tr dan keys ni ko‘chiradi; tuzilma bir xil bo‘lsagina."""
    for k in keys:
        if k not in base:
            continue
        if k not in tr:
            _warn(lang, f"{what}.{k}")
        elif k not in _FREE and _shape(base[k]) != _shape(tr[k]):
            _warn(lang, f"{what}.{k} (tuzilma)")
        else:
            base[k] = tr[k]


def label(lang, key):
    """Til menyusi uchun (lang_name, lang_short) — ogohlantirishsiz."""
    return importlib.import_module(f"i18n.{lang}").UI[key]


def ui(lang):
    base = importlib.import_module("i18n.uz").UI
    if lang == DEFAULT:
        return dict(base)
    tr = importlib.import_module(f"i18n.{lang}").UI
    out = dict(base)
    for k in base:
        if k in tr:
            out[k] = tr[k]
        else:
            _warn(lang, f"UI.{k}")
    return out


def localized(lang):
    d = {k: copy.deepcopy(getattr(data, k)) for k in _KEYS}
    if lang == DEFAULT:
        return d
    C = importlib.import_module(f"i18n.{lang}").CONTENT

    d["SITE"].update(C.get("site", {}))

    tr = C.get("services", [])
    for i, s in enumerate(d["SERVICES"]):
        _merge(lang, s, tr[i] if i < len(tr) else {}, ("title", "text", "items"), f"services[{i}]")
    _merge(lang, d["SUPPORT"], C.get("support", {}), ("title", "text", "items"), "support")

    if set(C.get("skill_levels", {})) == set(d["SKILL_LEVELS"]):
        d["SKILL_LEVELS"] = C["skill_levels"]
    else:
        _warn(lang, "skill_levels")

    tr = C.get("skills", [])
    for i, g in enumerate(d["SKILLS"]):
        t = tr[i] if i < len(tr) else {}
        _merge(lang, g, t, ("title", "text"), f"skills[{i}]")
        names = t.get("items", [])
        if len(names) == len(g["items"]):
            g["items"] = [(n, lvl) for n, (_, lvl) in zip(names, g["items"])]
        else:
            _warn(lang, f"skills[{i}].items")

    if _shape(C.get("faq")) == _shape(d["FAQ"]):
        d["FAQ"] = C["faq"]
    else:
        _warn(lang, "faq")

    for p in d["PROJECTS"]:
        _merge(lang, p, C.get("projects", {}).get(p["slug"], {}),
               ("tag", "title", "name", "role", "summary", "stack", "problem", "my_role",
                "features", "arch", "decisions", "numbers", "site_label", "visit_label"),
               f"projects.{p['slug']}")
    for p in d["POSTS"]:
        _merge(lang, p, C.get("posts", {}).get(p["slug"], {}),
               ("title", "excerpt", "cta", "stats", "body", "keywords"), f"posts.{p['slug']}")
    _merge(lang, d["RESUME"], C.get("resume", {}),
           ("headline", "summary", "experience", "education", "languages", "soft", "more"), "resume")
    return d
