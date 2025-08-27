from telegraph import Telegraph

QUESTIONS = """
<b> 🤔 Eng ko'p so'raladigan savollar ro'yhati:

1. Ustozlarning malakasi qanday?
2. Kursda sertifikat beriladimi?
3. Sertifikatni qanday imtiyozlari mavjud?
4. Bitirgandan keyin ishga kirishga garantiya bormi?  
5. Sharoitlar talabga javob beradimi?</b>  

Javoblarini bilish uchun pasdagi kno'pkani bosing 

/quiz_1
/quiz_2
/quiz_3
/quiz_4
/quiz_5

"""

ANSWER_1 = """
Bizning ustozlarimiz o‘z sohasida tajribali va yuqori malakaga ega mutaxassislardir. Ular ko‘plab muvaffaqiyatli loyihalar amalga oshirgan hamda talabalarga o‘z bilimlarini tushunarli va samarali tarzda yetkazib bera olishadi.
"""

ANSWER_2 = """
Ha, kursni muvaffaqiyatli tamomlagan barcha talabalar xalqaro va mahalliy me'yorlarga mos sertifikatga ega bo‘lishadi
"""

ANSWER_3 = """
Sertifikat ko‘plab IT-kompaniyalar tomonidan tan olinadi va sizning bilim va ko‘nikmalaringizni tasdiqlaydi. Bu ishga joylashish jarayonida katta ustunlik bo‘lib xizmat qilishi mumkin.
"""

ANSWER_4 = """
Biz o‘z talabalarimizga sifatli bilim va ko‘nikmalarni berishga kafolat beramiz. Shuningdek, bizning hamkor kompaniyalarimiz bilan ishga joylashishga yordam beramiz. Ammo kafolatli ish joyi individual natijalar va sa’y-harakatlarga bog‘liq bo‘ladi.
"""

ANSWER_5 = """
Ha, darslar zamonaviy texnologiyalar bilan jihozlangan qulay o‘quv muhitida o‘tadi. Talabalar uchun barcha kerakli sharoitlar, jumladan, kompyuterlar, internet va qulay o‘quv materiallari taqdim etiladi.
"""

savol = """
<b>TOP 5 SAVOLLAR:
"1. Ustozlar malakasi qanday?"
"2. Keyinchalik tilni mukammal o'rgana oladimi?"
"3. Boshqa o'quv markazlardan nima farqi bor?"
"4. Nechi yildan beri dars berasizlar?"
"5. Qancha vaqt o'qiydi?</b>

Javobnlarni bilish uchun pastdagi kamandani bosina!
/quiz
"""

quiz = """
1. Oliy ma'lumotli 4-5 yil tajribali
2. Tilni mukammal o'rgana oladi va sertifikat ham beriladi
3. Farqi bu biz o'qituvchilarimiz tajribasi va mukammal dars o'rgatish usuli
4. 5-6 yildan
5. Harakatdan to'xtamasa 1,5-2 yilda til sertifikatini qo'lga kirita oladi
"""

telegraph = Telegraph()
telegraph.create_account(short_name="@play_geym_bot")

response = telegraph.create_page(
    # title="Top 5 savollar",
    # content=[
    # {
    # "tag":"h3",
    # "children":["1. Ustozlar malakasi qanday?"]
    # },
    # {
    # "tag":"p",
    # "children":[" 1. Oliy ma'lumotli 4-5 yil tajribali"]
    # },
    # {
    # "tag":"h3",
    # "children":["2. Keyinchalik tilni mukammal o'rgana oladimi?"]
    # },
    # {
    # "tag":"p",
    # "children":[" 2. Tilni mukammal o'rgana oladi va sertifikat ham beriladi"]
    # },
    # {
    # "tag":"h3",
    # "children":["3. Boshqa o'quv markazlardan nima farqi bor?"]
    # },
    # {
    # "tag": "p",
    # "children": [" 3. Farqi bu biz o'qituvchilarimiz tajribasi va mukammal dars o'rgatish usuli"]

    # },
    # {
    # "tag":"h3",
    # "children":["4. Nechi yildan beri dars berasizlar?"]
    # },
    # {
    # "tag":"p",
    # "children":["4. 5-6 yildan"]
    # },
    # {
    # "tag": "h3",
    # "children": ["Qancha vaqt o'qiydi?"]
    # },
    # {
    # "tag": "p",
    # "children": ["5. Harakatdan to'xtamasa 1,5-2 yilda til sertifikatini qo'lga kirita oladi"]
    # },
    # {
    # "tag": "a",
    # "attrs":{"href": "https://t.me"} ,
    # "children": ["Vidio korish"]
    # }
    # ],
    # author_url="https://yutub.me/@play_geym_bot",
    # author_name="Jaloliddin Bot",

    title="Vidio",
    html_content="""
 <h3>Savol</h3>
 <a href="https://www.youtube.com/wotch?v=cj6_L8iDOyw">
    <img src="https://img/youtube.com/vi/cj6L8iDOyw/o.jpg" alt="Youtube video" />
    Vidioni korish
 </a>   
 """,
    author_url="https://yutub.me/",
    author_name="https://testdriven.io/blog/built-in-prmission-classes-drf/"
)
TELEGRAPH_LINK = f"<a href='{response['url']}'>Eng ko'p so'raladigan savollar.</a>"
