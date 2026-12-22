"""Story tasarım aracı (1080x1920).

Rehberdeki görsel kurallar burada sabit:
- Bütün yazılar beyaz kutuda siyah. Önemli yerler kalın kırmızı ("kalin" ya da blok() içinde *yıldız*).
  Bordo ve altın kutu yok. Metne TL/₺ yazılmaz.
- Zemin: gönderinin kendi rengine uyar: zemin(*gonderi_rengi("kanit.png", (x0,y0,x1,y1))).
  Parametresiz zemin() akademi görsellerinin koyu yeşilidir. Ek arka plan görseli yok;
  bg() yalnızca kullanıcı arka plan fotoğrafı verdiyse kullanılır.
- Tırnaklı (serif) yazı, emojiler cümle sonunda.
- Yüz açık kalır: metin yüzün üstünde, kartlar yüzün altında.
- Metin en üstten başlamaz: üstteki ~250 px Instagram profil çubuğu ve müzik
  çıkartmasına ayrılır (UST). Bu yüzden üstte en fazla 3 kutu.
- Sosyal kanıt kartları düz (eğimsiz), küçük (varsayılan 440 px genişlik, 370-500 arası) ve ortalı;
  köşesi yuvarlatılmış, gölgeli. Kişisel bilgiler `card(..., whites=, blurs=)` ile kapatılır.
- Emojiler iPhone (Apple) emojisi. Set ilk kullanımda npm'den (emoji-datasource-apple)
  ~/.cache/story_emoji altına indirilir; inemezse Noto emojiye düşülür.
- Her story'de sağ altta #reklam.

Kullanım (örnek):

    from story_tasarim import *
    k = card("kanit.jpg", crop=(150, 0, 1040, 835), whites=[(180, 195, 340, 240)])
    img = zemin()                                 # fotoğraf verildiyse: yuz_kontrol(...), bg("foto.jpg")
    stack(img, ["Normal metin", ("Vurgu", "kalin")])       # y varsayılanı UST
    place(img, k, y=1080)                         # tek kart: düz, ortalı, 440 px
    # iki kart yan yana: place(img, a, x=135, y=1080, w=380); place(img, b, x=565, y=1080, w=380)
    save(img, "story_1.jpg")
"""
import os
import re
import shutil
import subprocess
import tarfile
import tempfile
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

W, H = 1080, 1920
UST = 250  # metnin başladığı y: üstü profil çubuğu + müzik çıkartması için boş kalır
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIFB = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
CHECK_FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
EMOJI = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)

STYLES = {
    "w": dict(font=SERIF, bg=(255, 255, 255, 245), fg=(25, 25, 25)),
    "kalin": dict(font=SERIFB, bg=(255, 255, 255, 245), fg=(200, 16, 32)),
}
ZEMIN = (25, 39, 26)  # akademi görsellerinin koyu yeşili
CHECK = "✓"


def _is_emoji(ch):
    o = ord(ch)
    return (o >= 0x1F000 or 0x2600 <= o <= 0x27BF) and ch != CHECK


def _clusters(word):
    out, i = [], 0
    while i < len(word):
        if _is_emoji(word[i]):
            j = i + 1
            while j < len(word) and (0x1F3FB <= ord(word[j]) <= 0x1F3FF or word[j] in "️‍"
                                     or word[j - 1] == "‍"):
                j += 1
            out.append(("e", word[i:j])); i = j
        else:
            j = i
            while j < len(word) and not _is_emoji(word[j]):
                j += 1
            out.append(("t", word[i:j])); i = j
    res = []
    for k, t in out:
        if k == "t" and CHECK in t:
            for n, part in enumerate(t.split(CHECK)):
                if n:
                    res.append(("c", CHECK))
                if part:
                    res.append(("t", part))
        else:
            res.append((k, t))
    return res


APPLE_VER = "16.0.0"
APPLE_DIR = os.path.expanduser(f"~/.cache/story_emoji/apple-{APPLE_VER}")
_apple_ok = None


def _apple_dir():
    """iPhone emoji PNG'lerini (64 px) bir kez indirip önbelleğe alır. Başarısızsa None."""
    global _apple_ok
    if _apple_ok is None:
        if not os.path.isdir(APPLE_DIR):
            url = f"https://registry.npmjs.org/emoji-datasource-apple/-/emoji-datasource-apple-{APPLE_VER}.tgz"
            try:
                with tempfile.TemporaryDirectory() as td:
                    tgz = os.path.join(td, "p.tgz")
                    subprocess.run(["curl", "-sfL", "-o", tgz, url], check=True, timeout=300)
                    with tarfile.open(tgz) as t:
                        ms = [m for m in t.getmembers()
                              if m.isfile() and m.name.startswith("package/img/apple/64/")]
                        t.extractall(td, members=ms)
                    os.makedirs(os.path.dirname(APPLE_DIR), exist_ok=True)
                    shutil.move(os.path.join(td, "package/img/apple/64"), APPLE_DIR)
            except Exception as e:
                print("Uyarı: iPhone emojileri indirilemedi, Noto kullanılacak:", e)
        _apple_ok = os.path.isdir(APPLE_DIR)
    return APPLE_DIR if _apple_ok else None


def _emoji_img(seq, size):
    d = _apple_dir()
    if d:
        cps = [f"{ord(c):x}" for c in seq]
        for name in ("-".join(cps), "-".join(c for c in cps if c != "fe0f")):
            p = os.path.join(d, name + ".png")
            if os.path.exists(p):
                return Image.open(p).convert("RGBA").resize((size, size), Image.LANCZOS)
    im = Image.new("RGBA", (200, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), seq, font=EMOJI, embedded_color=True)
    im = im.crop(im.getbbox() or (0, 0, 1, 1))
    r = size / im.height
    return im.resize((max(1, int(im.width * r)), size), Image.LANCZOS)


def _ww(s, font, es):
    return sum(font.getlength(t) if k == "t" else (es * 0.9 if k == "c" else es + 4) for k, t in _clusters(s))


def _wrap(text, font, maxw, es):
    lines, cur = [], ""
    for wd in text.split(" "):
        cand = (cur + " " + wd).strip()
        if _ww(cand, font, es) <= maxw or not cur:
            cur = cand
        else:
            lines.append(cur); cur = wd
    lines.append(cur)
    return lines


def box(img, text, y, style="w", size=42, maxw=900):
    """Ortalanmış tek kutu çizer, kutunun alt y'sini döndürür."""
    st = STYLES[style]
    text = re.sub(r" (?=[\U0001F000-\U0001FFFF☀-➿])", " ", text)  # emoji satır başına düşmesin
    font = ImageFont.truetype(st["font"], size)
    es = int(size * 0.95)
    padx, pady = 22, 12
    lines = _wrap(text, font, maxw - 2 * padx, es)
    lh = int(size * 1.18)
    bw = int(max(_ww(l, font, es) for l in lines) + 2 * padx)
    bh = lh * len(lines) + 2 * pady
    x0 = (W - bw) // 2
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle([x0, y, x0 + bw, y + bh], fill=st["bg"])
    img.alpha_composite(ov)
    d = ImageDraw.Draw(img)
    asc = font.getmetrics()[0]
    for i, l in enumerate(lines):
        x = (W - _ww(l, font, es)) / 2
        ty = y + pady + i * lh
        for k, s in _clusters(l):
            if k == "t":
                d.text((x, ty), s, font=font, fill=st["fg"]); x += font.getlength(s)
            elif k == "c":
                d.text((x, ty), s, font=ImageFont.truetype(CHECK_FONT, int(size * 0.85)), fill=st["fg"]); x += es * 0.9
            else:
                img.alpha_composite(_emoji_img(s, es), (int(x + 2), int(ty + asc - es + es * 0.12))); x += es + 4
    return y + bh


def stack(img, items, y=UST, gap=6, size=42):
    """Alt alta kutular. item: "metin" (beyaz) ya da ("metin", "kalin"[, boyut])."""
    for it in items:
        if isinstance(it, str):
            it = (it, "w", size)
        elif len(it) == 2:
            it = (it[0], it[1], size)
        y = box(img, it[0], y, it[1], it[2]) + gap
    return y


MODERN_URL = "https://raw.githubusercontent.com/google/fonts/main/ofl/notoserif/NotoSerif%5Bwdth%2Cwght%5D.ttf"
MODERN = os.path.expanduser("~/.cache/story_emoji/NotoSerif.ttf")


def modern(size, wght=400, wdth=91):
    """Başarı story'lerinin yazı tipi (dar Noto Serif); inemezse Liberation Serif."""
    if not os.path.exists(MODERN):
        os.makedirs(os.path.dirname(MODERN), exist_ok=True)
        subprocess.run(["curl", "-sfL", "-o", MODERN, MODERN_URL], timeout=120)
    try:
        f = ImageFont.truetype(MODERN, size)
        f.set_variation_by_axes([wght, wdth] if f.get_variation_axes()[0]["maximum"] > 200 else [wdth, wght])
        return f
    except OSError:
        return ImageFont.truetype(SERIF, size)


KIRMIZI = (200, 16, 32)


def blok(img, text, y, x=None, w=800, size=40):
    """Başarı story metni: tek beyaz blok, ortalı siyah yazı. Paragraflar \\n ile ayrılır.
    *yıldız arası* önemli yerler kırmızı ve kalın yazılır.
    x: bloğun sol kenarı (verilmezse ortalı). Alt y'yi döndürür."""
    font, kalin, es = modern(size), modern(size, 650), int(size * 1.05)
    text = re.sub(r" (?=[\U0001F000-\U0001FFFF☀-➿])", "\u00a0", text)
    lines = []  # her satır: [(tür, metin, kırmızı mı)]
    for p in text.split("\n"):
        duz, bayrak, on = "", [], False
        for ch in p:
            if ch == "*":
                on = not on
            else:
                duz += ch; bayrak.append(on)
        i = 0
        for l in _wrap(duz, kalin, w - 44, es):
            par, j = [], i
            for k, t in _clusters(l):
                if k == "e":
                    par.append((k, t, False)); j += len(t); continue
                for ch in t:
                    if par and par[-1][0] == k and par[-1][2] == bayrak[j]:
                        par[-1] = (k, par[-1][1] + ch, bayrak[j])
                    else:
                        par.append((k, ch, bayrak[j]))
                    j += 1
            lines.append(par); i = j + 1
    gen = lambda k, t, r: es + 4 if k == "e" else (kalin if r else font).getlength(t)
    lh = int(size * 1.24)
    x = (W - w) // 2 if x is None else x
    h = lh * len(lines) + 34
    d = ImageDraw.Draw(img)
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    for i, l in enumerate(lines):
        cx, base = x + (w - sum(gen(*q) for q in l)) / 2, y + 17 + i * lh + int(size * 0.98)
        for k, t, r in l:
            if k == "e":
                img.alpha_composite(_emoji_img(t, es), (int(cx + 2), int(base - es * 0.86)))
            else:
                d.text((cx, base), t, font=kalin if r else font, fill=KIRMIZI if r else (15, 15, 15), anchor="ls")
            cx += gen(k, t, r)
    return y + h


def reklam_beyaz(img, x, y, size=34):
    """Kutusuz, altı çizili beyaz #reklam."""
    f = modern(size)
    d = ImageDraw.Draw(img)
    d.text((x, y), "#reklam", font=f, fill="white", anchor="ls")
    d.line([(x, y + 9), (x + f.getlength("#reklam"), y + 9)], fill="white", width=2)


def reklam(img):
    font = ImageFont.truetype(SERIF, 30)
    t = "#reklam"
    w = font.getlength(t)
    x, y = W - w - 90, 1780
    d = ImageDraw.Draw(img)
    d.rectangle([x - 10, y - 6, x + w + 10, y + 40], fill=(255, 255, 255))
    d.text((x, y), t, font=font, fill=(20, 20, 20))
    d.line([(x, y + 33), (x + w, y + 33)], fill=(20, 20, 20), width=2)


def zemin(renk=ZEMIN, alt=None):
    """Düz renk zemin; alt verilirse yukarıdan aşağı yumuşak geçiş."""
    if alt is None:
        return Image.new("RGBA", (W, H), renk + (255,))
    m = Image.linear_gradient("L").resize((W, H))
    return Image.composite(Image.new("RGB", (W, H), alt), Image.new("RGB", (W, H), renk), m).convert("RGBA")


def gonderi_rengi(path, kutu):
    """Ekran görüntüsünün zemin şeridinden (kutu: x0, y0, x1, y1) üst ve alt rengi alır."""
    im = Image.open(path).convert("RGB").crop(kutu)

    def ort(p):
        px = sorted(p.resize((40, 40)).getdata(), key=sum)
        return px[len(px) // 2]
    return ort(im.crop((0, 0, im.width, im.height // 4))), ort(im.crop((0, im.height * 3 // 4, im.width, im.height)))


def bg(path, fx=0.5, fy=0.5):
    """Fotoğrafı 1080x1920'ye doldurup kırpar (fx/fy: kırpma odağı 0-1)."""
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    l, t = int((im.width - W) * fx), int((im.height - H) * fy)
    return im.crop((l, t, l + W, t + H)).convert("RGBA")


def yuz_kontrol(path, out, fx=0.5, fy=0.5):
    """Arka planı 100 px'lik çizgilerle kaydeder; yüz aralığını bulup metni ona göre yerleştirmek için."""
    im = bg(path, fx, fy)
    d = ImageDraw.Draw(im)
    for y in range(0, H, 100):
        d.line([(0, y), (W, y)], fill=(255, 0, 0), width=2)
        d.text((6, y + 4), str(y), fill=(255, 0, 0))
    im.convert("RGB").resize((540, 960)).save(out)


def card(path, crop, whites=(), blurs=()):
    """Sosyal kanıt kartı: önce kişisel bilgileri kapatır (whites: beyaz kutu, blurs: bulanık),
    sonra kırpar. Koordinatlar orijinal ekran görüntüsüne göre (x0, y0, x1, y1).
    Profil fotoğrafları kırpma ile dışarıda bırakılır."""
    im = Image.open(path).convert("RGB")
    d = ImageDraw.Draw(im)
    for r in whites:
        d.rounded_rectangle(r, 8, fill=(255, 255, 255))
    for r in blurs:
        reg = im.crop(r).resize((8, 8)).resize((r[2] - r[0], r[3] - r[1]), Image.NEAREST).filter(ImageFilter.GaussianBlur(6))
        im.paste(reg, r[:2])
    return im.crop(crop)


def place(img, c, y, x=None, w=440, angle=0):
    """Kartı yuvarlatılmış köşe + gölge ile yerleştirir; kartın alt y'sini döndürür.
    Varsayılan: düz (angle=0), 440 px, x verilmezse yatayda ortalı."""
    if x is None:
        x = (W - w) // 2
    r = w / c.width
    c = c.resize((int(c.width * r), int(c.height * r)), Image.LANCZOS).convert("RGBA")
    m = Image.new("L", c.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, c.width - 1, c.height - 1], 26, fill=255)
    c.putalpha(m)
    sh = Image.new("RGBA", (c.width + 60, c.height + 60), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 36, c.width + 30, c.height + 36], 26, fill=(0, 0, 0, 90))
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    sh.alpha_composite(c, (30, 30))
    if angle:
        sh = sh.rotate(angle, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(sh, (int(x - 30), int(y - 30)))
    return y + c.height


def save(img, out):
    reklam(img)
    img.convert("RGB").save(out, quality=93)


def onizleme(paths, out, h=640):
    """Seriyi yan yana tek görselde gösterir."""
    ims = [Image.open(p) for p in paths]
    ims = [i.resize((int(i.width * h / i.height), h)) for i in ims]
    c = Image.new("RGB", (sum(i.width + 8 for i in ims), h), "white")
    x = 0
    for i in ims:
        c.paste(i, (x, 0)); x += i.width + 8
    c.save(out)
