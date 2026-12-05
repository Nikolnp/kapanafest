import random
import base64
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

import requests
import streamlit as st

st.set_page_config(
    page_title="Коледният дух ни свързва | Plovdiv Connects",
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
        "game_title": "Игра: Коледният дух ни свързва",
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

def save_wish_to_github(wish_text: str, language: str) -> tuple[bool, str]:
    """Append an anonymous wish to data/wishes.json in the configured GitHub repo."""
    try:
        cfg = st.secrets.get("github", {})
        token = st.secrets.get("GITHUB_TOKEN", cfg.get("token", ""))
        repo = st.secrets.get("GITHUB_REPO", cfg.get("repo", ""))
        branch = st.secrets.get("GITHUB_BRANCH", cfg.get("branch", "main"))
        file_path = st.secrets.get("GITHUB_WISHES_PATH", "wishes.json")
    except Exception:
        return False, "GitHub Secrets are not configured."

    if not token or not repo or "/" not in repo:
        return False, "GitHub storage is not configured yet."

    api_url = f"https://api.github.com/repos/{repo}/contents/{quote(file_path, safe='/')}"
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    try:
        current = requests.get(api_url, headers=headers, params={"ref": branch}, timeout=15)
        sha = None
        if current.status_code == 200:
            file_info = current.json()
            sha = file_info.get("sha")
            raw = base64.b64decode(file_info.get("content", "")).decode("utf-8")
            wishes = json.loads(raw) if raw.strip() else []
        elif current.status_code == 404:
            wishes = []
        else:
            return False, f"GitHub read failed ({current.status_code})."

        wishes.append({
            "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "language": language,
            "wish": wish_text.strip(),
        })
        payload = {
            "message": "Add a community wish from Plovdiv Connects",
            "content": base64.b64encode(
                json.dumps(wishes, ensure_ascii=False, indent=2).encode("utf-8")
            ).decode("ascii"),
            "branch": branch,
        }
        if sha:
            payload["sha"] = sha
        saved = requests.put(api_url, headers=headers, json=payload, timeout=20)
        if saved.status_code in (200, 201):
            return True, "Saved to GitHub."
        try:
            api_message = saved.json().get("message", "")
        except ValueError:
            api_message = ""
        # Return GitHub's diagnostic message, but never include request headers or token.
        if saved.status_code == 403:
            if "protected branch" in api_message.lower():
                hint = " The target branch is protected; allow this write or use an unprotected branch."
            elif "resource not accessible" in api_message.lower():
                hint = " The token does not have sufficient repository permissions. Grant Contents: Read and write to this repository."
            elif "rate limit" in api_message.lower():
                hint = " GitHub API rate limit reached; wait and retry."
            else:
                hint = " Check token permissions, repository access, and branch protection."
        elif saved.status_code == 404:
            hint = " Check that the repository, branch, and wishes.json path exist and are accessible to the token."
        elif saved.status_code == 409:
            hint = " The file changed during the save. Retry the submission."
        else:
            hint = ""
        detail = f"GitHub save failed ({saved.status_code})."
        if api_message:
            detail += f" GitHub says: {api_message}."
        return False, detail + hint
    except requests.RequestException:
        return False, "Could not reach GitHub. Please try again."
    except (ValueError, KeyError, TypeError):
        return False, "The wishes file could not be read. Check data/wishes.json."


# Styling
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700;800&display=swap');
.stApp { background: linear-gradient(180deg,#fff8eb 0%,#fffdf8 45%,#f0fbf5 100%); color:#29231f; }
.block-container { max-width: 930px; padding-top: 1.1rem; padding-bottom: 3rem; }
h1,h2,h3 { font-family:'Playfair Display',Georgia,serif !important; color:#9e171c; }
p,li,div { font-family:'DM Sans',sans-serif; }
.hero { background:linear-gradient(120deg,#a80f1b 0%,#e02c32 48%,#bd7b20 100%); color:#fff8df; padding:1.65rem 1.4rem; border-radius:22px; text-align:center; box-shadow:0 12px 30px rgba(145,20,25,.18); border:1px solid rgba(255,255,255,.25); }
.hero h1 { color:#fff1c7 !important; font-size:2.55rem; margin-bottom:.2rem; text-shadow:0 2px 8px rgba(0,0,0,.15); }
.hero p { color:#fff8df; margin-bottom:0; font-size:1.05rem; }
.story-card { background:linear-gradient(110deg,#fff 0%,#fffaf0 100%); border:1px solid #f0dfc7; border-left:6px solid #d5a74c; border-radius:15px; padding:1rem 1.2rem; margin:.75rem 0; box-shadow:0 4px 14px rgba(80,40,20,.06); }
.challenge { background:linear-gradient(135deg,#fff7df 0%,#fff 55%,#e9f8ef 100%); border:2px solid #e8c77d; border-radius:20px; padding:1.4rem; text-align:center; box-shadow:0 8px 24px rgba(118,75,20,.08); }
.challenge h3 { margin-top:.3rem; color:#a51b22; }
[data-testid="stTabs"] button[aria-selected="true"] { color:#a51b22; border-bottom-color:#d6a542; }
div.stButton > button { border-radius:13px; font-weight:700; border:1px solid #b41c22; min-height:2.8rem; }
div.stButton > button[kind="primary"] { background:linear-gradient(90deg,#b51c22,#d24a2e); color:white; border:0; }
[data-testid="stProgressBar"] > div > div { background:linear-gradient(90deg,#1d8b63,#e0a832); }
[data-testid="stAlert"] { border-radius:14px; }
a { color:#a51b22 !important; font-weight:700; }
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
  <h1>🎄 {'Коледният дух ни свързва' if L == 'bg' else 'Plovdiv Connects'}</h1>
  <p>{t['tagline']}</p>
</div>
""", unsafe_allow_html=True)

st.write("")
st.write(t["intro"])
site_label = "🌐 Официален сайт на Капана" if L == "bg" else "🌐 Official Kapana website"
st.markdown(f"[**{site_label} — kapana.eu**](https://kapana.eu/)")

if market.exists():
    st.image(str(market), use_container_width=True, caption="Капана • Коледен базар / Kapana • Christmas Market")
if aerial.exists():
    with st.expander("🌃 " + ("Пловдив отвисоко" if L == "bg" else "Plovdiv from above")):
        st.image(str(aerial), use_container_width=True)
if video.exists():
    with st.expander("🎬 " + ("Празнично видео" if L == "bg" else "Holiday video")):
        st.video(str(video))

tabs = st.tabs([
    "🎲 " + ("Игра" if L == "bg" else "Game"),
    "💬 " + ("Разговор" if L == "bg" else "Conversation"),
    "📖 " + ("История" if L == "bg" else "Story"),

])

with tabs[0]:
    st.header(t["story_title"])
    for i, (heading, paragraph) in enumerate(t["story"], 1):
        st.markdown(f'<div class="story-card"><b>{i:02d} · {heading}</b><br>{paragraph}</div>', unsafe_allow_html=True)
    st.caption(t["story_note"])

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
    public_notice = ("Преди изпращане: пожеланието ще бъде записано в публичен GitHub файл. Не добавяй имена, телефони, имейли или друга лична информация."
                     if L == "bg" else
                     "Before submitting: your wish will be stored in a public GitHub file. Do not include names, phone numbers, email addresses or other personal information.")
    st.info("🔓 " + public_notice)
    if st.button(t["submit"], type="primary"):
        if wish.strip():
            ok, detail = save_wish_to_github(wish, L)
            if ok:
                st.success(t["thanks"])
                st.markdown(f"> {wish.strip()}")
            else:
                st.error(("Пожеланието не беше записано. Провери GitHub Secrets и разрешенията на токена. " if L == "bg" else "The wish was not saved. Check GitHub Secrets and token permissions. ") + detail)
        else:
            st.warning("Моля, напиши кратко пожелание." if L == "bg" else "Please write a short wish.")

st.divider()
st.markdown("**🔓 Open source • Отворен код**")
if L == "bg":
    st.caption("Това е обществен open-source проект. Съдържанието и публикуваните пожелания в хранилището са публично достъпни и могат да бъдат разглеждани от всеки. Не изпращайте лични или чувствителни данни. Кодът е предоставен под MIT лиценз.")
else:
    st.caption("This is a community open-source project. The content and wishes published in the repository are public and viewable by anyone. Do not submit personal or sensitive data. The code is released under the MIT License.")
st.caption(t["footer"])
st.caption("💛 Friendship • Love • Family • Community • Identity")
