"""Surah and para names, with each one's verified position in the scanned pages."""
import json, sys
S = sys.argv[1]
NAMES = """Al-Fatihah|الفاتحة
Al-Baqarah|البقرة
Aal-Imran|آل عمران
An-Nisa|النساء
Al-Ma'idah|المائدة
Al-An'am|الأنعام
Al-A'raf|الأعراف
Al-Anfal|الأنفال
At-Tawbah|التوبة
Yunus|يونس
Hud|هود
Yusuf|يوسف
Ar-Ra'd|الرعد
Ibrahim|إبراهيم
Al-Hijr|الحجر
An-Nahl|النحل
Bani Isra'il (Al-Isra)|بني إسرائيل
Al-Kahf|الكهف
Maryam|مريم
Ta-Ha|طه
Al-Anbiya|الأنبياء
Al-Hajj|الحج
Al-Mu'minun|المؤمنون
An-Nur|النور
Al-Furqan|الفرقان
Ash-Shu'ara|الشعراء
An-Naml|النمل
Al-Qasas|القصص
Al-Ankabut|العنكبوت
Ar-Rum|الروم
Luqman|لقمان
As-Sajdah|السجدة
Al-Ahzab|الأحزاب
Saba|سبأ
Fatir|فاطر
Ya-Sin|يس
As-Saffat|الصافات
Sad|ص
Az-Zumar|الزمر
Al-Mu'min (Ghafir)|المؤمن
Ha-Mim As-Sajdah (Fussilat)|حم السجدة
Ash-Shura|الشورى
Az-Zukhruf|الزخرف
Ad-Dukhan|الدخان
Al-Jathiyah|الجاثية
Al-Ahqaf|الأحقاف
Muhammad|محمد
Al-Fath|الفتح
Al-Hujurat|الحجرات
Qaf|ق
Adh-Dhariyat|الذاريات
At-Tur|الطور
An-Najm|النجم
Al-Qamar|القمر
Ar-Rahman|الرحمن
Al-Waqi'ah|الواقعة
Al-Hadid|الحديد
Al-Mujadilah|المجادلة
Al-Hashr|الحشر
Al-Mumtahanah|الممتحنة
As-Saff|الصف
Al-Jumu'ah|الجمعة
Al-Munafiqun|المنافقون
At-Taghabun|التغابن
At-Talaq|الطلاق
At-Tahrim|التحريم
Al-Mulk|الملك
Al-Qalam|القلم
Al-Haqqah|الحاقة
Al-Ma'arij|المعارج
Nuh|نوح
Al-Jinn|الجن
Al-Muzzammil|المزمل
Al-Muddaththir|المدثر
Al-Qiyamah|القيامة
Ad-Dahr (Al-Insan)|الدهر
Al-Mursalat|المرسلات
An-Naba|النبأ
An-Nazi'at|النازعات
Abasa|عبس
At-Takwir|التكوير
Al-Infitar|الانفطار
Al-Mutaffifin|المطففين
Al-Inshiqaq|الانشقاق
Al-Buruj|البروج
At-Tariq|الطارق
Al-A'la|الأعلى
Al-Ghashiyah|الغاشية
Al-Fajr|الفجر
Al-Balad|البلد
Ash-Shams|الشمس
Al-Layl|الليل
Ad-Duha|الضحى
Al-Inshirah|الانشراح
At-Tin|التين
Al-Alaq|العلق
Al-Qadr|القدر
Al-Bayyinah|البينة
Az-Zalzalah|الزلزال
Al-Adiyat|العاديات
Al-Qari'ah|القارعة
At-Takathur|التكاثر
Al-Asr|العصر
Al-Humazah|الهمزة
Al-Fil|الفيل
Quraysh|قريش
Al-Ma'un|الماعون
Al-Kawthar|الكوثر
Al-Kafirun|الكافرون
An-Nasr|النصر
Al-Lahab|اللهب
Al-Ikhlas|الإخلاص
Al-Falaq|الفلق
An-Nas|الناس""".split("\n")
PARAS = "الم|سيقول|تلك الرسل|لن تنالوا|والمحصنات|لا يحب الله|وإذا سمعوا|ولو أننا|قال الملأ|واعلموا|يعتذرون|وما من دابة|وما أبرئ|ربما|سبحان الذي|قال ألم|اقترب للناس|قد أفلح|وقال الذين|أمن خلق|اتل ما أوحي|ومن يقنت|وما لي|فمن أظلم|إليه يرد|حم|قال فما خطبكم|قد سمع الله|تبارك الذي|عم".split("|")
PSTART = [2]+[29+28*i for i in range(18)]+[533,559,587,613,641,667,697,727,757,787,819]
assert len(NAMES) == 114 and len(PARAS) == len(PSTART) == 30

geom = {n: (t, h) for n, _, t, h in json.load(open(f"{S}/geom.json"))}
assert len(geom) == 847
hits = [(n, y) for n, y, _ in json.load(open(f"{S}/hits.json"))]
pos = sorted(hits + [(2, None), (3, None), (260, 252)], key=lambda x: (x[0], x[1] or 0))
assert len(pos) == 114 and pos[8][0] == 260 and pos[27][0] == 537 and pos[113][0] == 848
def off(n, y):
    if y is None: return 0
    t, h = geom[n]; v = t + (y - 52) / 834 * h
    return 0 if v < .1 else round(v, 3)
surahs = [[*nm.split("|"), n, off(n, y)] for nm, (n, y) in zip(NAMES, pos)]
paras = [["Para %d" % (i + 1), a, p, 0] for i, (a, p) in enumerate(zip(PARAS, PSTART))]
