import pygame, random, sys, math, os

pygame.init()
#pygame.mixer.init(frequency=22050, size=-16, channels=2)

SAVE_PATH = "save_final_perfect.txt"

BASE_W, BASE_H = 1280, 720
info = pygame.display.Info()
W, H = info.current_w, info.current_h
if W <= 0 or H <= 0: W, H = 1280, 720
scr = pygame.display.set_mode((W, H), pygame.FULLSCREEN)
W, H = scr.get_size()
SCALE = max(min(W / BASE_W, H / BASE_H), 0.5)
clk = pygame.time.Clock()

def sc(v): return int(v * SCALE)

F_S   = pygame.font.SysFont("arial", max(12, sc(18)))
F_M   = pygame.font.SysFont("arial", max(16, sc(26)), bold=True)
F_B   = pygame.font.SysFont("arial", max(22, sc(44)), bold=True)
F_K   = pygame.font.SysFont("arial", max(14, sc(22)), bold=True)
F_BTN = pygame.font.SysFont("arial", max(11, sc(16)), bold=True)

lang = "en"
m, lvl, xp, m_lv, c_col, c_bg = 0, 1, 0, 3, "blue", "default"
o_col, o_sk, o_bg = ["blue"], [], ["default"]
o_up, a_up, e_sk = {}, [], []
p_promo, tut = [], False
flash_c, flash_t = None, 0
t_play, m_earn, m_spent, max_lvl, c_cubes = 0, 0, 0, 1, 0
cur_char_tab = "noob"
confirm_action = None
confirm_cost = 0
confirm_val = ""
confirm_desc = ""
success_timer = 0
err_timer = 0
err_msg = ""

LANG_DATA = {
    "en": {
        "title1": "COSMIC", "title2": "COLLECTOR",
        "play": "PLAY", "shop": "SHOP", "promo": "PROMOCODE", "stats": "STATISTICS", "exit": "EXIT", "lang": "LANGUAGE",
        "back": "BACK", "upg": "UPGRADES", "skins": "SKINS", "colors": "COLORS", "bgs": "BACKGROUNDS",
        "buy": "BUY", "try": "TRY", "on": "ON", "off": "OFF", "yes": "YES", "no": "NO",
        "are_you_sure": "ARE YOU SURE?", "for": "for", "success": "SUCCESSFULLY PURCHASED!", "no_money": "NOT ENOUGH MONEY",
        "pause": "PAUSE", "resume": "RESUME", "to_menu": "MENU", "end": "GAME OVER",
        "lvl": "Lvl", "lives": "Lives", "xp": "XP", "time": "Time in game:", "earned": "Earned:", "spent": "Spent:",
        "cur_lvl": "Current level:", "max_lvl": "Max level:", "cubes": "Cubes collected:",
        "tut1": "Collect green cubes!", "tut2": "Control with your finger.",
        "tut3": "Red cubes are enemies!", "tut4": "They take away lives.",
        "tut5": "Go to the shop and enter promo codes!", "tut6": "Good luck!",
        "next": "NEXT", "dev_mode": "DEV MODE ACTIVATED", "wrong_code": "Wrong code", "used": "Already used",
        "max_lives": "Max Lives", "down_lvl": "Lower level - $1000", "remove_all": "REMOVE ALL", "equip_all": "EQUIP ALL",
        "reset": "RESET COLOR", "eye": "Eyes", "must": "Mustache", "hat": "Hat", "crown": "Crown", "horns": "Horns", "wings": "Wings", "glass": "Glasses", "head": "Headphones", "cape": "Cape",
        "x2": "x2 Cube", "x5": "x5 Cube", "life": "+1 Life", "slow": "Slowdown", "mag": "Magnet", "shield": "Armor", "start": "Start Capital",
        "blue": "Blue", "purple": "Purple", "orange": "Orange", "cyan": "Cyan", "gold": "Gold", "pink": "Pink",
        "bg_default": "Default", "bg_nebula": "Nebula", "bg_deep": "Deep", "bg_matrix": "Matrix", "bg_sunset": "Sunset", "bg_neon": "Neon", "bg_blood": "Blood", "bg_void": "Void",
        "desc_x2": "Doubles money", "desc_x5": "Gives x5 money", "desc_life": "Gives +1 life", "desc_slow": "Slows enemies", "desc_mag": "Attracts cubes", "desc_shield": "Protects from 1 hit", "desc_start": "Starts with 500$",
        "desc_max_lives": "Increases max lives", "desc_down_lvl": "Lower level by 1", "desc_skin": "Skin", "desc_color": "Cube color", "desc_bg": "Background",
        "preview": "PREVIEW", "selected": "(Selected)"
    },
    "ru": {
        "title1": "КОСМИЧЕСКИЙ", "title2": "СБОРЩИК",
        "play": "ИГРАТЬ", "shop": "МАГАЗИН", "promo": "ПРОМОКОД", "stats": "СТАТИСТИКА", "exit": "ВЫХОД", "lang": "ЯЗЫК",
        "back": "НАЗАД", "upg": "УЛУЧШЕНИЯ", "skins": "СКИНЫ", "colors": "ЦВЕТА", "bgs": "ФОНЫ",
        "buy": "КУПИТЬ", "try": "ПРИМЕРИТЬ", "on": "ВКЛ", "off": "ВЫКЛ", "yes": "ДА", "no": "НЕТ",
        "are_you_sure": "ВЫ УВЕРЕНЫ?", "for": "за", "success": "УСПЕШНО КУПЛЕНО!", "no_money": "НЕДОСТАТОЧНО СРЕДСТВ",
        "pause": "ПАУЗА", "resume": "ПРОДОЛЖИТЬ", "to_menu": "В МЕНЮ", "end": "КОНЕЦ",
        "lvl": "Ур", "lives": "Жизни", "xp": "Опыт", "time": "Время в игре:", "earned": "Заработано:", "spent": "Потрачено:",
        "cur_lvl": "Текущий уровень:", "max_lvl": "Макс. уровень:", "cubes": "Собрано кубов:",
        "tut1": "Собирай зеленые кубы!", "tut2": "Управляй пальцем.",
        "tut3": "Красные - это враги!", "tut4": "Они отнимают жизни.",
        "tut5": "Заходи в магазин и вводи коды!", "tut6": "Удачи!",
        "next": "ДАЛЕЕ", "dev_mode": "РЕЖИМ РАЗРАБОТЧИКА", "wrong_code": "Неверный код", "used": "Уже исп.",
        "max_lives": "Макс. Жизни", "down_lvl": "Понизить уровень - $1000", "remove_all": "СНЯТЬ ВСЁ", "equip_all": "ЭКИПИРОВАТЬ ВСЁ",
        "reset": "СБРОС ЦВЕТА", "eye": "Глаза", "must": "Усы", "hat": "Шляпа", "crown": "Корона", "horns": "Рога", "wings": "Крылья", "glass": "Очки", "head": "Наушники", "cape": "Плащ",
        "x2": "Куб х2", "x5": "Куб х5", "life": "+1 Жизнь", "slow": "Замедление", "mag": "Магнит", "shield": "Броня", "start": "Стартовый капитал",
        "blue": "Синий", "purple": "Фиолетовый", "orange": "Оранжевый", "cyan": "Голубой", "gold": "Золотой", "pink": "Розовый",
        "bg_default": "Стандарт", "bg_nebula": "Туманность", "bg_deep": "Глубина", "bg_matrix": "Матрица", "bg_sunset": "Закат", "bg_neon": "Неон", "bg_blood": "Кровь", "bg_void": "Пустота",
        "desc_x2": "Удваивает деньги", "desc_x5": "Дает х5 деньги", "desc_life": "Дает +1 жизнь", "desc_slow": "Замедляет врагов", "desc_mag": "Притягивает кубы", "desc_shield": "Защищает от 1 удара", "desc_start": "Начинаешь с 500$",
        "desc_max_lives": "Увеличивает макс. жизни", "desc_down_lvl": "Понижает уровень на 1", "desc_skin": "Скин", "desc_color": "Цвет квадрата", "desc_bg": "Фон",
        "preview": "ПРЕВЬЮ", "selected": "(Выбрано)"
    }
}
def T(key): return LANG_DATA[lang].get(key, key)
CHARS = {
    "noob": {"name": "Noob", "items": [("eyes", 30, "eye"), ("mustache", 40, "must"), ("hat", 80, "hat")]},
    "pro": {"name": "Pro", "items": [("crown", 100, "crown"), ("horns", 150, "horns"), ("wings", 200, "wings")]},
    "hacker": {"name": "Hacker", "items": [("glasses", 250, "glass"), ("headphones", 300, "head"), ("cape", 400, "cape")]}
}

def save_game():
    try:
        with open(SAVE_PATH, "w") as f:
            f.write(f"{lang}\n{m}\n{lvl}\n{xp}\n{m_lv}\n{c_col}\n{c_bg}\n")
            f.write(f"{','.join(o_col)}\n{','.join(o_sk)}\n{','.join(o_bg)}\n")
            f.write(f"{','.join(p_promo)}\n{1 if tut else 0}\n")
            f.write(f"{t_play}\n{m_earn}\n{m_spent}\n{max_lvl}\n{c_cubes}\n")
            for k, v in o_up.items(): f.write(f"UP_{k}={v}\n")
            for u in a_up: f.write(f"ACT_{u}\n")
            for s in e_sk: f.write(f"EQS_{s}\n")
    except Exception as e: print("Save error:", e)

def load_game():
    global lang, m, lvl, xp, m_lv, c_col, c_bg, o_col, o_sk, o_bg, p_promo, tut, e_sk, a_up, t_play, m_earn, m_spent, max_lvl, c_cubes, o_up
    o_up = {}; a_up = []; e_sk = []
    if os.path.exists(SAVE_PATH):
        try:
            l = open(SAVE_PATH).read().splitlines()
            if len(l) >= 18:
                lang = l[0] if l[0] in ("en", "ru") else "en"
                m, lvl, xp, m_lv = int(l[1]), int(l[2]), int(l[3]), int(l[4])
                c_col, c_bg = l[5], l[6]
                o_col = l[7].split(",") if l[7] else ["blue"]
                o_sk = l[8].split(",") if l[8] else []
                o_bg = l[9].split(",") if l[9] else ["default"]
                p_promo = l[10].split(",") if l[10] else []
                tut = (l[11] == "1")
                t_play, m_earn, m_spent, max_lvl, c_cubes = int(l[12]), int(l[13]), int(l[14]), int(l[15]), int(l[16])
                for line in l[17:]:
                    if line.startswith("UP_"): k, v = line[3:].split("="); o_up[k] = int(v)
                    elif line.startswith("ACT_"): a_up.append(line[4:])
                    elif line.startswith("EQS_"): e_sk.append(line[4:])
        except Exception as e: print("Load error:", e)
load_game()

def tone(f, d, v=0.3, wave='sine'):
    sr = 22050; n = int(sr * d); b = bytearray()
    for i in range(n):
        e = math.sin(math.pi * (i / n))
        if wave == 'sine': val = math.sin(2 * math.pi * f * i / sr)
        elif wave == 'square': val = 1 if math.sin(2 * math.pi * f * i / sr) > 0 else -1
        else: val = 0
        b.append(int(127 * v * e * val) + 128)
    return pygame.mixer.Sound(buffer=bytes(b))

sg = tone(600, 0.1); sb = tone(120, 0.2); sp = tone(900, 0.3)
snd_err = tone(200, 0.2, 0.2, 'sine'); snd_click = tone(800, 0.05, 0.1)

BG_D = {
    "default": ((15,15,25), (255,255,255)), "nebula": ((30,0,40), (200,100,255)),
    "deep": ((0,10,40), (100,200,255)), "matrix": ((0,20,0), (0,255,0)),
    "sunset": ((40,10,0), (255,150,50)), "neon": ((20,0,20), (255,0,255)),
    "blood": ((40,0,0), (255,50,50)), "void": ((5,5,10), (100,100,100))
}
stars = [{"x": random.uniform(-W, W), "y": random.uniform(-H, H), "z": random.uniform(1, W)} for _ in range(80)]
comets, parts = [], []

def spawn_parts(x, y, col):
    for _ in range(10): parts.append({"x": x, "y": y, "vx": random.uniform(-4, 4), "vy": random.uniform(-4, 4), "life": 25, "col": col})

def draw_bg(blur=False, bg_override=None):
    global flash_t
    bg = bg_override if bg_override else c_bg
    if bg not in BG_D: bg = "default"
    scr.fill(BG_D[bg][0])
    for s in stars:
        s["z"] -= 2
        if s["z"] <= 0: s["z"] = W; s["x"] = random.uniform(-W, W); s["y"] = random.uniform(-H, H)
        x = int(W // 2 + s["x"] / s["z"] * 100)
        y = int(H // 2 + s["y"] / s["z"] * 100)
        if 0 < x < W and 0 < y < H: pygame.draw.circle(scr, BG_D[bg][1], (x, y), max(1, int((1 - s["z"] / W) * 3)))
    if random.random() < 0.03: comets.append({"x": random.randint(0, W), "y": -50, "spd": random.randint(6, 15), "dx": random.uniform(-5, 5)})
    for c in comets[:]:
        c["y"] += c["spd"]; c["x"] += c["dx"]
        pygame.draw.line(scr, (255, 200, 200), (c["x"], c["y"]), (c["x"] - c["dx"] * 3, c["y"] - c["spd"] * 3), 3)
        if c["y"] > H or c["x"] < 0 or c["x"] > W: comets.remove(c)
    for p in parts[:]:
        p["x"] += p["vx"]; p["y"] += p["vy"]; p["life"] -= 1
        pygame.draw.circle(scr, p["col"], (int(p["x"]), int(p["y"])), max(1, p["life"] // 4))
        if p["life"] <= 0: parts.remove(p)
    if blur:
        ov = pygame.Surface((W, H)); ov.set_alpha(180); ov.fill((0, 0, 0)); scr.blit(ov, (0, 0))
    if flash_t > 0:
        ov = pygame.Surface((W, H)); ov.set_alpha(min(255, flash_t * 5)); ov.fill(flash_c); scr.blit(ov, (0, 0)); flash_t -= 1

CM = {"blue": (50,120,255), "purple": (150,50,255), "orange": (255,140,0), "cyan": (0,255,255), "gold": (255,215,0), "pink": (255,105,180)}
def draw_skin(x, y, skin_list, color, size=None):
    c = CM.get(color, (50,120,255)); s = size if size else sc(60); r = pygame.Rect(x, y, s, s)
    pygame.draw.rect(scr, c, r, border_radius=max(4, s//8))
    for sk in skin_list:
        if sk == "eyes":
            pygame.draw.circle(scr, (255,255,255), (r.x+int(s*0.25), r.y+int(s*0.25)), int(s*0.12))
            pygame.draw.circle(scr, (255,255,255), (r.x+int(s*0.75), r.y+int(s*0.25)), int(s*0.12))
            pygame.draw.circle(scr, (0,0,0), (r.x+int(s*0.25), r.y+int(s*0.25)), int(s*0.06))
            pygame.draw.circle(scr, (0,0,0), (r.x+int(s*0.75), r.y+int(s*0.25)), int(s*0.06))
        elif sk == "crown": pygame.draw.polygon(scr, (255,215,0), [(r.x,r.y),(r.x+int(s*0.2),r.y-int(s*0.3)),(r.x+int(s*0.5),r.y),(r.x+int(s*0.8),r.y-int(s*0.3)),(r.x+s,r.y)])
        elif sk == "hat":
            pygame.draw.rect(scr, (220,60,60), (r.x-int(s*0.1), r.y-int(s*0.3), int(s*1.2), int(s*0.15)))
            pygame.draw.rect(scr, (220,60,60), (r.x+int(s*0.15), r.y-int(s*0.8), int(s*0.7), int(s*0.5)))
        elif sk == "mustache": pygame.draw.rect(scr, (0,0,0), (r.x+int(s*0.15), r.y+int(s*0.6), int(s*0.7), int(s*0.12)))
        elif sk == "horns":
            pygame.draw.polygon(scr, (220,60,60), [(r.x,r.y),(r.x-int(s*0.25),r.y-int(s*0.3)),(r.x+int(s*0.25),r.y)])
            pygame.draw.polygon(scr, (220,60,60), [(r.x+s,r.y),(r.x+int(s*1.25),r.y-int(s*0.3)),(r.x+int(s*0.75),r.y)])
        elif sk == "wings":
            pygame.draw.polygon(scr, (255,255,255), [(r.x,r.y+int(s*0.25)),(r.x-int(s*0.4),r.y),(r.x,r.y+int(s*0.75))])
            pygame.draw.polygon(scr, (255,255,255), [(r.x+s,r.y+int(s*0.25)),(r.x+int(s*1.4),r.y),(r.x+s,r.y+int(s*0.75))])
        elif sk == "glasses":
            pygame.draw.rect(scr, (0,0,0), (r.x+int(s*0.05), r.y+int(s*0.25), int(s*0.9), int(s*0.3)))
            pygame.draw.rect(scr, (0,255,0), (r.x+int(s*0.1), r.y+int(s*0.3), int(s*0.3), int(s*0.2)))
            pygame.draw.rect(scr, (0,255,0), (r.x+int(s*0.6), r.y+int(s*0.3), int(s*0.3), int(s*0.2)))
        elif sk == "headphones":
            pygame.draw.arc(scr, (200,200,200), (r.x-int(s*0.1), r.y-int(s*0.25), int(s*1.2), int(s*0.75)), 0, math.pi, 4)
            pygame.draw.rect(scr, (200,200,200), (r.x-int(s*0.1), r.y+int(s*0.1), int(s*0.25), int(s*0.4)))
            pygame.draw.rect(scr, (200,200,200), (r.x+int(s*0.85), r.y+int(s*0.1), int(s*0.25), int(s*0.4)))
        elif sk == "cape": pygame.draw.polygon(scr, (100,0,0), [(r.x+int(s*0.25),r.y+int(s*0.5)),(r.x-int(s*0.25),r.y+int(s*1.2)),(r.x+int(s*1.25),r.y+int(s*1.2)),(r.x+int(s*0.75),r.y+int(s*0.5))])

def fit_font(text, font, max_w):
    if font.size(text)[0] <= max_w: return font
    size = font.get_height()
    while size > 8:
        size -= 2
        try: f = pygame.font.SysFont("arial", size, bold=True)
        except: break
        if f.size(text)[0] <= max_w: return f
    return font

def btn(r, t, col, hover=False, small=False):
    h_col = (min(col[0]+30,255), min(col[1]+30,255), min(col[2]+30,255)) if hover else col
    pygame.draw.rect(scr, h_col, r, border_radius=sc(10))
    base_font = F_BTN if small else F_S
    fnt = fit_font(t, base_font, r.w - sc(12))
    txt = fnt.render(t, True, (255,255,255))
    scr.blit(txt, (r.centerx - txt.get_width()//2, r.centery - txt.get_height()//2))

def show_err(msg=None):
    global err_timer, err_msg
    err_msg = msg if msg else T("no_money"); err_timer = 120

class Player:
    def __init__(self):
        s = sc(60); self.r = pygame.Rect(W//2 - s//2, H//2 - s//2, s, s)
        self.tx, self.ty = self.r.centerx, self.r.centery
        self.px, self.py = self.r.centerx, self.r.centery
    def upd(self):
        self.px, self.py = self.r.centerx, self.r.centery
        self.r.centerx += (self.tx - self.r.centerx) * 0.2
        self.r.centery += (self.ty - self.r.centery) * 0.2
        self.r.clamp_ip(pygame.Rect(0, 0, W, H))
    def draw(self):
        c = CM.get(c_col, (50,120,255))
        pygame.draw.line(scr, c, (self.px, self.py), (self.r.centerx, self.r.centery), sc(8))
        draw_skin(self.r.x, self.r.y, e_sk, c_col, self.r.w)

class Item:
    def __init__(self, good, sp=None):
        self.g = good; self.sp = sp
        size = sc(50)
        self.r = pygame.Rect(random.randint(sc(40), W - sc(40) - size), random.randint(sc(40), H - sc(40) - size), size, size)
        if not good: self.col = (220,60,60)
        elif sp == "x2": self.col = (0,200,255)
        elif sp == "x5": self.col = (255,215,0)
        elif sp == "life": self.col = (255,105,180)
        elif sp == "slow": self.col = (255,140,0)
        elif sp == "mag": self.col = (150,50,255)
        else: self.col = (50,200,80)
        self.sx = random.uniform(-3, 3) if not good else 0
        self.sy = random.uniform(-3, 3) if not good else 0
    def upd(self, spd, slowed):
        if not self.g:
            v = (1.0 + spd * 0.05) * (0.3 if slowed else 1.0)
            self.r.x += self.sx * v; self.r.y += self.sy * v
            if self.r.left < 0 or self.r.right > W: self.sx *= -1
            if self.r.top < 0 or self.r.bottom > H: self.sy *= -1
    def draw(self): pygame.draw.rect(scr, self.col, self.r, border_radius=sc(8))

def play():
    global m, lvl, xp, flash_c, flash_t, t_play, m_earn, max_lvl, c_cubes, err_timer
    p = Player()
    lives, score = m_lv, 0
    good, bad = Item(True), Item(False)
    pt, pa = 0, False
    st, sa = 0, False
    mt, ma = 0, False
    bo = 0
    bp = pygame.Rect(W - sc(80), sc(20), sc(60), sc(60))
    start_time = pygame.time.get_ticks()
    while True:
        draw_bg()
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                t_play += (pygame.time.get_ticks() - start_time) // 1000
                save_game(); pygame.quit(); sys.exit()
            if e.type in (pygame.MOUSEMOTION, pygame.MOUSEBUTTONDOWN):
                if e.type == pygame.MOUSEBUTTONDOWN and bp.collidepoint(e.pos):
                    t_play += (pygame.time.get_ticks() - start_time) // 1000
                    if not pause(): return
                else:
                    p.tx, p.ty = e.pos
        p.upd()
        if pa: pt -= 1
        if pt <= 0: pa = False
        if sa: st -= 1
        if st <= 0: sa = False
        if ma:
            mt -= 1
            dx, dy = p.r.centerx - good.r.centerx, p.r.centery - good.r.centery
            if dx > 0: good.r.x += 7
            else: good.r.x -= 7
            if dy > 0: good.r.y += 7
            else: good.r.y -= 7
        if mt <= 0: ma = False
        if bo > 0: bo -= 1
        if p.r.colliderect(good.r):
            if good.sp == "x2" and "x2" in a_up: pa = True; pt = 900; sp.play()
            elif good.sp == "x5" and "x5" in a_up: m += 5*lvl; m_earn += 5*lvl; sp.play()
            elif good.sp == "life" and "life" in a_up: lives += 1; sp.play()
            elif good.sp == "slow" and "slow" in a_up: sa = True; st = 300; sp.play()
            elif good.sp == "mag" and "mag" in a_up: ma = True; mt = 600; sp.play()
            else:
                earn = lvl * (2 if (pa and "x2" in a_up) else 1)
                m += earn; m_earn += earn; xp += 20; sg.play()
            spawn_parts(good.r.centerx, good.r.centery, good.col)
            score += 1; c_cubes += 1
            if xp >= lvl * 100:
                xp = 0; lvl += 1; m += lvl * 50; m_earn += lvl * 50
                if lvl > max_lvl: max_lvl = lvl
                flash_c = (255,215,0); flash_t = 20
            good = Item(True)
            r = random.random()
            if "x2" in a_up and r < 0.05: good.sp = "x2"
            elif "x5" in a_up and r < 0.10: good.sp = "x5"
            elif "life" in a_up and r < 0.15: good.sp = "life"
            elif "slow" in a_up and r < 0.18: good.sp = "slow"
            elif "mag" in a_up and r < 0.22: good.sp = "mag"
        bad.upd(score, sa)
        if p.r.colliderect(bad.r):
            if bo > 0: bo = 0
            else: lives -= 1; sb.play(); flash_c = (220,60,60); flash_t = 15
            spawn_parts(bad.r.centerx, bad.r.centery, (220,60,60))
            bad.r.x = random.randint(sc(40), W - sc(40) - bad.r.w)
            bad.r.y = random.randint(sc(40), H - sc(40) - bad.r.h)
            if lives <= 0:
                t_play += (pygame.time.get_ticks() - start_time) // 1000
                save_game()
                end_t = F_B.render(T("end"), True, (220,60,60))
                scr.blit(end_t, (W//2 - end_t.get_width()//2, H//2))
                pygame.display.flip(); pygame.time.wait(2000); return
        good.draw(); bad.draw(); p.draw()
        pygame.draw.rect(scr, (20,20,30), (sc(10), sc(20), int(W*0.55), sc(45)), border_radius=sc(10))
        hud = f"{T('lvl')}: {lvl} | {T('xp')}: {xp}/{lvl*100} | $: {m} | {T('lives')}: {lives}"
        scr.blit(F_S.render(hud, True, (255,255,255)), (sc(20), sc(28)))
        y = sc(75)
        if pa: scr.blit(F_S.render(f"x2: {pt//60}s", True, (0,200,255)), (sc(20), y)); y += sc(28)
        if sa: scr.blit(F_S.render(f"Slow: {st//60}s", True, (255,140,0)), (sc(20), y)); y += sc(28)
        if ma: scr.blit(F_S.render(f"Mag: {mt//60}s", True, (150,50,255)), (sc(20), y)); y += sc(28)
        if bo > 0: scr.blit(F_S.render(f"Armor: {bo//60}s", True, (0,255,255)), (sc(20), y)); y += sc(28)
        pygame.draw.rect(scr, (50,50,60), bp, border_radius=sc(5))
        pygame.draw.rect(scr, (255,255,255), (bp.x+sc(18), bp.y+sc(15), sc(8), sc(30)))
        pygame.draw.rect(scr, (255,255,255), (bp.x+sc(34), bp.y+sc(15), sc(8), sc(30)))
        pygame.display.flip(); clk.tick(60)

def pause():
    while True:
        ov = pygame.Surface((W, H)); ov.set_alpha(200); ov.fill((10,10,20)); scr.blit(ov, (0,0))
        title = F_B.render(T("pause"), True, (255,255,255))
        scr.blit(title, (W//2 - title.get_width()//2, int(H*0.3)))
        br = pygame.Rect(W//2 - int(W*0.15), int(H*0.42), int(W*0.3), sc(55))
        bm = pygame.Rect(W//2 - int(W*0.15), int(H*0.52), int(W*0.3), sc(55))
        mx, my = pygame.mouse.get_pos()
        btn(br, T("resume"), (50,200,80), br.collidepoint(mx,my))
        btn(bm, T("to_menu"), (220,60,60), bm.collidepoint(mx,my))
        for e in pygame.event.get():
            if e.type == pygame.QUIT: save_game(); pygame.quit(); sys.exit()
            if e.type == pygame.MOUSEBUTTONDOWN:
                snd_click.play()
                if br.collidepoint(e.pos): return True
                if bm.collidepoint(e.pos): return False
        pygame.display.flip(); clk.tick(60)
        # ============ МАГАЗИН ============
def shop():
    global m, m_lv, c_col, c_bg, o_col, o_sk, o_bg, o_up, e_sk, a_up, m_spent, lvl, cur_char_tab, confirm_action, confirm_cost, confirm_val, confirm_desc, success_timer, err_timer
    tab = "upg"
    temp_sk, temp_bg, temp_col = None, None, None
    while True:
        mx, my = pygame.mouse.get_pos()
        bg_to_draw = temp_bg if temp_bg else c_bg
        draw_bg(blur=True, bg_override=bg_to_draw)
        title = F_B.render(T("shop"), True, (255,255,255))
        scr.blit(title, (W//2 - title.get_width()//2, sc(15)))
        scr.blit(F_S.render(f"${m}", True, (50,200,80)), (sc(20), sc(15)))
        bb = pygame.Rect(sc(20), H - sc(70), int(W*0.16), sc(50))
        btn(bb, T("back"), (220,60,60), bb.collidepoint(mx,my))
        
        bu = pygame.Rect(sc(50), sc(110), int(W*0.16), sc(50))
        bs = pygame.Rect(sc(50)+int(W*0.18), sc(110), int(W*0.16), sc(50))
        bc = pygame.Rect(sc(50)+int(W*0.36), sc(110), int(W*0.16), sc(50))
        bbg = pygame.Rect(sc(50)+int(W*0.54), sc(110), int(W*0.16), sc(50))
        btn(bu, T("upg"), (50,200,80) if tab=="upg" else (50,50,60), bu.collidepoint(mx,my))
        btn(bs, T("skins"), (50,200,80) if tab=="skin" else (50,50,60), bs.collidepoint(mx,my))
        btn(bc, T("colors"), (50,200,80) if tab=="color" else (50,50,60), bc.collidepoint(mx,my))
        btn(bbg, T("bgs"), (50,200,80) if tab=="bg" else (50,50,60), bbg.collidepoint(mx,my))
        
        b_c = pygame.Rect(sc(50), sc(180), int(W*0.16), sc(45))
        b_s = pygame.Rect(sc(50)+int(W*0.18), sc(180), int(W*0.16), sc(45))
        b_h = pygame.Rect(sc(50)+int(W*0.36), sc(180), int(W*0.16), sc(45))
        
        ar = []
        if tab == "upg":
            y = sc(180)
            items = [("x2","desc_x2"),("x5","desc_x5"),("life","desc_life"),("slow","desc_slow"),("mag","desc_mag"),("shield","desc_shield"),("start","desc_start")]
            for un, desc in items:
                lvl_up = o_up.get(un, 0); cost = 500 + lvl_up*500
                b = pygame.Rect(sc(50), y, int(W*0.55), sc(45))
                if lvl_up == 0:
                    btn(b, f"{T('buy')} {T(un)} - ${cost}", (50,50,60), b.collidepoint(mx,my))
                    ar.append((b,"buy_upg",un,cost,desc))
                elif un in a_up:
                    btn(b, f"{T(un)} ({T('on')})", (50,200,80), b.collidepoint(mx,my))
                    ar.append((b,"off_upg",un,0,desc))
                else:
                    btn(b, f"{T(un)} ({T('off')})", (100,100,100), b.collidepoint(mx,my))
                    ar.append((b,"on_upg",un,0,desc))
                y += sc(55)
            b_lvl = pygame.Rect(sc(50), y, int(W*0.55), sc(45))
            btn(b_lvl, f"{T('max_lives')} ({m_lv}) - ${m_lv*500}", (50,120,255), b_lvl.collidepoint(mx,my))
            ar.append((b_lvl,"buy_life","",m_lv*500,"desc_max_lives"))
            b_down = pygame.Rect(sc(50), y+sc(55), int(W*0.55), sc(45))
            btn(b_down, T("down_lvl"), (150,50,255), b_down.collidepoint(mx,my))
            ar.append((b_down,"down_lvl","",1000,"desc_down_lvl"))
            
        elif tab == "skin":
            btn(b_c, CHARS["noob"]["name"], (50,200,80) if cur_char_tab=="noob" else (50,50,60), b_c.collidepoint(mx,my))
            btn(b_s, CHARS["pro"]["name"], (50,200,80) if cur_char_tab=="pro" else (50,50,60), b_s.collidepoint(mx,my))
            btn(b_h, CHARS["hacker"]["name"], (50,200,80) if cur_char_tab=="hacker" else (50,50,60), b_h.collidepoint(mx,my))
            y = sc(240)
            for sn, price, tr_key in CHARS[cur_char_tab]["items"]:
                b = pygame.Rect(sc(50), y, int(W*0.42), sc(45))
                if sn not in o_sk:
                    btn(b, f"{T('buy')} {T(tr_key)} - ${price}", (50,50,60), b.collidepoint(mx,my))
                    ar.append((b,"buy_skin",sn,price,"desc_skin"))
                    bt = pygame.Rect(sc(50)+int(W*0.44), y, int(W*0.12), sc(45))
                    btn(bt, T("try"), (100,100,100), bt.collidepoint(mx,my), small=True)
                    ar.append((bt,"try_skin",sn,0,""))
                elif sn in e_sk:
                    btn(b, f"{T(tr_key)} ({T('on')})", (50,200,80), b.collidepoint(mx,my))
                    ar.append((b,"off_skin",sn,0,""))
                else:
                    btn(b, f"{T(tr_key)} ({T('off')})", (100,100,100), b.collidepoint(mx,my))
                    ar.append((b,"on_skin",sn,0,""))
                y += sc(55)
            b_clr = pygame.Rect(sc(50), y, int(W*0.26), sc(45))
            btn(b_clr, T("remove_all"), (220,60,60), b_clr.collidepoint(mx,my))
            ar.append((b_clr,"clear_skin","",0,""))
            b_all = pygame.Rect(sc(50)+int(W*0.28), y, int(W*0.26), sc(45))
            btn(b_all, T("equip_all"), (50,200,80), b_all.collidepoint(mx,my))
            ar.append((b_all,"all_skin","",0,""))
            
        elif tab == "color":
            y = sc(180)
            for cn in ["blue","purple","orange","cyan","gold","pink"]:
                b = pygame.Rect(sc(50), y, int(W*0.42), sc(45))
                if cn in o_col:
                    lbl = f"{T(cn)} {T('selected') if c_col==cn else ''}"
                    btn(b, lbl, (50,200,80) if c_col==cn else (50,120,255), b.collidepoint(mx,my))
                    ar.append((b,"set_color",cn,0,"desc_color"))
                else:
                    btn(b, f"{T('buy')} {T(cn)} - $15", (50,50,60), b.collidepoint(mx,my))
                    ar.append((b,"buy_color",cn,15,"desc_color"))
                    bt = pygame.Rect(sc(50)+int(W*0.44), y, int(W*0.12), sc(45))
                    btn(bt, T("try"), (100,100,100), bt.collidepoint(mx,my), small=True)
                    ar.append((bt,"try_color",cn,0,""))
                y += sc(55)
            b_res = pygame.Rect(sc(50), y, int(W*0.42), sc(45))
            btn(b_res, T("reset"), (220,60,60), b_res.collidepoint(mx,my))
            ar.append((b_res,"reset_color","",0,""))
            
        elif tab == "bg":
            y = sc(180)
            for bn in ["default","nebula","deep","matrix","sunset","neon","blood","void"]:
                b = pygame.Rect(sc(50), y, int(W*0.42), sc(45))
                if bn in o_bg:
                    lbl = f"{T('bg_'+bn)} {T('selected') if c_bg==bn else ''}"
                    btn(b, lbl, (50,200,80) if c_bg==bn else (50,120,255), b.collidepoint(mx,my))
                    ar.append((b,"set_bg",bn,0,"desc_bg"))
                else:
                    btn(b, f"{T('buy')} {T('bg_'+bn)} - $200", (50,50,60), b.collidepoint(mx,my))
                    ar.append((b,"buy_bg",bn,200,"desc_bg"))
                    bt = pygame.Rect(sc(50)+int(W*0.44), y, int(W*0.12), sc(45))
                    btn(bt, T("try"), (100,100,100), bt.collidepoint(mx,my), small=True)
                    ar.append((bt,"try_bg",bn,0,""))
                y += sc(55)

        px, py = W - int(W*0.22), H - int(H*0.35)
        pygame.draw.rect(scr, (30,30,40), (px, py, int(W*0.2), int(H*0.3)), border_radius=sc(10))
        scr.blit(F_S.render(T("preview"), True, (150,150,150)), (px+sc(10), py+sc(10)))
        preview_size = sc(80)
        if temp_col:
            draw_skin(px + int(W*0.1) - preview_size//2, py + int(H*0.15), e_sk, temp_col, preview_size)
        elif temp_sk:
            draw_skin(px + int(W*0.1) - preview_size//2, py + int(H*0.15), [temp_sk], c_col, preview_size)
        else:
            draw_skin(px + int(W*0.1) - preview_size//2, py + int(H*0.15), e_sk, c_col, preview_size)
            
        if success_timer > 0:
            pygame.draw.rect(scr, (50,200,80), (W//2-int(W*0.2), H-sc(70), int(W*0.4), sc(45)), border_radius=sc(10))
            st = F_S.render(T("success"), True, (255,255,255))
            scr.blit(st, (W//2 - st.get_width()//2, H - sc(62)))
            success_timer -= 1

        if err_timer > 0:
            pygame.draw.rect(scr, (220,60,60), (W//2-int(W*0.2), H-sc(125), int(W*0.4), sc(45)), border_radius=sc(10))
            et = F_S.render(err_msg, True, (255,255,255))
            scr.blit(et, (W//2 - et.get_width()//2, H - sc(117)))
            err_timer -= 1
            
        by = bn = None
        if confirm_action:
            ov = pygame.Surface((W, H)); ov.set_alpha(220); ov.fill((0,0,0)); scr.blit(ov, (0,0))
            at = F_M.render(T("are_you_sure"), True, (255,255,255))
            scr.blit(at, (W//2 - at.get_width()//2, int(H*0.25)))
            ft = F_S.render(f"{T('for')} {confirm_cost}$?", True, (200,200,200))
            scr.blit(ft, (W//2 - ft.get_width()//2, int(H*0.33)))
            if confirm_desc:
                dt = F_S.render(T(confirm_desc), True, (150,150,255))
                scr.blit(dt, (W//2 - dt.get_width()//2, int(H*0.38)))
            by = pygame.Rect(W//2 - int(W*0.16), int(H*0.48), int(W*0.14), sc(50))
            bn = pygame.Rect(W//2 + int(W*0.02), int(H*0.48), int(W*0.14), sc(50))
            btn(by, T("yes"), (50,200,80), by.collidepoint(mx,my))
            btn(bn, T("no"), (220,60,60), bn.collidepoint(mx,my))
            
        for e in pygame.event.get():
            if e.type == pygame.QUIT: save_game(); pygame.quit(); sys.exit()
            if e.type == pygame.MOUSEBUTTONDOWN:
                if confirm_action:
                    snd_click.play()
                    if by and by.collidepoint(e.pos):
                        if confirm_action == "buy_skin":
                            m -= confirm_cost; m_spent += confirm_cost
                            o_sk.append(confirm_val); e_sk.append(confirm_val); temp_sk = None
                        elif confirm_action == "buy_upg":
                            m -= confirm_cost; m_spent += confirm_cost
                            o_up[confirm_val] = o_up.get(confirm_val, 0) + 1
                            if confirm_val not in a_up: a_up.append(confirm_val)
                        elif confirm_action == "buy_color":
                            m -= confirm_cost; m_spent += confirm_cost
                            o_col.append(confirm_val); c_col = confirm_val
                        elif confirm_action == "buy_bg":
                            m -= confirm_cost; m_spent += confirm_cost
                            o_bg.append(confirm_val); c_bg = confirm_val
                        elif confirm_action == "buy_life":
                            m -= confirm_cost; m_spent += confirm_cost; m_lv += 1
                        save_game(); confirm_action = None; success_timer = 300
                    elif bn and bn.collidepoint(e.pos):
                        confirm_action = None
                    continue

                if bb.collidepoint(e.pos): snd_click.play(); save_game(); return
                if bu.collidepoint(e.pos): snd_click.play(); tab = "upg"
                if bs.collidepoint(e.pos): snd_click.play(); tab = "skin"
                if bc.collidepoint(e.pos): snd_click.play(); tab = "color"
                if bbg.collidepoint(e.pos): snd_click.play(); tab = "bg"
                if tab == "skin":
                    if b_c.collidepoint(e.pos): snd_click.play(); cur_char_tab = "noob"
                    if b_s.collidepoint(e.pos): snd_click.play(); cur_char_tab = "pro"
                    if b_h.collidepoint(e.pos): snd_click.play(); cur_char_tab = "hacker"
                    
                for rect, act, val, cost, desc in ar:
                    if rect.collidepoint(e.pos):
                        if act.startswith("buy") or act == "down_lvl":
                            if m < cost:
                                snd_err.play(); show_err()
                            else:
                                snd_click.play()
                                confirm_action = act; confirm_cost = cost
                                confirm_val = val; confirm_desc = desc
                        else:
                            snd_click.play()
                            if act == "on_upg" and val not in a_up: a_up.append(val)
                            elif act == "off_upg" and val in a_up: a_up.remove(val)
                            elif act == "try_skin": temp_sk = val
                            elif act == "try_color": temp_col = val
                            elif act == "try_bg": temp_bg = val
                            elif act == "on_skin" and val not in e_sk: e_sk.append(val)
                            elif act == "off_skin" and val in e_sk: e_sk.remove(val)
                            elif act == "clear_skin": e_sk.clear()
                            elif act == "all_skin": e_sk = list(o_sk)
                            elif act == "set_color": c_col = val
                            elif act == "reset_color": c_col = "blue"
                            elif act == "set_bg": c_bg = val
                            save_game()
        pygame.display.flip(); clk.tick(60)

# ============ ПРОМОКОДЫ ============
def promo():
    global m, p_promo, o_up, a_up, lvl, lang
    t = ""; msg = ""; mc = (255,255,255)
    rows = ["1234567890", "QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"]
    while True:
        draw_bg(blur=True); mx, my = pygame.mouse.get_pos()
        title = F_B.render(T("promo"), True, (255,255,255))
        scr.blit(title, (W//2 - title.get_width()//2, sc(15)))
        pygame.draw.rect(scr, (50,50,60), (W//2 - int(W*0.3), sc(80), int(W*0.6), sc(50)), border_radius=sc(10))
        tt = F_M.render(t, True, (255,255,255))
        scr.blit(tt, (W//2 - tt.get_width()//2, sc(88)))
        if msg:
            mt = F_S.render(msg, True, mc)
            scr.blit(mt, (W//2 - mt.get_width()//2, sc(140)))
        rects = []
        key_size = sc(48)
        gap = sc(6)
        start_y = sc(190)
        for r_idx, row in enumerate(rows):
            row_w = len(row) * (key_size + gap) - gap
            sx = W//2 - row_w//2
            for c_idx, char in enumerate(row):
                rect = pygame.Rect(sx + c_idx*(key_size+gap), start_y + r_idx*(key_size+gap), key_size, key_size)
                hov = rect.collidepoint(mx, my)
                pygame.draw.rect(scr, (80,80,100) if hov else (50,50,60), rect, border_radius=sc(6))
                ct = F_K.render(char, True, (255,255,255))
                scr.blit(ct, (rect.centerx - ct.get_width()//2, rect.centery - ct.get_height()//2))
                rects.append((char, rect))
        bottom_y = start_y + 4*(key_size+gap) + sc(10)
        b_del = pygame.Rect(W//2 - int(W*0.2), bottom_y, int(W*0.18), sc(50))
        btn(b_del, "DEL", (220,60,60), b_del.collidepoint(mx,my))
        rects.append(("DEL", b_del))
        b_ok = pygame.Rect(W//2 + int(W*0.02), bottom_y, int(W*0.18), sc(50))
        btn(b_ok, "OK", (50,200,80), b_ok.collidepoint(mx,my))
        rects.append(("OK", b_ok))
        bb = pygame.Rect(sc(20), H - sc(70), int(W*0.16), sc(50))
        btn(bb, T("back"), (220,60,60), bb.collidepoint(mx,my))
        
        for e in pygame.event.get():
            if e.type == pygame.QUIT: save_game(); pygame.quit(); sys.exit()
            if e.type == pygame.MOUSEBUTTONDOWN:
                if bb.collidepoint(e.pos): snd_click.play(); return
                for kk, rect in rects:
                    if rect.collidepoint(e.pos):
                        snd_click.play()
                        if kk == "DEL": t = t[:-1]
                        elif kk == "OK":
                            cd = t.upper()
                            if cd == "GOLDEN" and cd not in p_promo:
                                m += 1000; p_promo.append(cd); msg = "+1000$"; mc = (50,200,80)
                            elif cd == "RICH" and cd not in p_promo:
                                m += 5000; p_promo.append(cd); msg = "+5000$"; mc = (50,200,80)
                            elif cd == "DEV999" and cd not in p_promo:
                                m += 9999999; p_promo.append(cd); msg = T("dev_mode"); mc = (50,200,80)
                            elif cd == "ALLPOW" and cd not in p_promo:
                                m += 5000; p_promo.append(cd)
                                for u in ["x2","x5","life","slow","mag","shield"]:
                                    if u not in o_up: o_up[u] = 1
                                    if u not in a_up: a_up.append(u)
                                msg = "ALL POWERS + 5000$" if lang=="en" else "ВСЕ УЛУЧШЕНИЯ + 5000$"; mc = (50,200,80)
                            elif cd == "LEVELUP" and cd not in p_promo:
                                lvl += 10; p_promo.append(cd); msg = "+10 LEVELS" if lang=="en" else "+10 УРОВНЕЙ"; mc = (50,200,80)
                            elif cd == "START" and cd not in p_promo:
                                m += 1500; lvl += 2; p_promo.append(cd); msg = "+1500$ +2 LVL" if lang=="en" else "+1500$ +2 УРОВНЯ"; mc = (50,200,80)
                            elif cd == "MAXPOWER" and cd not in p_promo:
                                m += 1000000
                                lvl += 50
                                for u in ["x2","x5","life","slow","mag","shield"]:
                                    if u not in o_up: o_up[u] = 1
                                    if u not in a_up: a_up.append(u)
                                for s in ["eyes","mustache","hat","crown","horns","wings","glasses","headphones","cape"]:
                                    if s not in o_sk: o_sk.append(s)
                                for c in ["blue","purple","orange","cyan","gold","pink"]:
                                    if c not in o_col: o_col.append(c)
                                for bgn in ["default","nebula","deep","matrix","sunset","neon","blood","void"]:
                                    if bgn not in o_bg: o_bg.append(bgn)
                                p_promo.append(cd)
                                msg = "MAX POWER! +1M$ +50LVL ALL SKINS" if lang=="en" else "МАКС СИЛА! +1М$ +50УР ВСЁ ОТКРЫТО"
                                mc = (50,200,80)
                            elif cd == "KOSMOS" and cd not in p_promo:
                                m += 2500; lvl += 5; p_promo.append(cd)
                                msg = "+2500$ +5 LVL" if lang=="en" else "+2500$ +5 УРОВНЕЙ"
                                mc = (50,200,80)
                            elif cd in p_promo:
                                msg = T("used"); mc = (220,60,60)
                            else:
                                msg = T("wrong_code"); mc = (220,60,60)
                            t = ""; save_game()
                        else:
                            if len(t) < 12: t += kk
        pygame.display.flip(); clk.tick(60)

# ============ СТАТИСТИКА ============
def stats():
    while True:
        draw_bg(blur=True); mx, my = pygame.mouse.get_pos()
        title = F_B.render(T("stats"), True, (255,255,255))
        scr.blit(title, (W//2 - title.get_width()//2, sc(30)))
        y = int(H*0.22)
        for name_key, val in [("time", f"{t_play // 60} min"), ("earned", f"${m_earn}"), ("spent", f"${m_spent}"), ("cur_lvl", str(lvl)), ("max_lvl", str(max_lvl)), ("cubes", str(c_cubes))]:
            scr.blit(F_M.render(T(name_key), True, (200,200,200)), (int(W*0.15), y))
            scr.blit(F_M.render(val, True, (255,255,255)), (int(W*0.65), y))
            y += sc(55)
        bb = pygame.Rect(W//2 - int(W*0.15), H - sc(80), int(W*0.3), sc(55))
        btn(bb, T("back"), (220,60,60), bb.collidepoint(mx,my))
        for e in pygame.event.get():
            if e.type == pygame.QUIT: save_game(); pygame.quit(); sys.exit()
            if e.type == pygame.MOUSEBUTTONDOWN:
                if bb.collidepoint(e.pos): snd_click.play(); return
        pygame.display.flip(); clk.tick(60)

# ============ ТУТОРИАЛ ============
def draw_tutorial_pic(step):
    cx = W//2
    if step == 1:
        draw_skin(cx - sc(80), int(H*0.42), e_sk, c_col, sc(80))
        pygame.draw.rect(scr, (50,200,80), (cx + sc(60), int(H*0.42), sc(80), sc(80)), border_radius=sc(8))
        pygame.draw.line(scr, (255,255,255), (cx - sc(10), int(H*0.42)+sc(40)), (cx + sc(50), int(H*0.42)+sc(40)), sc(3))
        pygame.draw.polygon(scr, (255,255,255), [(cx+sc(50), int(H*0.42)+sc(40)), (cx+sc(40), int(H*0.42)+sc(30)), (cx+sc(40), int(H*0.42)+sc(50))])
    elif step == 2:
        pygame.draw.rect(scr, (220,60,60), (cx - sc(80), int(H*0.42), sc(80), sc(80)), border_radius=sc(8))
        draw_skin(cx + sc(60), int(H*0.42), e_sk, c_col, sc(80))
        pygame.draw.line(scr, (255,255,255), (cx + sc(50), int(H*0.42)+sc(40)), (cx - sc(10), int(H*0.42)+sc(40)), sc(3))
        pygame.draw.polygon(scr, (255,255,255), [(cx-sc(10), int(H*0.42)+sc(40)), (cx, int(H*0.42)+sc(30)), (cx, int(H*0.42)+sc(50))])
    else:
        pygame.draw.rect(scr, (150,50,255), (cx - sc(120), int(H*0.42), sc(240), sc(80)), border_radius=sc(10))
        gt = F_M.render("GOLDEN", True, (255,255,255))
        scr.blit(gt, (cx - gt.get_width()//2, int(H*0.42)+sc(20)))

# ============ ГЛАВНОЕ МЕНЮ ============
def main():
    global m, lvl, tut, lang
    st = 0 
    if tut and lang in ("en", "ru"):
        st = 4
        
    while True:
        draw_bg(blur=True); mx, my = pygame.mouse.get_pos()
        
        if st == 0:
            t1 = F_B.render("SELECT LANGUAGE", True, (255,255,255))
            t2 = F_B.render("ВЫБЕРИТЕ ЯЗЫК", True, (255,255,255))
            scr.blit(t1, (W//2 - t1.get_width()//2, int(H*0.2)))
            scr.blit(t2, (W//2 - t2.get_width()//2, int(H*0.3)))
            b_en = pygame.Rect(W//2 - int(W*0.25), int(H*0.5), int(W*0.2), sc(70))
            b_ru = pygame.Rect(W//2 + int(W*0.05), int(H*0.5), int(W*0.2), sc(70))
            pygame.draw.rect(scr, (50,120,255), b_en, border_radius=sc(10))
            pygame.draw.rect(scr, (220,60,60), b_ru, border_radius=sc(10))
            txt_en = F_M.render("ENGLISH", True, (255,255,255))
            txt_ru = F_M.render("РУССКИЙ", True, (255,255,255))
            scr.blit(txt_en, (b_en.centerx - txt_en.get_width()//2, b_en.centery - txt_en.get_height()//2))
            scr.blit(txt_ru, (b_ru.centerx - txt_ru.get_width()//2, b_ru.centery - txt_ru.get_height()//2))
            
        elif st in (1, 2, 3):
            draw_tutorial_pic(st)
            t1k, t2k = (T("tut1"), T("tut2")) if st == 1 else ((T("tut3"), T("tut4")) if st == 2 else (T("tut5"), T("tut6")))
            a = F_M.render(t1k, True, (255,255,255))
            b = F_S.render(t2k, True, (255,255,255))
            scr.blit(a, (W//2 - a.get_width()//2, int(H*0.25)))
            scr.blit(b, (W//2 - b.get_width()//2, int(H*0.32)))
            bn = pygame.Rect(W//2 - int(W*0.15), int(H*0.75), int(W*0.3), sc(55))
            btn(bn, T("next"), (50,200,80), bn.collidepoint(mx,my))
            
        else:
            t1 = F_B.render(T("title1"), True, (255,255,255))
            t2 = F_B.render(T("title2"), True, (255,255,255))
            scr.blit(t1, (W//2 - t1.get_width()//2, sc(40)))
            scr.blit(t2, (W//2 - t2.get_width()//2, sc(40) + t1.get_height()))
            bw = int(W*0.4); bh = sc(55); bx = W//2 - bw//2
            b1 = pygame.Rect(bx, sc(160), bw, bh)
            b2 = pygame.Rect(bx, sc(160) + bh + sc(12), bw, bh)
            b3 = pygame.Rect(bx, sc(160) + 2*(bh+sc(12)), bw, bh)
            b4 = pygame.Rect(bx, sc(160) + 3*(bh+sc(12)), bw, bh)
            b5 = pygame.Rect(bx, sc(160) + 4*(bh+sc(12)), bw, bh)
            b6 = pygame.Rect(bx, sc(160) + 5*(bh+sc(12)), bw, bh)
            btn(b1, T("play"), (50,200,80), b1.collidepoint(mx,my))
            btn(b2, T("shop"), (50,120,255), b2.collidepoint(mx,my))
            btn(b3, T("promo"), (150,50,255), b3.collidepoint(mx,my))
            btn(b4, T("stats"), (255,140,0), b4.collidepoint(mx,my))
            btn(b5, f"{T('lang')}: {'EN' if lang=='en' else 'RU'}", (100,100,100), b5.collidepoint(mx,my))
            btn(b6, T("exit"), (220,60,60), b6.collidepoint(mx,my))
            info_txt = F_S.render(f"{T('lvl')}: {lvl} | $: {m}", True, (255,255,255))
            scr.blit(info_txt, (sc(20), sc(15)))

        for e in pygame.event.get():
            if e.type == pygame.QUIT: save_game(); pygame.quit(); sys.exit()
            if e.type == pygame.MOUSEBUTTONDOWN:
                snd_click.play()
                if st == 0:
                    if b_en.collidepoint(e.pos): lang = "en"; st = 1; save_game()
                    if b_ru.collidepoint(e.pos): lang = "ru"; st = 1; save_game()
                elif st in (1, 2, 3):
                    if bn.collidepoint(e.pos):
                        st += 1
                        if st > 3: tut = True; save_game()
                else:
                    if b1.collidepoint(e.pos): play()
                    if b2.collidepoint(e.pos): shop()
                    if b3.collidepoint(e.pos): promo()
                    if b4.collidepoint(e.pos): stats()
                    if b5.collidepoint(e.pos):
                        lang = "ru" if lang == "en" else "en"
                        save_game()
                    if b6.collidepoint(e.pos): 
                        save_game()
                        pygame.quit()
                        sys.exit()
        pygame.display.flip(); clk.tick(60)

if __name__ == "__main__":
    main()

