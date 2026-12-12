"""New Year + Valentine's tall pins (1000x1500) for MoonCyclePlanner, in the existing pin style."""
import math, os
exec(open("/home/claude/pins/make_xmas_pins.py").read().split("tagf_big = lambda")[0])

P = "/home/claude/launch/pages"
R = "/home/claude/launch/photos"
OUTS = "/home/claude/pins/out-seasonal"
os.makedirs(OUTS, exist_ok=True)
CHAMPAGNE = (226, 196, 140)
BLUSH2 = (246, 232, 230)


def page(name, n):
    return Image.open(f"{P}/{name}-{n:02d}.png").convert("RGB")


def wheel(name, n, size):
    pg = page(name, n)
    return pg.crop((849 - 770, 933 - 770, 849 + 770, 933 + 770)).resize((size, size), Image.LANCZOS)


def heart(d, cx, cy, s, fill):
    pts = []
    for i in range(60):
        t = 2 * math.pi * i / 60
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((cx + x * s / 16, cy - y * s / 16))
    d.polygon(pts, fill=fill)


def hearts(c, n, seed, color, excl):
    rnd = random.Random(seed); d = ImageDraw.Draw(c); placed = 0
    while placed < n:
        x = rnd.uniform(40, W - 40); y = rnd.uniform(40, H - 110)
        if any(a <= x <= b and t <= y <= e for a, t, b, e in excl): continue
        heart(d, x, y, rnd.choice([7, 9, 12, 16]), color); placed += 1


def header3(c, label, title, sub, dark, label_col=None):
    y = header2(c, label, title, sub, dark)
    if label_col is not None:  # recolour label by redrawing over it
        d = ImageDraw.Draw(c)
    return y


def photo_block(c, path, top, fx=0.5, fy=0.45, inset=50):
    ph = Image.open(path).convert("RGB")
    c.paste(cover(ph, W - 2 * inset, H - 92 - top - 40, fx=fx, fy=fy), (inset, top))


def done(c, name, dark, bg, deco, seed):
    if deco == "sparkle":
        _draw_sparkles(c, 30, seed, CHAMPAGNE if dark else (214, 190, 140))
    else:
        hearts(c, 22, seed, (214, 120, 132) if not dark else (232, 160, 170),
               [(70, 40, 930, HB[0] + 25), (45, HB[0] + 25, W - 45, H - 100)])
    foot(c, dark, bg)
    gold_frame(c)
    p = os.path.join(OUTS, name)
    c.convert("RGB").save(p, "JPEG", quality=90, optimize=True, progressive=True)
    print("saved", name, os.path.getsize(p) // 1024, "KB")


CB, RQ = "Celestial-Bloom", "Rose-Quartz"

# ---------------- New Year ----------------
c = new(NIGHT); y = header2(c, "HELLO 2027", "Plan 2027 with the moon", "A fresh start, one wheel at a time", True)
photo_block(c, f"{R}/Celestial-Bloom-poster/02-room-wall.jpg", y + 40, fx=0.3, fy=0.4)
gift_tag(c, 770, y + 150, [("New year", lora(40)), ("FRESH START", pop(22, "Medium"))])
done(c, "ny-01-plan-2027-with-the-moon.jpg", True, NIGHT, "sparkle", 41)

c = new(CREAM); y = header2(c, "NEW YEAR, NEW PLANNER", "Your 2027 fresh start", "Plans · moon phases · zodiac · cycle", False)
shadow_paste(c, wheel(CB, 3, 840), 80, y + 60)
done(c, "ny-02-your-2027-fresh-start.jpg", False, CREAM, "sparkle", 42)

c = new(NIGHT); y = header2(c, "NEW YEAR INTENTIONS", "Set 2027 intentions by the moon", "An intention and top priorities every month", True)
page_card(c, f"{SRC}/cb-03.jpg", 110, y + 50, 780, crop_h=H - 92 - (y + 50) - 40)
done(c, "ny-03-set-2027-intentions-with-the-moon.jpg", True, NIGHT, "sparkle", 43)

c = new(CREAM); y = header2(c, "ALL OF 2027 AT A GLANCE", "Every full moon of 2027, mapped", "Full & new moons · eclipses · Mercury retrograde", False)
shadow_paste(c, wheel(CB, 2, 840), 80, y + 60)
done(c, "ny-04-every-full-moon-of-2027.jpg", False, CREAM, "sparkle", 44)

c = new(NIGHT); y = header2(c, "2027 RESET", "Make 2027 your most organized year", "Every day of the month on one page", True)
photo_block(c, f"{R}/Celestial-Bloom-poster/03-room-bath.jpg", y + 40, fx=0.5, fy=0.4)
done(c, "ny-05-most-organized-year.jpg", True, NIGHT, "sparkle", 45)

c = new(BLUSH); y = header2(c, "NEW YEAR · ROSE QUARTZ", "A pretty pink start to 2027", "Moon phases · zodiac · cycle tracker", False)
shadow_paste(c, wheel(RQ, 3, 840), 80, y + 60)
done(c, "ny-06-pretty-pink-start-to-2027.jpg", False, BLUSH, "sparkle", 46)

c = new(CREAM); y = header2(c, "NEW YEAR RITUAL", "Plan each month by the moon", "New moon: set intentions. Full moon: reflect.", False)
page_card(c, f"{SRC}/cb-01.jpg", 110, y + 50, 780, crop_h=H - 92 - (y + 50) - 40)
done(c, "ny-07-plan-each-month-by-the-moon.jpg", False, CREAM, "sparkle", 47)

c = new(NIGHT); y = header2(c, "INSTANT DOWNLOAD", "Print your 2027 tonight", "15 pages · US Letter + A4", True)
tw = 250; th = int(tw * 11 / 8.5); gx = (W - (3 * tw + 2 * 30)) / 2
for i, n in enumerate([2, 3, 4, 5, 6, 15]):
    t = page(CB, n).resize((tw, th), Image.LANCZOS)
    shadow_paste(c, t, int(gx + (i % 3) * (tw + 30)), int(y + 60 + (i // 3) * (th + 40)), radius=12, offset=6, alpha=90)
done(c, "ny-08-print-your-2027-tonight.jpg", True, NIGHT, "sparkle", 48)

# ---------------- Valentine's / Galentine's ----------------
c = new(BLUSH); y = header2(c, "VALENTINE'S GIFT FOR HER", "For the girl who loves the moon", "A printable 2027 moon calendar", False)
photo_block(c, f"{R}/Rose-Quartz-poster/02-room-wall.jpg", y + 40, fx=0.3, fy=0.4)
gift_tag(c, 770, y + 150, [("With love", lora(40)), ("INSTANT DOWNLOAD", pop(22, "Medium"))], border=ROSE_DK)
done(c, "val-01-for-the-girl-who-loves-the-moon.jpg", False, BLUSH, "hearts", 51)

c = new(CREAM); y = header2(c, "GALENTINE'S GIFT", "A gift for your astrology bestie", "Every moon sign, eclipse & full moon of 2027", False)
shadow_paste(c, wheel(CB, 2, 840), 80, y + 60)
done(c, "val-02-gift-for-your-astrology-bestie.jpg", False, CREAM, "hearts", 52)

c = new(BLUSH); y = header2(c, "SELF-LOVE PLANNER", "Plan your month, honor your cycle", "An undated cycle wheel to print every month", False)
shadow_paste(c, wheel(RQ, 15, 840), 80, y + 60)
done(c, "val-03-plan-your-month-honor-your-cycle.jpg", False, BLUSH, "hearts", 53)

c = new(BLUSH); y = header2(c, "PINK MOON PLANNER", "Pretty in pink for 2027", "Rose Quartz moon phase calendar", False)
page_card(c, f"{P}/Rose-Quartz-04.png", 110, y + 50, 780, crop_h=H - 92 - (y + 50) - 40)
done(c, "val-04-pretty-in-pink-for-2027.jpg", False, BLUSH, "hearts", 54)

c = new(CREAM); y = header2(c, "LAST-MINUTE VALENTINE'S", "A thoughtful gift, no shipping needed", "Instant download · print at home", False)
photo_block(c, f"{R}/Celestial-Bloom-poster/03-room-bath.jpg", y + 40, fx=0.5, fy=0.4)
done(c, "val-05-thoughtful-gift-no-shipping.jpg", False, CREAM, "hearts", 55)

c = new(NIGHT); y = header2(c, "VALENTINE'S DAY", "Her love language? Planning.", "Plans, moon phases & zodiac on one wheel", True)
shadow_paste(c, wheel(RQ, 3, 840), 80, y + 60)
done(c, "val-06-her-love-language-planning.jpg", True, NIGHT, "hearts", 56)

c = new(BLUSH); y = header2(c, "GIFT FOR HER", "Moon, zodiac & cycle on one wheel", "Rose Quartz printable for 2027", False)
page_card(c, f"{P}/Rose-Quartz-03.png", 110, y + 50, 780, crop_h=H - 92 - (y + 50) - 40)
done(c, "val-07-moon-zodiac-cycle-on-one-wheel.jpg", False, BLUSH, "hearts", 57)

c = new(CREAM); y = header2(c, "SELF-LOVE GIFT", "Treat yourself to a beautiful 2027", "15 printable pages in soft Rose Quartz", False)
tw = 250; th = int(tw * 11 / 8.5); gx = (W - (3 * tw + 2 * 30)) / 2
for i, n in enumerate([2, 3, 4, 5, 6, 15]):
    t = page(RQ, n).resize((tw, th), Image.LANCZOS)
    shadow_paste(c, t, int(gx + (i % 3) * (tw + 30)), int(y + 60 + (i // 3) * (th + 40)), radius=12, offset=6, alpha=60)
done(c, "val-08-treat-yourself-to-a-beautiful-2027.jpg", False, CREAM, "hearts", 58)
