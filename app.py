import random
from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="Пловдив ни свързва | Plovdiv Connects",
    page_icon="🎄",
    layout="centered",
    initial_sidebar_state="collapsed",
)

ASSETS = Path(__file__).parent / "assets"

TEXT = {
    "bg": {
        "tagline": "Малка коледна игра за големи човешки връзки",
        "intro": "Коледният базар е повече от светлини, подаръци и вкусна храна. Той е място, където непознати могат да станат приятели, семействата да създадат спомени, а градът да усети силата на общността.",
        "story_title": "Една зимна история от Пловдив",
        "story": [
            ("Срещата", "В една студена декемврийска вечер Мила пристигна на Коледния базар в Капана. Тя познаваше града, но тази година ѝ липсваше нещо — усещането, че принадлежи към общност."),
            ("Непознатият", "До щанда с топъл чай стоеше Алекс — нов жител на Пловдив. Той се опитваше да разбере коя е най-хубавата улица за разходка. Мила му предложи да открият заедно."),
            ("Малък жест", "По пътя срещнаха възрастен човек, който изпусна ръкавиците си. Алекс ги вдигна, а тримата започнаха разговор. Оказа се, че човекът пази истории за стария Пловдив и с радост ги споделя."),
            ("Семейството", "На следващия ден Мила доведе брат си и родителите си. Алекс покани свои приятели. Заедно украсиха малка елха с пожелания — за здраве, смелост, приятелство и повече време един за друг."),
            ("Общността", "Скоро около елхата се събраха още хора — местни жители, гости на града, деца и творци от базара. Всеки добави по една идея как Пловдив да стане по-гостоприемен."),
            ("Домът", "Когато светлините заблестяха, Мила разбра, че домът не е само мястото, където живееш. Домът е и хората, с които споделяш време, грижа, истории и надежда."),
            ("Твоят край", "Историята не свършва тук. Тя продължава с всеки разговор, подадена ръка и ново приятелство. Следващата глава може да бъде написана от теб."),
        ],
        "game_title": "Игра: Пловдив ни свързва",
        "game_intro": "Изтегли карта, изпълни предизвикателството самостоятелно или с приятел и отбележи, когато си готов/а. Не е състезание — целта е да се свържем.",
        "how_title": "Как се играе",
        "how": [
            "Избери език — български или English.",
            "Натисни „Изтегли предизвикателство“ или разгледай картите една по една.",
            "Изпълни задачата на базара или на удобно и безопасно място наблизо.",
            "Покани друг човек да се включи, но винаги уважавай личното му пространство.",
            "Отбележи задачата като изпълнена. Опитай поне 3 предизвикателства.",
            "Накрая сподели едно добро пожелание за Пловдив.",
        ],
        "cards_title": "Карти за свързване",
        "draw": "🎲 Изтегли предизвикателство",
        "done": "✓ Изпълних го",
        "next": "Следваща карта →",
        "reset": "Започни отначало",
        "progress": "Твоят напредък",
        "completed": "изпълнени предизвикателства",
        "prompt": "Помисли и сподели",
        "closing_title": "Остави пожелание за Пловдив",
        "closing": "Какво добро искаш да се случи в нашия град през новата година?",
        "placeholder": "Напиши своето пожелание…",
        "submit": "Запази пожеланието на екрана",
        "thanks": "Благодарим! Нека добрите идеи се превръщат в действия. 💛",
        "footer": "Създадено за Коледен базар Капана • Пловдив • 4–27 декември 2026 г.",
        "story_note": "Героите и случките са художествена измислица, вдъхновена от духа на Пловдив.",
        "safe": "Участието е доброволно. Не споделяй лични данни, не снимай хора без съгласие и избирай безопасни, достъпни места.",
    },
    "en": {
        "tagline": "A little holiday game for meaningful human connections",
        "intro": "A Christmas market is more than lights, gifts and delicious food. It is a place where strangers can become friends, families can make memories, and a city can feel the strength of its community.",
        "story_title": "A Winter Story from Plovdiv",
        "story": [
            ("The meeting", "On a cold December evening, Mila arrived at the Kapana Christmas Market. She knew the city, but this year something was missing — the feeling of belonging to a community."),
            ("A stranger", "By the warm tea stall stood Alex, a new resident of Plovdiv. He was trying to find the nicest street for a walk. Mila suggested they explore together."),
            ("A small kindness", "On their way, they met an older man who had dropped his gloves. Alex picked them up, and the three began to talk. The man had stories about old Plovdiv and was happy to share them."),
            ("Family", "The next day Mila brought her brother and parents. Alex invited his friends. Together they decorated a little tree with wishes — for health, courage, friendship and more time for one another."),
            ("Community", "Soon more people gathered around the tree — local residents, visitors, children and market makers. Everyone added an idea for making Plovdiv more welcoming."),
            ("A sense of home", "As the lights came on, Mila realised that home is not only the place where you live. Home is also the people with whom you share time, care, stories and hope."),
            ("Your ending", "The story does not end here. It continues with every conversation, helping hand and new friendship. You can write the next chapter."),
        ],
        "game_title": "Game: Plovdiv Connects",
        "game_intro": "Draw a card, complete the challenge alone or with a friend, and mark it as done. This is not a competition — the goal is to connect.",
        "how_title": "How to play",
        "how": [
            "Choose your language — Bulgarian or English.",
            "Tap “Draw a challenge” or browse the cards one by one.",
            "Complete the task at the market or in a comfortable, safe place nearby.",
            "Invite someone to join, while always respecting their personal space.",
            "Mark the task as complete. Try at least 3 challenges.",
            "Finish by sharing one kind wish for Plovdiv.",
        ],
        "cards_title": "Connection cards",
        "draw": "🎲 Draw a challenge",
        "done": "✓ I did it",
        "next": "Next card →",
        "reset": "Start again",
        "progress": "Your progress",
        "completed": "challenges completed",
        "prompt": "Think and share",
        "closing_title": "Leave a wish for Plovdiv",
        "closing": "What good thing would you like to see happen in our city in the new year?",
        "placeholder": "Write your wish…",
        "submit": "Show my wish",
        "thanks": "Thank you! May good ideas turn into action. 💛",
        "footer": "Created for Kapana Christmas Market • Plovdiv • 4–27 December 2026",
        "story_note": "The characters and events are fictional, inspired by the spirit of Plovdiv.",
        "safe": "Taking part is voluntary. Do not share personal data, photograph people without consent, or choose unsafe or inaccessible places.",
    }
}

CHALLENGES = {
    "bg": [
        ("Намери общо нещо", "Запознай се с някого и открийте три неща, които харесвате и двамата."),
        ("Пловдив през моите очи", "Кажи на някого кое е любимото ти място в Пловдив и защо."),
        ("Коледно пожелание", "Подари искрено празнично пожелание на човек, който участва в базара."),
        ("История между поколенията", "Попитай по-възрастен човек за негов спомен от Коледа в Пловдив."),
        ("Малък жест", "Направи нещо мило — задръж врата, помогни с покупка или благодари на някого."),
        ("Открий твореца", "Разговори се с местен творец или търговец и научи как е създаден един продукт."),
        ("Една обща снимка", "Попитай приятел или близък дали иска да направите празнична снимка за спомен."),
        ("Мечта за града", "Попитай някого каква нова идея би направила Пловдив по-добро място за живеене."),
        ("Без телефон за 10 минути", "Прибери телефона и проведи истински разговор с човек до теб."),
        ("Верига на благодарността", "Кажи за какво си благодарен/на и покани другия да сподели."),
        ("Екипно предизвикателство", "С приятел измислете кратък коледен поздрав или жест за вашата група."),
        ("Покани някого", "Покани приятел, съсед или колега на разходка из базара."),
    ],
    "en": [
        ("Find something in common", "Meet someone and discover three things you both enjoy."),
        ("Plovdiv through my eyes", "Tell someone which place in Plovdiv you love most and why."),
        ("A holiday wish", "Offer a sincere holiday wish to someone taking part in the market."),
        ("A story across generations", "Ask an older person to share a Christmas memory from Plovdiv."),
        ("A small act of kindness", "Do something thoughtful — hold a door, help with a purchase or thank someone."),
        ("Meet a maker", "Talk to a local maker or seller and learn how one of their products is made."),
        ("A shared photo", "Ask a friend or loved one if they would like to take a festive photo together."),
        ("A dream for the city", "Ask someone what idea would make Plovdiv a better place to live."),
        ("Ten minutes without a phone", "Put your phone away and have a real conversation with someone nearby."),
        ("A gratitude chain", "Share one thing you are grateful for and invite the other person to share."),
        ("A team challenge", "With a friend, invent a short holiday greeting or gesture for your group."),
        ("Invite someone", "Invite a friend, neighbour or colleague to explore the market with you."),
    ],
}

QUESTIONS = {
    "bg": [
        ("Какво означава за теб да принадлежиш към дадена общност?", "Сподели личен пример."),
        ("Кой човек те е научил на нещо важно за приятелството?", "Разкажи какво си научил/а."),
        ("Кой е твоят най-топъл зимен спомен?", "Опиши го с три думи."),
        ("Какво прави Пловдив специален за теб?", "Сподели място, човек или преживяване."),
        ("Как показваш обич и грижа към семейството си?", "Дай малък пример."),
        ("Какво можеш да направиш, за да се чувства нов човек добре дошъл?", "Предложи конкретен жест."),
    ],
    "en": [
        ("What does belonging to a community mean to you?", "Share a personal example."),
        ("Who taught you something important about friendship?", "Tell us what you learned."),
        ("What is your warmest winter memory?", "Describe it in three words."),
        ("What makes Plovdiv special to you?", "Share a place, person or experience."),
        ("How do you show love and care to your family?", "Give a small example."),
        ("What could you do to help a newcomer feel welcome?", "Suggest one practical gesture."),
    ],
}

# Styling
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700;800&display=swap');
.stApp { background: #fffaf3; color: #29231f; }
.block-container { max-width: 900px; padding-top: 1.4rem; padding-bottom: 3rem; }
h1, h2, h3 { font-family: 'Playfair Display', Georgia, serif !important; color: #9e171c; }
p, li, div { font-family: 'DM Sans', sans-serif; }
.hero { background: linear-gradient(135deg,#bd151b,#8e1018); color: #fff8df; padding: 1.5rem; border-radius: 20px; text-align:center; }
.hero h1 { color:#fff1c7 !important; font-size:2.5rem; margin-bottom:.2rem; }
.hero p { color:#fff8df; margin-bottom:0; }
.story-card { background:#fff; border:1px solid #f0dfc7; border-left:6px solid #d5a74c; border-radius:14px; padding:1rem 1.2rem; margin:.7rem 0; box-shadow:0 3px 12px rgba(80,40,20,.05); }
.challenge { background:#fff; border:2px solid #e8c77d; border-radius:18px; padding:1.3rem; text-align:center; }
.challenge h3 { margin-top:.3rem; }
.small-note { color:#76685c; font-size:.88rem; }
div.stButton > button { border-radius:12px; font-weight:700; border:1px solid #b41c22; }
div.stButton > button[kind="primary"] { background:#b51c22; color:white; }
[data-testid="stProgressBar"] > div > div { background:#b51c22; }
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

lang = st.sidebar.radio("Език / Language", ["Български", "English"], horizontal=True)
L = "bg" if lang == "Български" else "en"
t = TEXT[L]

poster = ASSETS / "kapana_poster.png"
market = ASSETS / "kapana_market.webp"
aerial = ASSETS / "plovdiv_aerial.webp"
video = ASSETS / "holiday_video.mp4"

if poster.exists():
    st.image(str(poster), use_container_width=True)

st.markdown(f"""
<div class="hero">
  <h1>🎄 {'Пловдив ни свързва' if L == 'bg' else 'Plovdiv Connects'}</h1>
  <p>{t['tagline']}</p>
</div>
""", unsafe_allow_html=True)

st.write("")
st.write(t["intro"])

if market.exists():
    st.image(str(market), use_container_width=True, caption="Капана • Коледен базар / Kapana • Christmas Market")

tabs = st.tabs([
    "📖 " + ("История" if L == "bg" else "Story"),
    "🎲 " + ("Игра" if L == "bg" else "Game"),
    "💬 " + ("Разговор" if L == "bg" else "Conversation"),
])

with tabs[0]:
    st.header(t["story_title"])
    for i, (heading, paragraph) in enumerate(t["story"], 1):
        st.markdown(f'<div class="story-card"><b>{i:02d} · {heading}</b><br>{paragraph}</div>', unsafe_allow_html=True)
    st.caption(t["story_note"])
    if aerial.exists():
        st.image(str(aerial), use_container_width=True, caption="Пловдив през зимата / Plovdiv in winter")
    if video.exists():
        with st.expander("🎬 " + ("Виж празничното видео" if L == "bg" else "Watch the holiday video")):
            st.video(str(video))

with tabs[1]:
    st.header(t["game_title"])
    st.write(t["game_intro"])
    with st.expander("ℹ️ " + t["how_title"], expanded=True):
        for step in t["how"]:
            st.markdown(f"- {step}")
    st.divider()

    if "completed" not in st.session_state:
        st.session_state.completed = set()
    if "current_challenge" not in st.session_state:
        st.session_state.current_challenge = 0

    challenges = CHALLENGES[L]
    idx = st.session_state.current_challenge % len(challenges)
    title, description = challenges[idx]
    st.markdown(f'<div class="challenge"><div>🎁 {idx+1} / {len(challenges)}</div><h3>{title}</h3><p>{description}</p></div>', unsafe_allow_html=True)
    st.write("")
    c1, c2 = st.columns(2)
    with c1:
        if st.button(t["draw"], type="primary", use_container_width=True):
            st.session_state.current_challenge = random.randrange(len(challenges))
            st.rerun()
    with c2:
        if st.button(t["done"], use_container_width=True, disabled=idx in st.session_state.completed):
            st.session_state.completed.add(idx)
            st.rerun()
    if st.button(t["next"], use_container_width=True):
        st.session_state.current_challenge = (idx + 1) % len(challenges)
        st.rerun()

    done = len(st.session_state.completed)
    st.subheader(t["progress"])
    st.progress(done / len(challenges))
    st.write(f"**{done} / {len(challenges)}** {t['completed']}")
    if done == len(challenges):
        st.success("🎉 " + ("Браво! Ти създаде много нови връзки!" if L == "bg" else "Wonderful! You helped create new connections!"))
    if st.button(t["reset"]):
        st.session_state.completed = set()
        st.session_state.current_challenge = 0
        st.rerun()
    st.info(t["safe"])

with tabs[2]:
    st.header(t["prompt"])
    qset = QUESTIONS[L]
    for i, (q, prompt) in enumerate(qset):
        with st.expander(f"💬 {q}"):
            st.write(prompt)
    st.divider()
    st.subheader(t["closing_title"])
    st.write(t["closing"])
    wish = st.text_area(t["placeholder"], max_chars=300, key=f"wish_{L}")
    if st.button(t["submit"], type="primary"):
        if wish.strip():
            st.success(t["thanks"])
            st.markdown(f"> {wish.strip()}")
        else:
            st.warning("Моля, напиши кратко пожелание." if L == "bg" else "Please write a short wish.")

st.divider()
st.caption(t["footer"])
st.caption("💛 Friendship • Love • Family • Community • Identity")
