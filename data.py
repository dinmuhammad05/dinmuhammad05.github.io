"""Portfolio mazmuni. Matnni o'zgartirish uchun shu faylni tahrirlang, keyin: python build.py"""

SITE = {
    "name": "Dinmuhammad",
    "first_name": "Dinmuhammad",
    "last_name": "Qosimov",
    "full_name": "Dinmuhammad Qosimov",
    "role": "Full-stack dasturchi",
    # Qidiruv tizimlari va AI uchun: qaysi so'rovlar bo'yicha topilishimiz kerak.
    "keywords": [
        "Dinmuhammad Qosimov", "Qosimov Dinmuhammad", "Dinmuhammad dasturchi",
        "full-stack dasturchi", "fullstack dasturchi", "O‘zbekistonda dasturchi", "dasturchi Toshkent",
        "backend dasturchi", "NestJS dasturchi", "Next.js dasturchi", "Node.js dasturchi",
        "tizim dizayni", "system design o‘zbek tilida", "system design darslik", "tizim dizayni kursi",
        "biznesni avtomatlashtirish", "CRM tizimi", "ERP tizimi", "SaaS ishlab chiqish",
        "Telegram bot yasash", "Telegram bot buyurtma", "to‘lov tizimi integratsiyasi", "Payme Click integratsiya",
        "JavaScript o‘zbek tilida", "JavaScript darslik uz", "JavaScript uz", "dasturlashni o‘rganish o‘zbekcha",
        "kompyuter qanday ishlaydi", "kompyuter arxitekturasi o‘zbek tilida",
        "sayt yasash", "veb-ilova buyurtma", "dasturchi yollash",
    ],
    "city": "Toshkent",
    "country": "O‘zbekiston",
    # Google Search Console / Bing / Yandex "meta tag" usulida tasdiqlash kodlari.
    # Bo'sh bo'lsa teg chiqmaydi. Masalan: "abc123...". Faqat content qiymatini yozing.
    "google_verification": "GKLxHqTJXXOgeQ4a6_jAe7Ly_TOk8gRcAyoRdVyj2Ts",
    "bing_verification": "C25B27324E2CC4F848884B8B8BFDDF7E",
    "yandex_verification": "a7642a0c23866cfb",
    "url": "https://dinmuhammad.uz",
    "telegram": "@dinMuhammad05",
    "telegram_url": "https://t.me/dinMuhammad05",
    "github_url": "https://github.com/dinmuhammad05",
    "telegram_channel": "@dws_dev",
    "telegram_channel_url": "https://t.me/dws_dev",
    "linkedin_url": "https://www.linkedin.com/in/dinmuhammad-qosimov-05a28134b/",
    # WhatsApp raqami xalqaro formatda, faqat raqamlar (masalan "998901234567").
    # Bo'sh bo'lsa, bosh sahifada WhatsApp o'rniga GitHub tugmasi chiqadi.
    "whatsapp": "992908199751",
    "other_projects": "10+",
}

SERVICES = [
    {
        "icon": "workflow",
        "title": "Biznesni avtomatlashtirish",
        "text": "Qo‘lda, daftar va jadvalda qilinadigan ishlarni bitta tizimga o‘tkazish.",
        "items": ["CRM va ichki ERP", "Kassa, ombor va hisobotlar", "Qabul yozuvi va SMS eslatmalar", "Rollar va xodimlar nazorati"],
        "examples": ["apteka-crm", "klinika-erp", "techjobs"],
        "accent": True,
    },
    {
        "icon": "bot",
        "title": "Telegram botlar",
        "text": "Mijoz va jamoa allaqachon o‘tirgan joyda ishlaydigan avtomatika.",
        "items": ["Kanalga avtomatik postlar", "Ommaviy va shaxsiy xabarnomalar", "Bot orqali ariza va buyurtma", "Signal va monitoring botlari"],
        "examples": ["techjobs", "topkan", "autotrad"],
    },
    {
        "icon": "layers",
        "title": "SaaS va veb-ilovalar",
        "text": "Bir nechta mijoz yoki filialga xizmat qiladigan to‘liq mahsulot.",
        "items": ["Ko‘p tashkilotli arxitektura", "Obuna va tariflar", "Admin va super-admin panellar", "SMS, OAuth va AI integratsiyalari"],
        "examples": ["topkan", "apteka-crm", "falaq"],
    },
    {
        "icon": "card",
        "title": "To‘lov tizimlari",
        "text": "Qaysi bozorda sotsangiz ham — mahalliy, xalqaro yoki kripto to‘lovni ulash.",
        "items": ["O‘zbekiston: Payme, Click, Uzum", "Rossiya: Pay4Game, Trax", "Yevropa va global: Paddle", "Kripto: Binance Pay", "Obunalar, webhook’lar va qaytarishlar"],
        "examples": ["almazpro", "techjobs", "talim"],
    },
]

SUPPORT = {
    "title": "Loyihani qo‘llab-quvvatlash",
    "text": "Ishga tushirish — yo‘lning yarmi. Tizim ishlab turishi, xatolar tez tuzatilishi va biznes o‘sishi bilan birga o‘zgarishi uchun loyihani keyin ham yuritaman.",
    "items": [
        "Monitoring, loglar va xatolarni tez tuzatish",
        "Yangi imkoniyatlar va o‘zgarishlar",
        "Server, deploy, SSL va zaxira nusxalar",
        "Kutubxona va xavfsizlik yangilanishlari",
        "Ko‘chirish: yangi serverga yoki bulutga",
        "Boshqa jamoa yozgan loyihani qabul qilib olish",
    ],
}

# Ko'nikmalar sahifasi (/konikmalar/). Daraja: "core" — har kuni, "use" — ishlataman, "learn" — o'rganyapman.
SKILL_LEVELS = {"core": "Har kuni", "use": "Ishlataman", "learn": "O‘rganyapman"}
SKILLS = [
    {
        "title": "Backend",
        "text": "Asosiy yo‘nalishim. Modulli arxitektura, aniq chegaralar va bir yildan keyin ham o‘qilishi oson kod.",
        "items": [
            ("TypeScript", "core"), ("Node.js", "core"), ("NestJS", "core"), ("Express", "core"),
            ("Fastify", "use"), ("Koa.js", "use"), ("REST API", "core"), ("GraphQL", "use"), ("gRPC", "use"),
            ("WebSocket · Socket.IO", "use"), ("Swagger / OpenAPI", "core"), ("BullMQ navbatlari", "core"),
            ("RabbitMQ", "use"),
            ("Mikroservislar", "use"), ("Modulli monolit", "core"), ("Clean Architecture", "core"),
        ],
    },
    {
        "title": "Ma’lumotlar bazasi",
        "text": "Sxema dizayni, indekslar va so‘rov optimallashtirish — tizim o‘sganda ham tez qolishi uchun.",
        "items": [
            ("PostgreSQL", "core"), ("Prisma", "core"), ("TypeORM", "use"), ("Redis", "core"),
            ("MongoDB", "use"), ("Mongoose", "use"), ("MySQL", "use"), ("Sequelize", "use"),
        ],
    },
    {
        "title": "Frontend",
        "text": "Backend bilan bir tilda gaplashadigan, tez va toza interfeyslar.",
        "items": [
            ("React", "core"), ("Next.js (App Router)", "core"), ("Vite", "use"), ("Tailwind CSS", "core"),
            ("shadcn/ui", "core"), ("MUI", "use"), ("Ant Design", "use"), ("TanStack Query", "core"),
            ("Zustand", "use"), ("Redux", "use"), ("i18n", "use"),
        ],
    },
    {
        "title": "Sun’iy intellekt va integratsiyalar",
        "text": "LLM’ni mahsulot ichiga ishonchli qo‘shish: tuzilmali javoblar, navbatda ishlov, xarajat nazorati.",
        "items": [
            ("Claude API", "core"), ("OpenAI API", "core"), ("Google Gemini", "use"), ("LangChain", "use"),
            ("RAG", "use"), ("Prompt engineering", "core"), ("Tool-use / structured output", "core"),
            ("Claude Code", "core"), ("Antigravity", "core"),
            ("Telegram Bot API", "core"), ("Eskiz SMS", "use"), ("Google / Apple / LinkedIn OAuth", "use"),
            ("S3 / R2 / MinIO", "core"),
        ],
    },
    {
        "title": "To‘lov tizimlari",
        "text": "Mahalliy, xalqaro va kripto to‘lovlar: obunalar, webhook’lar, qaytarishlar va hisob-kitob.",
        "items": [
            ("Payme", "core"), ("Click", "core"), ("Uzum Bank", "use"), ("Octobank", "use"),
            ("Pay4Game", "use"), ("Trax", "use"), ("Paddle", "use"), ("Binance Pay", "use"),
        ],
    },
    {
        "title": "Infratuzilma va DevOps",
        "text": "Kod serverga chiqishi, ishlab turishi va o‘lchanishi — deploydan monitoringgacha.",
        "items": [
            ("Docker · docker-compose", "core"), ("Nginx", "core"), ("PM2", "core"), ("VPS (Ubuntu)", "core"),
            ("AWS", "use"), ("DigitalOcean", "use"),
            ("GitHub Actions · CI/CD", "core"), ("Git", "core"), ("SSL · zaxira nusxalar", "use"),
            ("Loglash va monitoring", "use"), ("k6 yuklama testlari", "use"), ("Postman", "core"),
        ],
    },
    {
        "title": "Muhandislik va xavfsizlik",
        "text": "Kodgacha bo‘lgan ish: texnik topshiriq, tizim dizayni, xavfsizlik va hujjatlar.",
        "items": [
            ("Tizim dizayni (System Design)", "core"), ("Texnik topshiriq va hujjatlashtirish", "core"),
            ("Ko‘p tashkilotli (multi-tenant) SaaS", "core"), ("JWT rotatsiyasi · RBAC", "core"),
            ("Shifrlash · rate limit", "use"), ("Taqsimlangan tizimlar", "learn"), ("AI-agentli ilovalar", "learn"),
        ],
    },
]

# Bosh sahifadagi "Savol-javob" — odamlar qidiruvga yozadigan savollarga to'g'ridan-to'g'ri javoblar.
FAQ = [
    ("Dinmuhammad Qosimov kim?",
     "Dinmuhammad Qosimov — O‘zbekistonlik full-stack dasturchi. Biznes uchun tizimlar quradi: mijozlar va buyurtmalarni yuritish (CRM), hisob-kitob va ombor, to‘lov qabul qilish, Telegram botlar va veb-ilovalar — ishga tushirishdan keyin qo‘llab-quvvatlaydi. O‘zbek tilida dasturlash bo‘yicha bepul darsliklar yozadi."),
    ("Qanday xizmatlar ko‘rsatasiz?",
     "Biznesni avtomatlashtirish (CRM, ERP, kassa va ombor tizimlari), SaaS va veb-ilovalar, Telegram botlar, to‘lov tizimlari integratsiyasi (Payme, Click, Uzum, Pay4Game, Trax, Paddle, Binance Pay) va tayyor loyihalarni qo‘llab-quvvatlash."),
    ("Qaysi texnologiyalarda ishlaysiz?",
     "Backend: NestJS, Node.js, TypeScript, PostgreSQL, Redis, BullMQ. Frontend: Next.js, React, Tailwind. Infratuzilma: Docker, VPS, CI/CD. Sun’iy intellekt integratsiyalari: LLM API (Claude, OpenAI)."),
    ("Tizim dizayni (system design) ni o‘zbek tilida qayerdan o‘rgansa bo‘ladi?",
     "Blog bo‘limida uchta bepul kurs bor: “15 ta mashhur tizim noldan”, “Tizim dizayni kursi: 15 mavzu” va “Tizim dizayni: kompyuterning o‘zidan boshlab”. Hammasi o‘zbek tilida, NestJS misollari bilan. Boshlovchilar uchun esa “Kompyuter qanday ishlaydi” darsligi — tranzistordan Telegram botgacha, animatsiyalar va CPU simulyatori bilan."),
    ("JavaScript’ni o‘zbek tilida noldan o‘rganish mumkinmi?",
     "Ha. “Kodla” sayti — 226 ta dars va 559 ta interaktiv kod maydonchasi bilan JavaScript’dan DevOps’gacha o‘zbek tilida o‘rgatadi."),
    ("Loyiha buyurtma qilish uchun qanday bog‘lanaman?",
     "Telegram (@dinMuhammad05) yoki WhatsApp orqali yozing. Vazifani qisqacha tasvirlab bering — qanday avtomatlashtirish mumkinligini birga ko‘ramiz va muddat bilan narxni kelishamiz."),
]

PROJECTS = [
    {
        "slug": "topkan",
        "tag": "HR SaaS",
        "title": "Topkan — AI bilan nomzod tanlash",
        "name": "Topkan",
        "site": ("https://topkan.uz", "topkan.uz"),
        "role": "Full-stack · backend, veb-ilova, AI va Telegram",
        "summary": "HR vakansiya yaratadi, tizim “smart-link” beradi, HR uni Telegram kanallarida ulashadi. Nomzodlar havola yoki bot orqali topshiradi, har bir rezyume esa vakansiya talablariga moslik bo‘yicha <b>0–100 ball</b> bilan avtomatik baholanadi.",
        "points": [
            "Rezyumeni (PDF, DOCX) o‘qib, LLM orqali tuzilmali baholash — navbatda, asinxron",
            "Nomzodlar voronkasi (kanban), intervyular, avtomatlashtirish va xabarnomalar",
            "Ko‘p tashkilotli SaaS: rollar, tariflar va to‘lov",
            "Google va LinkedIn orqali parolsiz kirish, S3 da presigned yuklash",
        ],
        "stack": ["NestJS", "Prisma", "PostgreSQL", "Redis · BullMQ", "Next.js", "Claude API", "Telegram Bot"],
        "featured": True,
        "problem": "Telegram kanaliga vakansiya joylagan HR yuzlab rezyume oladi va ularni qo‘lda o‘qib chiqadi. Qaysi kanal yaxshi nomzod berayotganini bilmaydi, eng mos nomzodlar esa ro‘yxat oxirida qolib ketadi. Topkan bu ishni avtomatlashtiradi: HR faqat saralangan eng yaxshi nomzodlar bilan ishlaydi.",
        "my_role": "Loyihani to‘liq qurdim: ma’lumotlar modeli va NestJS backend, Next.js veb-ilova (HR paneli va nomzod kabineti), AI baholash quvuri, Telegram bot, serverga joylash va avtomatik deploy.",
        "features": [
            ("HR uchun", [
                "Vakansiya yaratish va e’lon qilish — tokenli “smart-link” avtomatik yaratiladi",
                "Har bir kanal uchun alohida link: klik, arizalar, o‘rtacha ball va konversiya bo‘yicha kanallarni solishtirish",
                "Saralangan nomzodlar paneli: qidiruv, holat va minimal ball bo‘yicha filtr, bir nechtasini birdan o‘zgartirish, ichki izohlar",
                "Nomzodlar voronkasi (kanban), intervyular va Google Calendar / Meet integratsiyasi",
                "Jamoa: rekruter taklif qilish (link 7 kunda eskiradi), chiqarish — o‘chirish emas, deaktivatsiya",
            ]),
            ("Nomzod uchun", [
                "Havola orqali yoki Telegram bot orqali ariza topshirish",
                "Google / LinkedIn bilan kirish, shaxsiy kabinetda arizalar holati",
            ]),
            ("AI baholash", [
                "Rezyume matni PDF va DOCX dan ajratiladi, vakansiya talablari bilan birga LLM ga yuboriladi",
                "Natija — tuzilmali JSON (tool-use): 0–100 ball va asoslash",
                "Skrining savollari: “knockout” javob kelsa ariza avtomatik rad etiladi va LLM ga umuman yuborilmaydi — token tejaladi",
                "Baholash tugagach, tashkilotning Telegram chatiga xulosa keladi",
            ]),
        ],
        "arch": [
            ("Mijozlar", ["Next.js veb-ilova", "Telegram bot", "Smart-link sahifasi"]),
            ("API", ["NestJS modullari", "OAuth + JWT", "Rollar va tashkilotlar"]),
            ("Fon ishlari", ["BullMQ navbati", "Rezyume parser", "LLM scoring worker"]),
            ("Ma’lumot", ["PostgreSQL (Prisma)", "Redis", "S3 / MinIO"]),
        ],
        "decisions": [
            ("Baholash — so‘rov yo‘lida emas, navbatda", "LLM javobi soniyalar oladi va ba’zan xato qaytaradi. Shuning uchun ariza darhol qabul qilinadi, baholash esa BullMQ navbatida alohida worker jarayonida bajariladi — qayta urinish bilan. Nomzod kutib qolmaydi, API tez qoladi."),
            ("LLM dan erkin matn emas, tuzilma", "Model javobi tool-use orqali qat’iy JSON sxemasiga majburlanadi. Shunda ball va asoslashni to‘g‘ridan-to‘g‘ri bazaga yozish, filtrlash va saralash mumkin — matnni “parse” qilish kerak emas."),
            ("Arzon filtr — qimmat modeldan oldin", "Skrining savollaridagi knockout javoblar LLM chaqiruvidan oldin tekshiriladi. Mos kelmaydigan arizalar uchun token sarflanmaydi."),
            ("Fayllar serverdan o‘tmaydi", "Rezyume va fayllar presigned URL orqali to‘g‘ridan-to‘g‘ri S3 ga yuklanadi — API xotirasi va tarmog‘i band bo‘lmaydi."),
        ],
    },
    {
        "slug": "falaq",
        "tag": "Platforma",
        "title": "Falaq — audio va elektron kitoblar",
        "name": "Falaq",
        "site": None,
        "site_label": "Falaq nashriyoti",
        "role": "Backend, veb-sayt va admin panel · mobil ilova boshqa jamoa a’zosida",
        "summary": "Kitobni bir marta sotib olib, uni onlayn tinglash va o‘qish, hamda internetsiz ishlatish mumkin bo‘lgan platforma. Asosiy muhandislik vazifasi — <b>kontentni himoyalash</b>: fayllar shifrlangan, kalit qurilmaga bog‘langan.",
        "points": [
            "Kontent quvuri: yuklash → AES-256 envelope shifrlash (navbatda) → Cloudflare R2",
            "Oflayn kirish litsenziyasi: 30 kunlik muddat, qurilmalar nazorati",
            "Xarid, obuna va litsenziya; telefon OTP va Google / Apple orqali kirish",
            "4 tilli API (uz lotin, uz kirill, ru, en), Swagger hujjatlari",
        ],
        "stack": ["NestJS 11", "TypeORM", "PostgreSQL", "Redis · BullMQ", "Cloudflare R2", "Next.js", "React"],
        "featured": True,
        "problem": "Nashriyot audio va elektron kitoblarni sotmoqchi, lekin bitta shart bilan: sotib olingan kitob internetsiz ham ishlashi kerak, va shu bilan birga fayl ko‘chirib tarqatilmasligi kerak. Bu ikki talab bir-biriga zid: fayl qurilmada bo‘lishi kerak, lekin undan foydalanib bo‘lmasligi kerak.",
        "my_role": "Backend (NestJS, modulli monolit), mijozlar uchun veb-sayt va admin panelni qildim. Mobil ilova (Flutter) boshqa jamoa a’zosi tomonidan qilingan — men unga API va integratsiya hujjatlarini tayyorladim.",
        "features": [
            ("Kontent va himoya", [
                "Har bir fayl uchun alohida tasodifiy kalit (DEK), fayl AES-256-CTR bilan shifrlanadi — audio’ni surish va HTTP Range uchun",
                "Kalitlar master kalit (KEK) bilan AES-256-GCM da o‘raladi; bazada faqat o‘ralgan kalit turadi",
                "Omborda (R2) hech qachon ochiq fayl turmaydi — hatto bepul namuna ham shifrlangan",
                "Katta fayllar brauzerdan to‘g‘ridan-to‘g‘ri R2 ga yuklanadi (presigned PUT), shifrlash navbatda",
            ]),
            ("Kirish va litsenziya", [
                "Bir martalik xarid: bitta xarid kitobning audio va elektron variantini ochadi",
                "Oflayn litsenziya 30 kun amal qiladi, keyin internetga ulanib yangilanadi",
                "Qurilmalar ro‘yxati va nazorati",
                "Telefon OTP (Eskiz SMS) + Google / Apple OAuth, JWT rotatsiyasi bilan",
            ]),
            ("Platforma", [
                "Katalog, kutubxona, sharh va reyting, bildirishnomalar, obunalar",
                "4 tilli API: o‘zbek (lotin va kirill), rus, ingliz",
                "Admin panel: kitoblar, nashrlar, fayllar yuklash, foydalanuvchilar",
            ]),
        ],
        "arch": [
            ("Mijozlar", ["Flutter ilova", "Next.js sayt", "React admin panel"]),
            ("API", ["NestJS modulli monolit", "Auth + OTP", "Kirish va litsenziya"]),
            ("Fon ishlari", ["BullMQ: shifrlash", "Preview tayyorlash"]),
            ("Ma’lumot", ["PostgreSQL (TypeORM)", "Redis (OTP, navbat)", "Cloudflare R2"]),
        ],
        "decisions": [
            ("Envelope encryption", "Har fayl o‘z kaliti bilan shifrlanadi, kalitlar esa master kalit bilan o‘raladi. Master kalitni almashtirish kerak bo‘lsa, 500 MB li fayllarni qayta shifrlash shart emas — faqat kichik kalitlar qayta o‘raladi. Har faylning alohida kaliti tufayli bepul namuna kaliti pullik kontentni ochmaydi."),
            ("CTR rejimi — audio uchun", "Kontent AES-CTR bilan shifrlangan: bu faylning istalgan joyidan o‘qish imkonini beradi. Foydalanuvchi audio’ni o‘rtasiga sursa, butun faylni ochish shart emas."),
            ("Fayllar API dan o‘tmaydi", "Yuklash ham, yuklab olish ham presigned URL orqali to‘g‘ridan-to‘g‘ri R2 bilan. Server faqat kalitlar va ruxsatlar bilan ishlaydi — katta fayllar uning xotirasini band qilmaydi. R2 tanlovi ham shu bilan bog‘liq: chiqish trafigi bepul."),
            ("Muddatli oflayn litsenziya", "Oflayn kalit 30 kunlik. Obuna yoki huquq tugasa, qurilma keyingi ulanishda kalitni yangilay olmaydi — fayl o‘chirilmasa ham foydasiz bo‘ladi."),
        ],
    },
    {
        "slug": "smart-taxi",
        "tag": "Mikroservislar · Real-vaqt",
        "title": "Smart Taxi — taksi chaqirish platformasi",
        "name": "Smart Taxi",
        "site": None,
        "site_label": "Devline",
        "role": "Backend dasturchi · Devline jamoasida",
        "summary": "Ishlab turgan taksi chaqirish platformasining backend qismi: <b>gRPC mikroservislari</b>, haydovchilarni real vaqtda kuzatish, ilova ichidagi chat va Payme orqali to‘lov.",
        "points": [
            "gRPC mikroservislari, hodisalar RabbitMQ orqali",
            "Haydovchilarni real vaqtda kuzatish — Redis geosearch",
            "Ilova ichidagi chat — WebSocket",
            "Payme, ochiq manbali xaritalar va Eskiz SMS integratsiyasi",
        ],
        "stack": ["NestJS", "gRPC", "RabbitMQ", "Redis", "WebSocket", "Payme", "Nginx"],
        "featured": False,
        "problem": "Taksi platformasida hamma narsa bir vaqtda sodir bo‘ladi: yo‘lovchi buyurtma beradi, eng yaqin bo‘sh haydovchini soniyalar ichida topish kerak, haydovchi xaritada jonli ko‘rinishi, ikkalasi yozisha olishi va safar oxirida to‘lov o‘tishi kerak. Bitta katta ilovada bir joy sekinlashsa, hammasi sekinlashadi — shuning uchun tizim vazifalar bo‘yicha alohida servislarga bo‘lingan.",
        "my_role": "Devline jamoasida backend dasturchi sifatida ishladim: gRPC mikroservislari, haydovchilarni real vaqtda kuzatish, ilova ichidagi chat, servislararo hodisalar hamda Payme, xarita va SMS integratsiyalari.",
        "features": [
            ("Buyurtma va haydovchi", [
                "Haydovchi joylashuvi real vaqtda yangilanadi va Redis geo-indeksida saqlanadi",
                "Buyurtma kelganda eng yaqin haydovchilar Redis geosearch orqali topiladi",
                "Xarita va marshrutlar — ochiq manbali xarita xizmatlari asosida",
            ]),
            ("Real-vaqt aloqa", [
                "Yo‘lovchi va haydovchi o‘rtasida ilova ichidagi chat — WebSocket orqali",
                "Haydovchi harakati yo‘lovchi ekranida jonli ko‘rinadi",
                "Bir vaqtda yuzlab ulanish",
            ]),
            ("Integratsiyalar", [
                "Payme orqali to‘lov",
                "Eskiz orqali SMS xabarlar",
                "REST API Swagger bilan to‘liq hujjatlashtirilgan",
            ]),
        ],
        "arch": [
            ("Mijozlar", ["Yo‘lovchi ilovasi", "Haydovchi ilovasi", "Admin panel"]),
            ("Kirish", ["Nginx", "API gateway"]),
            ("Servislar (gRPC)", ["Auth", "Core", "Matching", "Chat", "To‘lov", "Bildirishnoma", "Tasdiqlash"]),
            ("Hodisalar va holat", ["RabbitMQ", "Redis (geo, kesh, holat)"]),
            ("Tashqi", ["Payme", "Eskiz SMS", "Ochiq manbali xaritalar"]),
        ],
        "decisions": [
            ("Sinxron chaqiruv — gRPC, hodisa — RabbitMQ", "Javobi darhol kerak bo‘lgan so‘rovlar servislar orasida gRPC orqali boradi: qat’iy shartnoma va tez ikkilik format. Javob kutish shart bo‘lmagan ishlar esa RabbitMQ orqali hodisa sifatida uzatiladi — bitta servis sekinlashsa ham qolganlari ishlayveradi."),
            ("Yaqin haydovchi — bazadan emas, Redis’dan", "Haydovchilar joylashuvi uzluksiz o‘zgaradi. Uni asosiy bazaga yozib, har buyurtmada masofa bo‘yicha qidirish qimmat. Koordinatalar Redis geo-indeksida turadi, eng yaqin haydovchilar esa geosearch bilan xotiradan topiladi."),
            ("Real-vaqt qismi — alohida servis", "Chat WebSocket ulanishlarini uzoq ushlab turadi. Bu yuk alohida servisda bo‘lgani uchun yuzlab bir vaqtdagi ulanish buyurtma va to‘lov yo‘lini sekinlashtirmaydi."),
        ],
    },
    {
        "slug": "techjobs",
        "tag": "ERP · Telegram bot",
        "title": "TechJobs — ichki ERP va Telegram bot",
        "name": "TechJobs",
        "site": ("https://techjobs.uz", "techjobs.uz"),
        "role": "Full-stack · ichki boshqaruv tizimi (ERP) va Telegram bot",
        "summary": "IT mutaxassislar va ish beruvchilarni bog‘laydigan platformaning <b>ichki boshqaruv tizimi</b>: ish beruvchilarni tekshirish, vakansiyalar moderatsiyasi, obunalar va to‘lovlar, statistika — va bularning hammasi bilan bog‘langan Telegram bot.",
        "points": [
            "Ish beruvchi akkauntlarini tasdiqlash, vakansiyalarni tekshirish va moderatsiya",
            "Obunalar, promo-kodlar, Click va Payme to‘lovlari nazorati",
            "Telegram bot: yangi vakansiyalarni kanalga avtomatik joylash, ommaviy xabar yuborish",
            "Statistika paneli, kategoriya / kasb / ko‘nikmalar katalogi",
        ],
        "stack": ["NestJS", "TypeORM", "PostgreSQL", "Redis", "Next.js", "TanStack Query", "Telegram Bot API"],
        "featured": False,
        "problem": "Ochiq platformada har kuni yangi kompaniyalar, vakansiyalar va nomzodlar paydo bo‘ladi. Ularni tekshirish, soxta e’lonlarni to‘xtatish, obunalar va to‘lovlarni kuzatish va vakansiyalarni Telegram kanalga chiqarish uchun jamoaga ichki vosita kerak edi — qo‘lda, jadval va chatlar orqali bu ishlamaydi.",
        "my_role": "Platformaning ichki ERP qismini — admin API va boshqaruv panelini — hamda Telegram bot integratsiyasini qildim.",
        "features": [
            ("Moderatsiya", [
                "Yangi ish beruvchilarni tasdiqlash yoki rad etish (kutilayotganlar ro‘yxati)",
                "Vakansiyalarni tekshirish, tahrirlash va o‘chirish",
                "Nomzodlar holatini boshqarish",
            ]),
            ("Tijorat", [
                "Ish beruvchilar obunalari va ularning tarixi",
                "Promo-kodlar: yaratish, yoqish / o‘chirish",
                "Click va Payme orqali to‘lovlar",
            ]),
            ("Telegram", [
                "Yangi vakansiya tasdiqlanganda kanalga avtomatik post: kompaniya, lavozim, talablar, maosh va ariza havolasi",
                "Nomzodlarga ommaviy xabar — filtr bo‘yicha, bo‘laklab (batch) yuborish bilan",
                "Arizalar, holat o‘zgarishi va ishga olinish haqida shaxsiy xabarlar",
                "Bot /start orqali foydalanuvchini platformadagi akkauntiga bog‘lash; webhook rejimi",
            ]),
            ("Ma’lumotlar va statistika", [
                "Kategoriya, kasb va ko‘nikmalar katalogi — butun platforma uchun yagona manba",
                "Statistika va tahlil paneli",
                "Cron: eskirgan vakansiyalar va vaqtinchalik fayllarni tozalash",
            ]),
        ],
        "arch": [
            ("Foydalanuvchilar", ["Admin panel (Next.js)", "Telegram kanal va bot"]),
            ("API", ["Admin modullari", "Rollar: admin / super-admin", "To‘lovlar"]),
            ("Integratsiyalar", ["Telegram Bot API (webhook)", "Click / Payme"]),
            ("Ma’lumot", ["PostgreSQL", "Redis kesh", "Cron vazifalar"]),
        ],
        "decisions": [
            ("Ommaviy xabar — bo‘laklab", "Minglab nomzodga bir vaqtda xabar yuborish Telegram cheklovlariga uriladi. Xabarlar bo‘laklarga ajratilib, navbat bilan yuboriladi va har biri uchun natija hisoblanadi."),
            ("Vakansiya posti — shablondan", "Kanalga chiqadigan post vakansiya ma’lumotidan avtomatik yig‘iladi: bir xil ko‘rinish, xatosiz havola, qo‘lda nusxalash yo‘q."),
            ("Katalog — yagona manba", "Kategoriya, kasb va ko‘nikmalar bitta joyda boshqariladi; vakansiya, nomzod profili va qidiruv shu katalogga tayanadi."),
        ],
        "numbers": [("~2.5 ms", "platformaning o‘rtacha javobi, 1 000 parallel foydalanuvchi (k6 testi)"), ("2 500+", "so‘rov/s — platformaning maksimal quvvati")],
    },
    {
        "slug": "apteka-crm",
        "tag": "SaaS · POS",
        "title": "Apteka CRM — dorixonalar uchun kassa va ombor",
        "name": "Apteka CRM",
        "site": None,
        "site_label": "Apteka CRM",
        "role": "Full-stack · backend va frontend",
        "summary": "Ko‘p dorixonali SaaS: kassa, ombor, hisobotlar va super-admin konsoli (obuna tugasa dorixona avtomatik bloklanadi).",
        "points": [
            "Shtrix-kod skaneri bilan kassa, qadoq va dona bo‘yicha sotish, chegirmalar",
            "Partiyalar va yaroqlilik muddati, kam qolgan tovarlar ogohlantirishi",
            "Yetkazib beruvchi nakladnoylarini Excel’dan import",
            "Smenalar, xarajatlar, mijozlar va Telegram xabarnomalar; uz / ru / tg",
        ],
        "stack": ["NestJS", "Prisma", "PostgreSQL", "React 19", "Vite", "TanStack Query", "Tailwind"],
        "featured": False,
        "problem": "Kichik dorixonalar ko‘pincha daftar yoki eski dasturda ishlaydi: qoldiq noaniq, muddati o‘tgan dori vaqtida ko‘rinmaydi, yangi partiyani kiritish soatlab vaqt oladi. Kerak bo‘lgani — tez kassa, aniq ombor va hisobotlar, va bir nechta dorixonaga xizmat qiladigan bitta tizim.",
        "my_role": "Backend va frontendni to‘liq qildim: multi-tenant ma’lumotlar modeli, kassa, ombor, importlar, hisobotlar va super-admin konsoli.",
        "features": [
            ("Kassa", [
                "USB shtrix-kod skaneri: tugmalar orasidagi vaqtga qarab skanerni odam yozishidan ajratish",
                "Qadoq yoki dona bo‘yicha sotish, foiz yoki summa chegirma",
                "Savat brauzerda saqlanadi — sahifa yangilansa sotuv yo‘qolmaydi",
            ]),
            ("Ombor", [
                "Qoldiq donalarda hisoblanadi, partiyalar va yaroqlilik muddati bilan",
                "Muddati yaqin va kam qolgan tovarlar ogohlantirishi",
                "Yetkazib beruvchi nakladnoylari va boshlang‘ich katalogni Excel’dan import",
            ]),
            ("Boshqaruv", [
                "Smenalar, xarajatlar, mijozlar, yetkazib beruvchilar",
                "Sotuvlar tahlili: kunlik dinamika, eng ko‘p sotilganlar",
                "Super-admin: dorixonalar, obunalar, bloklash",
                "Uch til: o‘zbek, rus, tojik",
            ]),
        ],
        "arch": [
            ("Mijoz", ["React 19 + Vite", "TanStack Query", "Kassa savati (localStorage)"]),
            ("API", ["NestJS", "Rollar: super-admin / admin / kassir", "Multi-tenant"]),
            ("Ma’lumot", ["PostgreSQL (Prisma)", "Partiyalar va sotuvlar"]),
        ],
        "decisions": [
            ("Hisob-kitob ikki tomonda bir xil", "Chegirma va jami summa formulasi mijozda ham, serverda ham aynan bir xil. Kassir ekranda ko‘rgan summa server hisoblagan summaga har doim teng."),
            ("Qoldiq — donada", "Tovar qadoqda ham, donada ham sotiladi. Qoldiq faqat donada saqlanadi, qadoq esa hisoblanadi — shunda “yarim qadoq” xatolari bo‘lmaydi."),
            ("Og‘ir kutubxona — faqat kerak joyda", "Excel o‘qish kutubxonasi katta, shuning uchun import sahifalari alohida yuklanadi (lazy). Kassa sahifasi tez ochiladi."),
        ],
    },
    {
        "slug": "almazpro",
        "tag": "E-commerce",
        "title": "Almazpro — o‘yin valyutasi do‘koni",
        "name": "Almazpro",
        "site": ("https://almazpro.uz", "almazpro.uz"),
        "role": "Full-stack · backend va veb-sayt",
        "summary": "Bigo Live foydalanuvchilari uchun almaz sotuvchi do‘kon. To‘lovdan so‘ng almazlar foydalanuvchi ID’siga <b>avtomatik</b>, provayder API orqali yetkaziladi.",
        "points": [
            "Buyurtma → to‘lov → yetkazish zanjiri navbat orqali",
            "To‘lov provayderi integratsiyasi va webhook’lar",
            "Admin panel ikki bosqichli autentifikatsiya (TOTP) bilan",
            "4 tilli sayt: ru, uz, en, tg",
        ],
        "stack": ["NestJS", "Prisma", "PostgreSQL", "BullMQ", "Next.js", "next-intl"],
        "featured": False,
        "problem": "Almaz sotuvchilar odatda buyurtmani qo‘lda bajaradi: to‘lovni tekshiradi, keyin almazni qo‘lda jo‘natadi. Bu sekin, xatoli va tunda ishlamaydi. Maqsad — odam aralashmasdan, to‘lovdan keyin soniyalarda yetkazib beradigan do‘kon.",
        "my_role": "Backend va veb-saytni qildim: buyurtmalar, to‘lov integratsiyasi, avtomatik yetkazish, narxlar va paketlar, admin panel.",
        "features": [
            ("Mijoz uchun", [
                "Paket tanlash, Bigo ID kiritish, to‘lov va buyurtma holatini kuzatish",
                "To‘rt tilli interfeys",
            ]),
            ("Avtomatik yetkazish", [
                "To‘lov tasdiqlangach buyurtma navbatga tushadi va provayder API orqali yetkaziladi",
                "Xato bo‘lsa — navbatda qayta urinish, holat adminga ko‘rinadi",
                "Limitlar va narxlash qoidalari",
            ]),
            ("Admin", [
                "Buyurtmalar ro‘yxati va filtrlar, paketlar va narxlar",
                "Ikki bosqichli kirish (TOTP), bildirishnomalar",
            ]),
        ],
        "arch": [
            ("Mijoz", ["Next.js sayt", "next-intl (4 til)"]),
            ("API", ["Buyurtmalar", "To‘lovlar va webhook", "Admin + TOTP"]),
            ("Fon ishlari", ["BullMQ: yetkazish", "Bildirishnomalar"]),
            ("Tashqi", ["To‘lov provayderi", "Bigo Open Platform"]),
        ],
        "decisions": [
            ("To‘lov va yetkazish — alohida qadamlar", "Webhook faqat to‘lovni qayd qiladi va yetkazish vazifasini navbatga qo‘yadi. Provayder API sekin yoki ishlamay qolsa, to‘lov yo‘qolmaydi — yetkazish keyinroq qayta urinib ko‘riladi."),
            ("Admin uchun ikkinchi omil", "Admin panel pulga bevosita ta’sir qiladi, shuning uchun parol yetarli emas — TOTP (ikki bosqichli autentifikatsiya) majburiy."),
        ],
    },
    {
        "slug": "klinika-erp",
        "tag": "ERP · SMS",
        "title": "Klinika ERP — qabul va SMS eslatmalar",
        "name": "Klinika ERP",
        "site": ("https://www.proktologmirzohid.uz/", "proktologmirzohid.uz"),
        "visit_label": "Shifokor saytini ochish",
        "role": "Full-stack · ichki ERP (shifokor sayti boshqa jamoa ishi)",
        "summary": "Shifokor uchun ichki tizim: bemorlarning qabul vaqtlari saqlanadi va har bir bemorga kelishidan oldin <b>SMS eslatma</b> yuboriladi. Qancha vaqt oldin eslatilishini shifokorning o‘zi tanlaydi.",
        "points": [
            "Bemorlar va qabul vaqtlari jadvali",
            "Qabuldan oldin avtomatik SMS eslatma",
            "Eslatish muddati dinamik — shifokor o‘zi sozlaydi",
            "Eslatmalar Redis va BullMQ navbati orqali rejalashtiriladi",
        ],
        "stack": ["NestJS", "React", "Redis", "BullMQ", "SMS xizmati"],
        "featured": False,
        "problem": "Bemor qabul vaqtini unutib qo‘ysa, shifokorning vaqti bo‘sh ketadi, navbatdagi boshqa bemor esa o‘sha vaqtni ololmaydi. Qo‘ng‘iroq qilib eslatish har kuni qo‘lda qilinadigan ish. Tizim buni avtomatlashtiradi: qabul yozilgan zahoti eslatma rejalashtiriladi.",
        "my_role": "Shifokorning ichki ERP tizimini qildim: NestJS backend, React interfeys, SMS eslatmalar. Ommaviy sayt (proktologmirzohid.uz) boshqa jamoa tomonidan qilingan — u bu yerda faqat mijozni ko‘rsatish uchun.",
        "features": [
            ("Qabul", [
                "Bemorni va qabul vaqtini kiritish",
                "Qabullar jadvali",
            ]),
            ("SMS eslatmalar", [
                "Har bir qabul uchun kelishdan oldin avtomatik SMS",
                "Eslatish muddatini shifokor o‘zi tanlaydi (masalan, bir kun yoki bir necha soat oldin)",
                "Eslatmalar navbatda rejalashtiriladi va vaqti kelganda yuboriladi",
            ]),
        ],
        "arch": [
            ("Interfeys", ["React (shifokor paneli)"]),
            ("API", ["NestJS", "Qabullar", "Sozlamalar"]),
            ("Fon ishlari", ["BullMQ navbati", "Redis"]),
            ("Tashqi", ["SMS xizmati"]),
        ],
        "decisions": [
            ("Eslatma — navbatdagi rejalashtirilgan vazifa", "Eslatma vaqti = qabul vaqti − shifokor tanlagan muddat. Qabul saqlanganda shu vaqtga vazifa BullMQ navbatiga qo‘yiladi; Redis uni saqlaydi va vaqti kelganda ishchi SMS yuboradi. Server qayta ishga tushsa ham rejalashtirilgan eslatmalar yo‘qolmaydi."),
            ("Muddat — sozlama, kodda emas", "Qancha oldin eslatish kerakligi shifokorning sozlamasida turadi. Uni o‘zgartirish uchun dasturchi kerak emas — shifokor o‘zi tanlaydi."),
        ],
    },
    {
        "slug": "autotrad",
        "tag": "Bot",
        "title": "AutoTrad — bozor signallari boti",
        "name": "AutoTrad bot",
        "site": None,
        "site_label": "AutoTrad bot",
        "role": "To‘liq o‘zim",
        "summary": "Binance Futures juftliklarini real vaqtda kuzatib, “M” va “W” grafik naqshlarini topadigan va Telegram’ga signal yuboradigan bot.",
        "points": [
            "WebSocket orqali real-vaqt shamlar, halqali bufer (ring buffer) keshi",
            "Swing nuqtalarni aniqlash va naqsh ishonchliligini baholash",
            "SQLite’da dublikat signallarni filtrlash, cron rejalashtiruvchi",
        ],
        "stack": ["TypeScript", "Node.js", "grammY", "SQLite", "Zod", "Vitest", "Docker"],
        "featured": False,
        "problem": "Yuzlab juftlikni bir necha taymfreymda qo‘lda kuzatish imkonsiz. Bot eng faol juftliklarni o‘zi tanlaydi, grafikni real vaqtda o‘qiydi va faqat sifatli naqsh paydo bo‘lganda xabar beradi.",
        "my_role": "Botni noldan yozdim: birja integratsiyasi, naqshlarni aniqlash algoritmi, signal formatlash va Telegram, saqlash va deploy.",
        "features": [
            ("Ma’lumot", [
                "Hajm bo‘yicha eng faol juftliklar REST orqali tanlanadi va davriy yangilanadi",
                "Shamlar WebSocket orqali real vaqtda keladi va halqali buferda saqlanadi — xotira cheklangan",
            ]),
            ("Tahlil", [
                "Swing high / low nuqtalarini aniqlash",
                "Double Top (M) va Double Bottom (W) naqshlari, har biri ishonchlilik bali bilan",
            ]),
            ("Signal", [
                "Bir xil signal qayta yuborilmasligi uchun SQLite’da dedup",
                "grammY orqali formatlangan Telegram xabari",
                "Zod bilan konfiguratsiya tekshiruvi, to‘g‘ri to‘xtash (graceful shutdown), Vitest testlari",
            ]),
        ],
        "arch": [
            ("Manba", ["Binance REST", "Binance WebSocket"]),
            ("Yadro", ["Candle store (ring buffer)", "Swing detector", "M / W detectorlar"]),
            ("Chiqish", ["SQLite dedup", "Telegram (grammY)", "Cron rejalashtiruvchi"]),
        ],
        "decisions": [
            ("Halqali bufer", "Har juftlik uchun faqat oxirgi N sham kerak. Halqali bufer xotirani qat’iy cheklaydi — bot haftalab ishlaganda ham o‘smaydi."),
            ("Signal — bir marta", "Bir naqsh bir necha sham davomida ko‘rinib turadi. SQLite’dagi dedup yozuvlari foydalanuvchiga bir xil signalni takror yubormaslikni kafolatlaydi."),
        ],
    },
    {
        "slug": "talim",
        "tag": "Ta’lim",
        "title": "Ta’lim loyihalari",
        "name": "Ta’lim loyihalari",
        "site": None,
        "site_label": "JLPT Master · Yuksalish avtotest",
        "role": "Full-stack",
        "summary": "Yapon tilini o‘rganish platformasi va o‘quv markazlari uchun haydovchilik imtihoni dasturi.",
        "points": [
            "JLPT Master: darslar, video, testlar, AI izohlar, Payme, QR kodli sertifikat",
            "Yuksalish avtotest: internetsiz ishlaydigan kiosk, 1 197 savol uch tilda, server bilan sinxronlash",
        ],
        "stack": ["NestJS", "Prisma", "BullMQ", "Socket.IO", "Electron", "React", "PostgreSQL"],
        "featured": False,
        "problem": "Ikki xil ta’lim muammosi. Birinchisi — o‘zbek tilida yapon tilini (JLPT N5 / N4) tizimli o‘rganish imkoniyati kam. Ikkinchisi — haydovchilik maktablarida test dasturi internetsiz ishlashi kerak, savollar esa markazlashgan holda yangilanishi kerak.",
        "my_role": "Ikkala loyihada ham backend va mijoz qismini qildim.",
        "features": [
            ("JLPT Master", [
                "Ketma-ket ochiladigan darslar: oldingi dars o‘tilmaguncha keyingisi yopiq",
                "Video darslar, testlar va natijalar",
                "AI orqali javoblarga izoh (bir nechta AI provayderi sozlanadi)",
                "Payme orqali to‘lov va obuna, QR kodli PDF sertifikat",
                "Push bildirishnomalar va real-vaqt (Socket.IO)",
            ]),
            ("Yuksalish avtotest", [
                "Electron ilova, kiosk rejimi: o‘quvchi chiqib keta olmaydi",
                "Internetsiz ishlaydi; savollar va rasmlar lokal nusxada",
                "1 197 savol uch tilda (o‘zbek lotin, kirill, rus), mavzular bo‘yicha",
                "Server bilan sinxronlash: faqat o‘zgargan mavzular tortiladi, natijalar navbatda kutib, tarmoq paydo bo‘lganda yuboriladi",
            ]),
        ],
        "arch": [
            ("JLPT Master", ["NestJS 11 + Prisma", "BullMQ + Redis", "S3 video", "Socket.IO"]),
            ("Avtotest", ["Electron + React", "Lokal ma’lumot qatlami", "NestJS sinxronlash serveri"]),
        ],
        "decisions": [
            ("Oflayn-birinchi avtotest", "Ilova ikki qatlamli ma’lumot bilan ishlaydi: o‘rnatilgan (faqat o‘qish) va yoziladigan qatlam. Natijalar “chiquvchi navbat”ga yoziladi va tarmoq bo‘lganda yuboriladi — internet uzilsa hech narsa yo‘qolmaydi."),
            ("Faqat o‘zgargan narsani yuklash", "Server manifestini lokal holat bilan solishtirib, faqat o‘zgargan mavzular yuklanadi — sekin internetli markazlar uchun muhim."),
        ],
    },
]

POSTS = [
    {
        "slug": "claude-code-kursi",
        "keywords": ["Claude Code", "Claude Code o‘zbek tilida", "Claude Code kursi", "Claude Code qanday ishlatiladi", "AI agent bilan dasturlash", "sun’iy intellekt dasturchi uchun", "CLAUDE.md", "MCP", "Dinmuhammad Qosimov"],
        "title": "Claude Code kursi: AI agentni professional darajada ishlatish",
        "excerpt": "Claude Code’ni chat kabi emas, agent sifatida ishlatish: agent sikli, kontekst, ruxsatlar, tekshirish, subagentlar, hooks, MCP va CI — rasmiy hujjatlarga tayangan bepul o‘zbekcha kurs.",
        "url": "https://dinmuhammad.uz/claude-code/",
        "cta": "Kursni ochish",
        "stats": [("16", "dars rejada"), ("3", "dars tayyor"), ("Bepul", "o‘zbek tilida")],
        "body": [
            "Ko‘p dasturchilar Claude Code’ni oddiy chat kabi ishlatadi: noaniq so‘rov yozadi, natijaga ishonadi, keyin xatolarni o‘zi tuzatadi. Muammo modelda emas — ish qanday tashkil qilinganida. Agent kodni o‘qiydi, buyruqlarni ishga tushiradi va natijaga qarab keyingi qadamni tanlaydi; bu boshqa ko‘nikma talab qiladi.",
            "Kurs agent qanday “o‘ylashidan” boshlanadi: kontekst yig‘ish, harakat va tekshirish sikli, token va kontekst oynasi, nega uzun sessiya sifatini yo‘qotadi. Keyin o‘rnatish va birinchi sessiya, so‘ng professional ish usuli: ruxsatlar va sandbox, CLAUDE.md va xotira, vazifani to‘g‘ri qo‘yish, tekshiriladigan maqsad, git va parallel sessiyalar, skills, subagentlar, hooks, MCP, plaginlar, CI va xavfsizlik.",
            "Har bir fakt Claude Code’ning rasmiy hujjatlaridan tekshirilgan, eskirgan maslahatlar alohida belgilangan. Darslarda qadamma-qadam sessiya misollari bor: qaysi asbob chaqirildi, qanday natija chiqdi, qayerda to‘xtatish kerak edi.",
            "Amaliy qismda yuklab olinadigan kichik loyiha va tekshiruv skripti bor: o‘quvchi bir xil vazifani noaniq va aniq so‘rov bilan bajarib, farqni o‘z ko‘zi bilan ko‘radi. “Tayyor” — da’vo emas, tekshiruv natijasi.",
        ],
    },
    {
        "slug": "kompyuter-qanday-ishlaydi",
        "keywords": ["kompyuter qanday ishlaydi", "kompyuter arxitekturasi o‘zbek tilida", "protsessor qanday ishlaydi", "tranzistor", "mantiqiy ventillar", "operatsion tizim", "boshlovchi dasturchi uchun", "CPU simulyator", "Dinmuhammad Qosimov"],
        "title": "Kompyuter qanday ishlaydi: tranzistordan Telegram botgacha",
        "excerpt": "Boshlovchi dasturchilar uchun animatsiyali darslik: 15 bob, interaktiv CPU simulyatori, 75 savolli testlar va 4 haftalik o‘quv rejasi — hammasi o‘zbek tilida.",
        "url": "https://dinmuhammad.uz/computer-qanday-ishlaydi/",
        "cta": "Darslikni ochish",
        "stats": [("15", "bob"), ("75", "test savoli"), ("4 hafta", "o‘quv rejasi")],
        "body": [
            "Ko‘p boshlovchi dasturchilar kod yozishni o‘rganadi, lekin bu kod kompyuterning ichida aslida nima qilishini bilmaydi. Nega dastur sekin? RAM va disk nima farqi bor? Protsessor “buyruqni bajaradi” deganda nima bo‘ladi? Bu darslik shu bo‘shliqni to‘ldiradi: eng pastki qatlamdan — tranzistordan — boshlab, siz yozgan Telegram bot serverda qanday ishlashigacha olib boradi.",
            "14 ta asosiy bob ketma-ket quriladi: ma’lumot qanday ifodalanadi, elektronika va tranzistor, mantiqiy ventillar, kompyuter arxitekturasi, protsessor va u buyruqni qanday bajarishi (Fetch–Decode–Execute), xotira, ona plata va shinalar, kirish-chiqish qurilmalari va GPU, operatsion tizim, dasturlash tilidan mashina kodigacha, tarmoq va internet. 15-qo‘shimcha bob esa amaliy: botni VPS’ga joylash — SSH, systemd va PM2, Docker, Nginx, HTTPS va kuzatuv.",
            "Darslik oddiy matn emas: har bir rasm animatsiya yoki interaktiv demo. Alohida mini CPU simulyatori bor — unda assembler kodini yozib, protsessor har bir buyruqni qanday olishi, o‘qishi va bajarishini qadamma-qadam kuzatish mumkin. Har bob oxirida 5 savolli test, umumiy 75 ta savol banki va flesh-karta rejimidagi 22 ta tekshiruv savoli bor.",
            "O‘rganishni tartibga solish uchun 4 haftalik o‘quv rejasi, har bobga topshiriq va qidiruvli atamalar lug‘ati qo‘shilgan. Texnik tomondan sayt tashqi kutubxonasiz, sof HTML, CSS va JavaScript; telefonda ham ishlaydi, o‘qilgan boblar va test natijalari brauzerda saqlanadi.",
        ],
    },
    {
        "slug": "system-design-15-case-studies",
        "keywords": ["system design", "tizim dizayni", "system design o‘zbek tilida", "system design darslik", "ChatGPT arxitekturasi", "YouTube arxitekturasi", "Dinmuhammad Qosimov"],
        "title": "15 ta mashhur tizim noldan: System Design darsligi",
        "excerpt": "ChatGPT, YouTube, Spotify, Google Docs va boshqa tizimlar qanday ishlaydi — eng sodda yechimdan bugungi arxitekturagacha, hisob-kitob va amaliy topshiriqlar bilan.",
        "url": "https://dinmuhammad.uz/15-case-studiesfo-software-engineers/",
        "cta": "Darslikni ochish",
        "stats": [("10", "tayyor dars"), ("10–20 ming", "so‘z har darsda"), ("15–35", "hisob-kitob har darsda")],
        "body": [
            "Tizim dizaynini o‘rganishdagi eng katta muammo — mavzular havoda qoladi: “kesh qo‘ying”, “navbat qo‘shing”. Nega aynan shu yerda, qancha foyda beradi, va evaziga nima yo‘qotiladi — bu savollar ko‘pincha javobsiz qoladi.",
            "Bu darslikda har bir dars bitta haqiqiy tizim atrofida qurilgan va bir xil yo‘ldan boradi: muammo va raqamlar, eng sodda ishlaydigan yechim, u qayerda sinadi, va o‘n to‘rt qadamlik evolyutsiya — har bir qadamda nima yutilgani va nima yo‘qotilgani bilan. Keyin ishonchlilik, xavfsizlik, iqtisod, intervyu savollari va amaliy topshiriq.",
            "Har bir darsning dizayni o‘sha mahsulotga o‘xshaydi: Spotify darsi pleylist kabi, Google Docs darsi hujjat kabi, YouTube darsi video sahifasi kabi. Hozir tayyor: ChatGPT, URL qisqartiruvchi, Redis, Twitter tasmasi, Reddit, Slack, WhatsApp, YouTube, Spotify va Google Docs.",
            "Amaliy qismda har bir dars uchun tayyor kod bor: simulyator yoki o‘lchov skripti va o‘quvchi to‘ldiradigan qism. Tekshiruvlar esa “ishladi” emas, raqam bilan: masalan, Google Docs darsida o‘zingiz yozgan operatsion transformatsiya 20 000 ta tasodifiy juftlik va yuzlab simulyatsiya bilan sinaladi.",
        ],
    },
    {
        "slug": "kodla",
        "keywords": ["JavaScript o‘zbek tilida", "JavaScript darslik", "JavaScript uz", "dasturlashni o‘rganish", "Kodla", "javascript.info o‘zbekcha", "DevOps o‘zbek tilida", "Dinmuhammad Qosimov"],
        "title": "Kodla: JavaScript’dan DevOps’gacha, o‘zbek tilida",
        "excerpt": "226 ta dars va 559 ta interaktiv kod maydonchasi — dasturlashni noldan, chuqur va o‘zbek tilida o‘rganish uchun.",
        "url": "https://dinmuhammad.uz/javascript-info/",
        "cta": "Kodla saytini ochish",
        "stats": [("226", "dars"), ("559", "interaktiv misol"), ("7", "qism")],
        "body": [
            "Kodla — web dasturlashni o‘zbek tilida noldan o‘rgatuvchi interaktiv sayt. JavaScript qismi javascript.info o‘quv dasturi tuzilishidan ilhomlangan, keyin esa backend, frontend va DevOps mavzulari bilan davom etadi.",
            "Saytning asosiy xususiyati — misollarni o‘qib qolmasdan, shu yerning o‘zida o‘zgartirib ishga tushirish mumkin: 559 ta kod maydonchasi natijani darhol ko‘rsatadi.",
            "Texnik tomondan sayt tashqi kutubxonasiz, sof HTML, CSS va JavaScript. Darslar alohida blok formatidagi fayllarda saqlanadi, kichik Node.js generator esa ulardan bir xil dizaynli sahifalar yasaydi — yangi mavzu qo‘shish bitta fayl yozishdan iborat.",
        ],
    },
    {
        "slug": "tizim-dizayni-kursi",
        "keywords": ["tizim dizayni kursi", "system design kursi", "mikroservislar", "modulli monolit", "keshlash", "sharding", "NestJS", "Dinmuhammad Qosimov"],
        "title": "Tizim dizayni kursi: 15 mavzu, ikki qatlam",
        "excerpt": "Mikroservislar, modulli monolit, keshlash, sharding, replikatsiya va boshqalar — har mavzu “Core” va chuqur “Deep/Senior” qatlami bilan, NestJS misollari bilan.",
        "url": "https://dinmuhammad.uz/system-design/",
        "cta": "Kursni ochish",
        "stats": [("15", "mavzu"), ("30", "dars"), ("NestJS", "misollar")],
        "body": [
            "Bu kurs arxitektura naqshlariga bag‘ishlangan. Har bir mavzu ikki qatlamda yozilgan: Core — mavzuni noldan tushunish (nega kerak, asosiy g‘oya, NestJS’da qanday qilinadi), va Deep — ichki mexanika, nozik holatlar va senior darajadagi tekshiruv ro‘yxati.",
            "Mavzular: mikroservislar, modulli monolit, hodisalarga asoslangan arxitektura, keshlash, yuklamani taqsimlash, sharding, replikatsiya, API gateway va boshqalar.",
            "Case-study darsligidan farqi: u yerda bitta tizim ichidagi qarorlar ko‘riladi, bu yerda esa naqshlarning o‘zi — ularni keyin istalgan loyihada qo‘llash uchun.",
        ],
    },
    {
        "slug": "tizim-dizayni-chuqur-kurs",
        "keywords": ["tizim dizayni", "system design", "operatsion tizim", "virtual xotira", "protsess va thread", "kompyuter arxitekturasi o‘zbek tilida", "Dinmuhammad Qosimov"],
        "title": "Tizim dizayni: kompyuterning o‘zidan boshlab",
        "excerpt": "Katta tizimlarni eng pastki qatlamdan o‘rganish: kompyuter anatomiyasi, operatsion tizim, protsess va thread, virtual xotira.",
        "url": "https://dinmuhammad.uz/sys_design_44/kurs/",
        "cta": "Kursni ochish",
        "stats": [("7", "dars hozircha"), ("PWA", "oflayn o‘qish")],
        "body": [
            "Ko‘p tizim dizayni kurslari to‘g‘ridan-to‘g‘ri serverlar va ma’lumotlar bazalaridan boshlaydi. Bu kurs bir qadam pastdan boshlaydi: kompyuterning o‘zi qanday ishlaydi, resurslar qayerda tugaydi, operatsion tizim nimani yashiradi.",
            "Hozircha ikki bo‘lim tayyor: kompyuter anatomiyasi (tizim yuragi, resurslar chegarasi, real rollar) va operatsion tizim (asosiy tushunchalar, protsess va thread, virtual xotira va izolyatsiya, tizim chaqiruvlari).",
            "Sayt sof HTML/CSS/JS, build jarayonisiz; o‘rnatib, internetsiz o‘qish mumkin (PWA).",
        ],
    },
]

# Rezyume sahifasi (/rezyume/). Loyihalar PROJECTS dan olinadi; "more" — alohida sahifasi yo'q loyihalar.
# Sahifa o'zgarsa, PDF'larni qayta yarating: node tools/rezyume-pdf.js
RESUME = {
    "headline": "Full-stack dasturchi · Node.js · NestJS · TypeScript · React · Next.js",
    "summary": "Backendga urg‘u bergan full-stack dasturchi. NestJS, Node.js va TypeScript’da yuklamaga chidamli, ishlab turgan tizimlar quraman: mikroservislar (gRPC, RabbitMQ), real-vaqt ilovalar (WebSocket), AI integratsiyalari va to‘lov tizimlari (Payme, Click, Uzum, Pay4Game, Trax, Paddle, Binance Pay). Frontend tomonda React va Next.js’da admin panellar, kabinetlar va saytlar qilaman. Ilovalarni AWS, DigitalOcean va VPS’larda joylab, yuritaman. Tizim dizayniga qiziqaman va shu mavzuda o‘zbek tilida kurslar yozaman.",
    "experience": [
        {
            "role": "Full-stack dasturchi (backendga urg‘u)",
            "company": "Devline",
            "period": "2025-yil oktyabr — hozirgacha",
            "items": [
                "NestJS va TypeScript’da mikroservis arxitekturali, ishlab turgan backend servislarni qurish va yetkazish.",
                "WebSocket asosida real-vaqt imkoniyatlar — bir vaqtda yuzlab ulanish bilan.",
                "Servislararo aloqa — gRPC va RabbitMQ; holat, kesh va geo-qidiruv — Redis’da.",
                "Tashqi xizmatlar integratsiyasi: to‘lov (Payme), SMS (Eskiz) va AI API’lar (OpenAI, Claude).",
                "Frontend: Next.js va React’da admin panellar, mijoz kabinetlari va veb-saytlar.",
                "Ilovalarni AWS va DigitalOcean’da joylash va yuritish; REST API’larni Swagger bilan to‘liq hujjatlashtirish.",
            ],
        },
    ],
    "education": [
        {
            "title": "System Design kursi",
            "place": "42.uz",
            "period": "Tugatilgan",
            "text": "Mentor: Azimjon Pulatov (Google SWE). Murakkab va masshtablanadigan tizimlar bo‘yicha chuqur amaliy bilim: taqsimlangan tizimlar, keshlash, yuklamani taqsimlash va sharding.",
        },
        {
            "title": "Full Stack dasturlash",
            "place": "Najot Ta’lim",
            "period": "2025-yil yanvar — dekabr",
            "text": "Node.js, React.js va zamonaviy veb-texnologiyalar bo‘yicha jadal, loyihaga asoslangan dastur.",
        },
    ],
    "languages": [("O‘zbek tili", "ona tili"), ("Tojik tili", "erkin (C2)"), ("Rus tili", "suhbat darajasi (B1)")],
    "soft": [
        "Loyihani to‘liq bir o‘zim olib borish — g‘oyadan ishga tushirishgacha",
        "AI agentlar bilan samarali ishlash (Claude Code, Antigravity): vazifani aniq qo‘yish va natijani tekshirish",
        "Tizimli tahlil va muammoni hal qilish",
        "Mijoz bilan to‘g‘ridan-to‘g‘ri ishlash: talabni texnik vazifaga aylantirish",
        "Jamoada moslashuvchan, hamkorlikda ishlash",
        "Yangi texnologiyalarni tez va mustaqil o‘rganish",
        "Kod tekshiruvi (code review) va texnik hujjatlar",
    ],
    "more": [
        {
            "name": "Najot Ta’lim — ichki ERP va tizimlar",
            "text": "Najot Ta’lim o‘quv markazining ichki ERP’si va bir nechta ichki tizimlari ustida ishlash.",
            "stack": [],
        },
        {
            "name": "X → Telegram AI yangiliklar quvuri",
            "text": "Tanlangan X (Twitter) moliya akkauntlaridan postlarni olib, OpenAI bilan tarjima qilib, Telegram kanalga joylaydigan avtomatik quvur. Jadval, kunlik hajm, manbalar, intervallar, promptlar va adminlar — hammasi bot orqali sozlanadi.",
            "stack": ["Node.js", "OpenAI API", "Telegram Bot API"],
        },
        {
            "name": "O‘quv markazi ERP",
            "text": "O‘qituvchi va o‘quvchi rollari bilan to‘liq o‘quv platformasi: darslar hujjat va video ko‘rinishida, himoyalangan pleyer orqali. Videoni brauzer kengaytmalari va boshqa keng tarqalgan usullar bilan yuklab olishdan himoyalaydigan qatlam.",
            "stack": ["NestJS", "React", "PostgreSQL"],
        },
        {
            "name": "Nasiya App",
            "text": "O‘zbekistonlik savdogarlarga nasiya savdosi va to‘lovlarini yuritishda yordam beradigan mobil ilovaning backend qismi.",
            "stack": ["NestJS", "PostgreSQL"],
        },
        {
            "name": "Medigo (AI, tibbiyot)",
            "text": "OpenAI API asosidagi chatbot: bemorlarga dastlabki yo‘l-yo‘riq va tezkor javob beradi, tibbiy so‘rovlarni qayta ishlashni avtomatlashtiradi.",
            "stack": ["NestJS", "OpenAI API"],
        },
        {
            "name": "Distriblink (Telegram bot)",
            "text": "Dilerlar va distribyutorlarni bog‘laydigan ko‘p tilli Telegram bot, Payme to‘lovi bilan.",
            "stack": ["Node.js", "Telegraf", "Payme"],
        },
    ],
}
