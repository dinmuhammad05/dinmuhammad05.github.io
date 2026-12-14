"""O‘zbekcha interfeys matnlari (asosiy til, sayt ildizida: /).

Mazmun (loyihalar, xizmatlar, blog...) data.py da turadi — o‘zbekcha manba shu.
Boshqa tillar (ru.py, en.py, tg.py) shu UI kalitlarining tarjimasini va data.py
mazmunining tarjimasini (CONTENT) saqlaydi.

{name}, {role}, {total}, {groups}, {label}, {skills_url}, {projects_url}, {blog_url}
— build.py qo‘yadigan o‘rinbosarlar; tarjimada ham aynan shunday qolishi kerak.
"""

UI = {
    # Til
    "lang_name": "O‘zbekcha",
    "lang_short": "UZ",
    "lang_menu_aria": "Tilni tanlash",
    "og_locale": "uz_UZ",

    # Navigatsiya, sarlavha, pastki qism
    "home": "Bosh sahifa",
    "nav_aria": "Bo‘limlar",
    "nav_services": "Xizmatlar",
    "nav_projects": "Loyihalar",
    "nav_skills": "Ko‘nikmalar",
    "nav_blog": "Blog",
    "nav_contact": "Aloqa",
    "theme_aria": "Rangli rejimni almashtirish",
    "menu_aria": "Menyu",
    "theme_title": "Yorug‘ / qorong‘i",
    "close": "Yopish",
    "foot_channel": "Kanal",

    # Aloqa bloki va eslatma oynasi
    "contact_h": "Loyihangiz bormi yoki biznesingizni avtomatlashtirish kerakmi?",
    "contact_text": "CRM, ERP, SaaS, Telegram bot, SMS eslatmalar, to‘lov integratsiyasi yoki mavjud loyihani qo‘llab-quvvatlash — vazifani yozing, qanday avtomatlashtirish mumkinligini birga ko‘ramiz.",
    "nudge_text": "Vazifani yozing — qanday qilish mumkinligini birga ko‘ramiz.",

    # Kartochkalar
    "more": "Batafsil →",
    "examples": "Misollar:",
    "tutorial_tag": "Darslik",
    "read": "O‘qish →",

    # Bosh sahifa
    "index_title": "{name} — {role} | Biznesni avtomatlashtirish, veb-ilovalar, Telegram botlar",
    "index_desc": "{name} — O‘zbekistonlik full-stack dasturchi. Biznes uchun tizimlar: buyurtma va mijozlarni yuritish (CRM), hisob-kitob va ombor, to‘lov qabul qilish, Telegram botlar, veb-ilovalar. Ishga tushirishdan keyin qo‘llab-quvvatlash. O‘zbek tilida bepul dasturlash darsliklari.",
    "kicker": "Biznesni avtomatlashtirish · Veb-ilovalar · Telegram botlar · Qo‘llab-quvvatlash",
    # HTML: <strong> va <a> teglari saqlansin.
    "hero_lead": "Biznesingiz uchun ishlaydigan tizimlar quraman: <strong>buyurtma va mijozlarni yuritish</strong>, <strong>hisob-kitob va ombor</strong>, <strong>to‘lov qabul qilish</strong>, Telegram orqali xizmat ko‘rsatish. Qo‘lda, qog‘ozda yoki Excel’da qilinadigan ishlarni dasturga topshiraman — xodimlar vaqti tejaladi, xatolar kamayadi, raqamlar har doim ko‘z oldingizda bo‘ladi. Loyihani boshidan oxirigacha o‘zim olib boraman: g‘oyadan ishga tushirishgacha, keyin esa qo‘llab-quvvatlayman. Texnik tafsilotlar — <a href=\"{skills_url}\">ko‘nikmalar sahifasida</a>.",
    "cta_telegram": "Telegramda yozish",
    "cta_projects": "Loyihalarni ko‘rish ↓",
    "fact_projects": "asosiy loyiha",
    "fact_other": "boshqa loyihalar",
    "fact_posts": "o‘zbekcha darslik",
    "photo_alt": "{name} — full-stack dasturchi",
    "services_h": "Nima qila olaman",
    "services_sub": "Har bir yo‘nalish bo‘yicha ishlab turgan loyihalar bor — misollarni bosib ko‘ring.",
    "projects_h": "Nimalar qurganman",
    "projects_sub": "Ko‘p loyihalar mijozlar uchun, shuning uchun kodlari yopiq. Kartani bosib, har birining ichiga kiring: muammo, mening rolim, arxitektura va muhim qarorlar.",
    "blog_h": "Darsliklarim",
    "blog_sub": "O‘zbek tilida yozgan darslik va kurslarim — qisqacha va havolalari bilan.",
    "blog_all": "Barcha yozuvlar →",
    "skills_h": "Ish qurollarim",
    "skills_sub": "Har kuni ishlatadigan asosiy texnologiyalar. To‘liq ro‘yxat — {total} ta texnologiya, {groups} guruhda.",
    "skills_all": "Barcha ko‘nikmalar →",
    "faq_eyebrow": "Savol-javob",
    "faq_h": "Ko‘p so‘raladigan savollar",

    # Ko‘nikmalar sahifasi
    "skills_title": "Ko‘nikmalar va texnologiyalar — {name}",
    "skills_desc": "{name} — full-stack dasturchi ko‘nikmalari: NestJS, Node.js, TypeScript, PostgreSQL, Next.js, React, Redis, Docker, LLM integratsiyalari, Payme va Click to‘lovlari va boshqalar.",
    "skills_keywords": ["full-stack dasturchi ko‘nikmalari", "NestJS dasturchi", "Node.js dasturchi"],
    "skills_page_h": "Nimalarni bilaman",
    "skills_lead": "Backendga urg‘u bergan full-stack dasturchiman. Quyida {total} ta texnologiya {groups} guruhda — qaysi birini har kuni ishlatishim, qaysi birini kerak bo‘lganda olishim va hozir nimani o‘rganayotganim bilan.",
    "skills_n_core": "har kuni ishlatadigan",
    "skills_n_total": "jami texnologiya",
    "skills_n_projects": "ishlab turgan loyihada sinalgan",
    "legend_aria": "Belgilar",
    "skills_list_name": "Texnologiyalar",
    "skills_where_h": "Bularni qayerda ishlatganman?",
    # HTML: <a> teglari saqlansin.
    "skills_where": "Har bir texnologiya haqiqiy loyihada sinalgan — <a href=\"{projects_url}\">loyihalar</a> sahifasida har birining arxitekturasi va muhim qarorlari yozilgan. Tizim dizayni bo‘yicha esa <a href=\"{blog_url}\">o‘zbek tilida kurslar</a> yozganman.",
    "learning_suffix": "o‘rganyapman",

    # Loyiha sahifasi
    "all_projects": "Barcha loyihalar",
    "visit_default": "{label} saytini ochish",
    "ask_project": "Loyiha haqida so‘rash",
    "h_problem": "Muammo",
    "h_role": "Mening rolim",
    "h_features": "Imkoniyatlar",
    "h_arch": "Arxitektura",
    "h_decisions": "Muhim muhandislik qarorlari",
    "prev": "Oldingi",
    "next": "Keyingi",

    # Blog
    "blog_title": "Blog — o‘zbek tilida tizim dizayni va JavaScript darsliklari | {name}",
    "blog_desc": "{name}ning o‘zbek tilidagi bepul darslik va kurslari: tizim dizayni (system design), JavaScript, backend, NestJS.",
    "blog_index_sub": "O‘zbek tilida dasturlash va tizim dizayni bo‘yicha yozgan darslik va kurslarim. Har birida — nima haqida, kim uchun va qanday qurilgani.",
    "other_posts": "Boshqa yozuvlar",
    # Kurslarning o‘zi faqat o‘zbek tilida. O‘zbekcha sahifada eslatma kerak emas.
    "course_lang_note": "",

    # 404
    "nf_title": "Topilmadi — {name}",
    "nf_h": "Sahifa topilmadi",
    "nf_text": "Havola eskirgan yoki xato yozilgan bo‘lishi mumkin.",
    "nf_home": "Bosh sahifaga",

    # Rezyume sahifasi
    "nav_resume": "Rezyume",
    "resume_title": "Rezyume — {name}, {role}",
    "resume_desc": "{name} rezyumesi: full-stack dasturchi (NestJS, Node.js, TypeScript, React, Next.js). Ish tajribasi, loyihalar, ko‘nikmalar, ta’lim va tillar.",
    "resume_keywords": ["dasturchi rezyumesi", "full-stack dasturchi rezyume", "backend dasturchi CV"],
    "resume_pdf": "PDF yuklab olish",
    "resume_h_summary": "Qisqacha",
    "resume_h_experience": "Ish tajribasi",
    "resume_h_projects": "Asosiy loyihalar",
    "resume_h_more": "Boshqa loyihalar",
    "resume_h_skills": "Texnik ko‘nikmalar",
    "resume_h_education": "Ta’lim va kurslar",
    "resume_h_languages": "Tillar",
    "resume_h_soft": "Shaxsiy sifatlar",

    # schema.org (Person)
    "person_desc": "{name} — O‘zbekistonlik full-stack dasturchi. Biznes uchun tizimlar quradi: CRM, hisob-kitob va ombor, to‘lov qabul qilish, Telegram botlar, veb-ilovalar; ishga tushirishdan keyin qo‘llab-quvvatlaydi. O‘zbek tilida bepul dasturlash darsliklari muallifi.",
    "person_knows": ["Full-stack dasturlash", "Biznesni avtomatlashtirish", "CRM", "ERP", "SaaS", "JavaScript"],
}
