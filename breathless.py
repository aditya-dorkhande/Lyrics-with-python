import time
import sys
import random
try:
    from colorama import init as _init_colorama
    _init_colorama()
except Exception:
    pass

lyrics = """00:00:00
Breathless.... Song Hai Junoon !... 

00:00:03
Code By Aditya dorkhande

00:00:12
[Sangeet]

00:00:14
Koi jo mila to mujhe aisa lagta tha

00:00:17
Jaise meri saari duniya mein geeton ki rut

00:00:19
Aur rangon ki barkhaayein, khushboo ki aandhi hai mehki

00:00:21
Hui si ab saari fizaayein, behki hui si ab

00:00:24
Saari hawaayein, khoi hui si ab saari dishaayein

00:00:27
Badli hui si ab saari adaayein, jaagi umange

00:00:30
Dhadak raha hai dil, saanson mein toofaan, hothon

00:00:33
Pe raag hai, aankhon mein sapne, sapnon mein beete

00:00:35
Hue saare woh lamhe jab koi aaya tha, nazron pe

00:00:38
Chhaya tha, dil mein samaya tha, kaise main bataun

00:00:40
Tumhe kaisa use paaya tha, pyaar se chehre

00:00:42
Pe bikhri jo zulfein to aisa lagta tha jaise

00:00:44
Ghane ke peeche ek os mein dhula hua phool khila ho

00:00:47
Jaise baadal mein ek chaand chhupa ho aur jhaank raha

00:00:50
Ho, jaise raat ke parde mein ek savera roshan

00:00:53
Roshan, aankhon mein sapnon ka saagar jismein

00:00:56
Prem sitaaron ki chaadar jaise jhalak rahi hai

00:00:59
Lehron lehron baat kare to jaise moti barse

00:01:02
Jaise kahin chaandi ki paayal goonje, jaise kahin

00:01:05
Sheeshe ke jaam gire aur jhan se toot jaayein, jaise koi

00:01:08
Chhup ke sitaar bajaaye, jaise koi chaandni raat

00:01:11
Bulaaye, jaise koi haule se paas bulaaye, kaise meethi

00:01:14
Baat thi woh, kaisi mulaaqaat thi woh jab maine

00:01:16
Jaana tha nazron se kaise pighalte hain dil aur

00:01:19
Zubaan bataati hai kaise manzil aur kaise utarta hai

00:01:22
Chaand zameen par, kaise kabhi lagta hai swarg ka

00:01:24
To bas hai yahin par, usne bataya mujhe aur

00:01:27
Samjhaya mujhe, hum jo mile hain humein aise

00:01:29
Hi milna tha, gul jo khile unhein aise hi

00:01:31
Khilna tha, janmon ke bandhan, janmon ke rishte

00:01:34
Hain jab hum mein to hum yahin milte hain gaanon

00:01:36
Mein mere, jaise shahad se khulne lage khwaabon

00:01:38
Ke jaise aankhon mein khulne lage khwaabon ki

00:01:40
Duniya bhi kitni haseen aur kaisi rangeen thi

00:01:43
Khwaabon ki duniya jo kehne ko thi par kahin bhi

00:01:46
Nahin thi, khwaab jo toote mere, aankh jo khuli

00:01:48
Meri, hosh jo aaya mujhe, maine dekha jaate hue woh

00:01:50
Jo kabhi aaya tha, nazron pe chhaya tha, dil mein

00:01:53
Samaya tha, ja raha hai aur dil mera hai ab

00:01:55
Tanha tanha, na to koi aur na koi tamanna hai

00:01:59
Na koi, mere din jo meri raat hai unmein

00:02:02
Sirf aansu hain, unmein sirf dil ki ranj ki

00:02:04
Baatein aur meri yaad hai, mera ab koi nahin

00:02:07
Main aur khoye hue pyaar ki yaad hai, main aur

00:02:09
Khoye hue pyaar ki yaad hai, main aur khoye hue

00:02:12
Pyaar ki yaad hai"""

def parse_timestamp(timestamp: str) -> float:
    hours, minutes, seconds = map(int, timestamp.split(':'))
    return hours * 3600 + minutes * 60 + seconds

entries = []
current_timestamp = None
for line in lyrics.splitlines():
    stripped = line.strip()
    if not stripped:
        continue

    if stripped.count(":") == 2 and len(stripped) == 8 and all(part.isdigit() for part in stripped.split(':')):
        current_timestamp = parse_timestamp(stripped)
        continue

    if current_timestamp is None:
        continue

    entries.append((current_timestamp, stripped))
    current_timestamp = None

start_time = time.time()
# ANSI color palette (will work on most terminals; colorama helps on Windows)
COLORS = [
    "\033[91m", "\033[92m", "\033[93m", "\033[94m", "\033[95m", "\033[96m",
    "\033[97m", "\033[1;91m", "\033[1;92m", "\033[1;94m"
]
RESET = "\033[0m"

# punctuation / emoji settings
PUNCT_PROBS = [
    (",", 0.12),
    (".", 0.06),
    ("!", 0.03),
    ("...", 0.02),
    ("—", 0.02),
]
EMOJIS = ["💖", "🎶", "🌙", "✨", "🌸", "😢", "🔥", "🌈", "🎵", "🤍"]
EMOJI_PROB = 0.18

def inject_punctuation(word: str) -> str:
    # don't add punctuation if word already ends with one
    if word and word[-1] in ",.!?…—;:\"'":
        return word
    r = random.random()
    acc = 0.0
    for punct, prob in PUNCT_PROBS:
        acc += prob
        if r < acc:
            return word + punct
    return word

def choose_emoji(line: str) -> str | None:
    # add emoji based on keywords, otherwise random small chance
    lowered = line.lower()
    if any(k in lowered for k in ("pyaar", "dil", "love", "prem")):
        return random.choice(["💖", "😍", "💕"])
    if any(k in lowered for k in ("khwaab", "sapne", "moon", "chaand")):
        return random.choice(["🌙", "✨", "🌌"])
    if any(k in lowered for k in ("aansoo", "tanha", "ro", "sad")):
        return random.choice(["😢", "💧"])
    if random.random() < EMOJI_PROB:
        return random.choice(EMOJIS)
    return None

def typewriter_print(s: str, char_delay: float = 0.03, between_word_delay: float = 0.08, color: str | None = None) -> None:
    words = s.split()
    if color:
        sys.stdout.write(color)
    for wi, w in enumerate(words):
        for ch in w:
            sys.stdout.write(ch)
            sys.stdout.flush()
            time.sleep(char_delay)
        # write space after word unless last
        if wi != len(words) - 1:
            sys.stdout.write(' ')
            sys.stdout.flush()
            time.sleep(between_word_delay)
    if color:
        sys.stdout.write(RESET)
    sys.stdout.write('\n')
    sys.stdout.flush()
for i, (timestamp, text) in enumerate(entries):
    target_time = start_time + timestamp
    delay = target_time - time.time()
    if delay > 0:
        time.sleep(delay)
    # prepare line: inject punctuation into some words
    words = text.split()
    new_words = [inject_punctuation(w) for w in words]
    new_text = ' '.join(new_words)
    # maybe append an emoji
    emoji = choose_emoji(text)
    if emoji:
        new_text = new_text + ' ' + emoji
    # choose a color for this line (use index)
    color = COLORS[i % len(COLORS)] if COLORS else None
    # alternate indentation for better view
    indent = '    ' if (i % 2) == 0 else ''
    if indent:
        sys.stdout.write(indent)
        sys.stdout.flush()
    # display lyrics with typewriter character-by-character animation
    typewriter_print(new_text, char_delay=0.03, between_word_delay=0.08, color=color)

print("\nLyrics displayed with typewriter animation and colors.")