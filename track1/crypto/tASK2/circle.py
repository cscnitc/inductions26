#!/usr/bin/env python3
# Circle: the tiny team app Isha, Magreb and Fejar use.
# "Military-grade AES", with a key of your very own. The master secret and team light's board
# are not included, obviously.

import hashlib, hmac, io, os, random, re, sys, socketserver, time
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

HERE = os.path.dirname(os.path.abspath(__file__))
MASTER = open(os.path.join(HERE, "circle.master"), "rb").read()           # not for you
LIGHT_BOARD = open(os.path.join(HERE, "light_board.txt")).read().strip()  # not for you either
ROLL = re.compile(r"[BMP]\d{6}[A-Z]{2}")                                  # e.g. B240123CS


def derive(label, roll):
    return hmac.new(MASTER, f"{label}|{roll}".encode(), hashlib.sha256).digest()


def key_for(roll):
    return derive("key", roll)[:16]


def flag_for(roll):
    return "CSC{fr0m_dusk_t1ll_d4wn_0r4cl3_" + derive("flag", roll).hex()[:8] + "}"


DARK_BOARD = """\
[team dark]
  Dusck: sunset was nice today
  Isha:  i wonder what Don and the others are talking about
  Dusck: probably nothing. go to sleep
  Isha:  i can't sleep"""

ME = b"name=Isha;friends=Dusck,Don;team=dark"


# ---- looks (plain ASCII + ANSI colours; none of this is part of the puzzle) ----------------

def fg(n): return f"\x1b[38;5;{n}m"
def bg(n): return f"\x1b[48;5;{n}m"
RESET, DIM = "\x1b[0m", "\x1b[2m"

LOGO = r"""
      .-~~~-.         ____ _          _
    .'       '.      / ___(_)_ __ ___| | ___
   /           \    | |   | | '__/ __| |/ _ \
  |             |   | |___| | | | (__| |  __/
   \           /     \____|_|_|  \___|_|\___|
    '.       .'
      '-...-'        everyone belongs to a team
"""[1:]
DUSK_TO_DAWN = [17, 18, 54, 90, 132, 173, 209, 215]   # navy -> purple -> orange -> gold

BANNER = "".join(fg(c) + line + RESET + "\n"
                 for c, line in zip(DUSK_TO_DAWN, LOGO.splitlines())) + "\n"

JOKES = {
    "roll": ["Circle is invite-only. Even Isha had to give hers.",
             "Nice try, Esha.",
             "It looks like B240123CS. You have one of those.",
             "Magreb typed his name here once. We don't talk about it."],
    "menu": ["There are three buttons. You found a fourth.",
             "Circle does not have an easter egg menu. This is not it either.",
             "Don pressed that once. Don is still not sure what happened."],
    "hex":  ["0-9 and a-f. That's the whole alphabet.",
             "Tokens are hex. Circle is picky like that."],
    "len":  ["Circle counts in sixteens.",
             "Too short, or a funny length. Tokens come in neat blocks."],
    "team": ["There are two teams. It's in the name, sort of.",
             "Dark or light. Pick one, like everyone else."],
    "bye":  ["Sleep well. Or don't, like Isha.",
             "See you at dusk."],
}


def quip(kind):
    return DIM + "  (" + random.choice(JOKES[kind]) + ")" + RESET


SKY = [17, 17, 18, 54, 90, 131, 173, 209, 215, 222, 117]   # one colour per frame
SUN = [r"    \  |  /    ",
       r"  '. .---. .'  ",
       r" -- (     ) -- ",
       r"  .' '---' '.  ",
       r"    /  |  \    "]
W, H, HORIZON = 46, 7, 5                                    # canvas: H rows, sea from HORIZON


def sunrise(say):
    """Played once, when Isha finally gets onto team light. About 1.5 seconds."""
    say("\x1b[?25l")                                        # hide the cursor
    for f, sky in enumerate(SKY):
        top = HORIZON - round(f * HORIZON / (len(SKY) - 1))  # sun climbs out of the sea
        rows = []
        for y in range(H):
            if y >= HORIZON:                                 # the sea
                rows.append(bg(24) + fg(31) + ("~ " * W)[:W] + RESET)
                continue
            line = [" "] * W
            sy = y - top
            if 0 <= sy < len(SUN):
                for i, ch in enumerate(SUN[sy]):
                    line[W // 2 - len(SUN[sy]) // 2 + i] = ch
            rows.append(bg(sky) + fg(226) + "".join(line) + RESET)
        say(("" if f == 0 else f"\x1b[{H}A") + "\r" + "\n".join(rows) + "\n")
        time.sleep(0.14)
    say("\x1b[?25h" + fg(222) + "  good morning, Isha. welcome to team light." + RESET + "\n\n")


def login(key):
    iv = os.urandom(16)
    return (iv + AES.new(key, AES.MODE_CBC, iv).encrypt(pad(ME, 16))).hex()


def parse(data):
    text = data.decode("ascii")                # raises on anything that isn't ASCII
    if not text.isprintable():
        raise ValueError
    fields = dict(f.split("=", 1) for f in text.split(";"))
    if set(fields) != {"name", "friends", "team"} or fields["name"] != "Isha":
        raise ValueError
    return fields


def open_board(roll, token_hex):
    try:
        raw = bytes.fromhex(token_hex)
    except ValueError:
        return "That's not even hex.\n" + quip("hex")
    if len(raw) < 32 or len(raw) % 16:
        return "That's not even a token.\n" + quip("len")
    iv, ct = raw[:16], raw[16:]
    try:
        data = unpad(AES.new(key_for(roll), AES.MODE_CBC, iv).decrypt(ct), 16)
    except ValueError:
        return "Circle hiccuped. Try again."
    try:
        me = parse(data)
    except Exception:
        return "Who are you?"
    if me["team"] == "dark":
        return DARK_BOARD
    if me["team"] == "light":
        return LIGHT_BOARD.replace("{flag}", flag_for(roll))
    return "There is no such team.\n" + quip("team")


MENU = "\n1) log in as Isha\n2) open a board\n3) leave\n> "


def session(rd, wr):
    say = lambda s: (wr.write(s), wr.flush())
    say(BANNER + "Welcome to Circle.\n")
    for _ in range(3):
        say("Circle ID (your roll number): ")
        line = rd.readline()
        if not line:
            return
        roll = line.strip().upper()
        if ROLL.fullmatch(roll):
            break
        say("That's not a roll number.\n" + quip("roll") + "\n")
    else:
        say("bye\n" + quip("bye") + "\n")
        return
    key = key_for(roll)
    say(f"Hi {roll}. Every Circle ID gets its own key, so your token is yours alone.\n" + MENU)
    while True:
        line = rd.readline()
        if not line:
            return
        choice = line.strip()
        if choice == "1":
            say("your token: " + login(key) + "\n")
        elif choice == "2":
            say("token: ")
            token = rd.readline()
            if not token:
                return
            reply = open_board(roll, token.strip()[:4096])
            if reply.startswith("[team light]"):
                sunrise(say)
            say(reply + "\n")
        elif choice == "3":
            say("bye\n" + quip("bye") + "\n")
            return
        else:
            say("??\n" + quip("menu") + "\n")
        say(MENU)


class Handler(socketserver.StreamRequestHandler):
    timeout = 600

    def handle(self):
        rd = io.TextIOWrapper(self.rfile, encoding="latin1", newline="\n")
        wr = io.TextIOWrapper(self.wfile, encoding="latin1", write_through=True)
        try:
            session(rd, wr)
        except (OSError, UnicodeError):
            pass


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--port":    # python3 circle.py --port 1337
        socketserver.ThreadingTCPServer.allow_reuse_address = True
        socketserver.ThreadingTCPServer.daemon_threads = True
        with socketserver.ThreadingTCPServer(("0.0.0.0", int(sys.argv[2])), Handler) as srv:
            srv.serve_forever()
    else:                                                 # or just stdin/stdout
        session(sys.stdin, sys.stdout)
