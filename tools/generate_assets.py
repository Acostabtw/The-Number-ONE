from pathlib import Path
from PIL import Image, ImageEnhance
import math

ROOT = Path(__file__).resolve().parent.parent
PRODUCTS = ROOT / "assets" / "products"
SOCIAL = ROOT / "assets" / "social"
PRODUCTS.mkdir(parents=True, exist_ok=True)
SOCIAL.mkdir(parents=True, exist_ok=True)


def common_defs(glow="#2fb8ff", glow2="#0d6fff"):
    return f"""
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0d1622"/>
      <stop offset="0.48" stop-color="#080d14"/>
      <stop offset="1" stop-color="#04070b"/>
    </linearGradient>
    <radialGradient id="glow" cx="50%" cy="41%" r="59%">
      <stop offset="0" stop-color="{glow}" stop-opacity="0.42"/>
      <stop offset="0.47" stop-color="{glow}" stop-opacity="0.12"/>
      <stop offset="1" stop-color="{glow}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow2" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="{glow2}" stop-opacity="0.34"/>
      <stop offset="1" stop-color="{glow2}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="38" height="38" patternUnits="userSpaceOnUse">
      <path d="M 38 0 L 0 0 0 38" fill="none" stroke="#a8dcff" stroke-opacity="0.055" stroke-width="1"/>
    </pattern>
    <linearGradient id="whiteBody" x1="0" y1="0" x2="0.9" y2="1">
      <stop offset="0" stop-color="#ffffff"/>
      <stop offset="0.45" stop-color="#e8eef5"/>
      <stop offset="1" stop-color="#a9b8c8"/>
    </linearGradient>
    <linearGradient id="whiteEdge" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#8e9dab"/>
      <stop offset="0.22" stop-color="#f6f9fc"/>
      <stop offset="0.62" stop-color="#d7e1eb"/>
      <stop offset="1" stop-color="#8493a3"/>
    </linearGradient>
    <linearGradient id="darkBody" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#2b3645"/>
      <stop offset="0.4" stop-color="#121923"/>
      <stop offset="1" stop-color="#06090d"/>
    </linearGradient>
    <linearGradient id="steel" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#7d8b9a"/>
      <stop offset="0.2" stop-color="#f2f6f9"/>
      <stop offset="0.48" stop-color="#c7d2dc"/>
      <stop offset="0.76" stop-color="#edf3f8"/>
      <stop offset="1" stop-color="#778594"/>
    </linearGradient>
    <linearGradient id="blueAccent" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#7ce8ff"/>
      <stop offset="0.48" stop-color="#2fb8ff"/>
      <stop offset="1" stop-color="#0b78ee"/>
    </linearGradient>
    <linearGradient id="screen" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#12293d"/>
      <stop offset="0.48" stop-color="#0c5590"/>
      <stop offset="1" stop-color="#07111d"/>
    </linearGradient>
    <filter id="blur" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="20"/>
    </filter>
    <filter id="shadow" x="-50%" y="-50%" width="200%" height="200%">
      <feDropShadow dx="0" dy="22" stdDeviation="22" flood-color="#000000" flood-opacity="0.55"/>
    </filter>
    <filter id="softShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#000000" flood-opacity="0.38"/>
    </filter>
  </defs>"""


def base_open(glow="#2fb8ff", glow2="#0d6fff"):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" viewBox="0 0 600 600" fill="none">
{common_defs(glow, glow2)}
  <rect width="600" height="600" fill="url(#bg)"/>
  <rect width="600" height="600" fill="url(#grid)"/>
  <circle cx="300" cy="285" r="305" fill="url(#glow)"/>
  <circle cx="492" cy="104" r="180" fill="url(#glow2)" opacity="0.65"/>
  <line x1="32" y1="548" x2="568" y2="548" stroke="#8ed8ff" stroke-opacity="0.12"/>
  <text x="32" y="572" fill="#7892a9" font-family="Arial, sans-serif" font-size="9" font-weight="700" letter-spacing="2.4">THE NUMBER ONE</text>
  <text x="568" y="572" text-anchor="end" fill="#7892a9" font-family="Arial, sans-serif" font-size="9" font-weight="700" letter-spacing="2.4">{LABELS['current']}</text>
"""


LABELS = {"current": "MATURÍN"}


def make(name, label, content, glow="#2fb8ff", glow2="#0d6fff"):
    LABELS["current"] = label.upper()
    svg = base_open(glow, glow2) + content + "\n</svg>\n"
    (PRODUCTS / name).write_text(svg, encoding="utf-8")


def phone_front(x=194, y=70, w=212, h=456, rotate=5, brand_text="THE NUMBER ONE"):
    cx = x + w / 2
    return f"""
  <g transform="rotate({rotate} {cx} 300)" filter="url(#shadow)">
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="38" fill="url(#whiteEdge)" stroke="#728191" stroke-width="1.5"/>
    <rect x="{x+5}" y="{y+5}" width="{w-10}" height="{h-10}" rx="34" fill="#090b0f"/>
    <rect x="{x+12}" y="{y+12}" width="{w-24}" height="{h-24}" rx="27" fill="url(#screen)"/>
    <path d="M {x+12} {y+150} C {x+70} {y+115}, {x+115} {y+220}, {x+w-12} {y+140} L {x+w-12} {y+h-39} Q {x+w-12} {y+h-12} {x+w-39} {y+h-12} L {x+39} {y+h-12} Q {x+12} {y+h-12} {x+12} {y+h-39} Z" fill="#0b78ee" opacity="0.38"/>
    <path d="M {x+12} {y+270} C {x+85} {y+210}, {x+145} {y+380}, {x+w-12} {y+280} L {x+w-12} {y+h-39} Q {x+w-12} {y+h-12} {x+w-39} {y+h-12} L {x+39} {y+h-12} Q {x+12} {y+h-12} {x+12} {y+h-39} Z" fill="#071523" opacity="0.9"/>
    <circle cx="{cx}" cy="{y+220}" r="100" fill="#2fb8ff" opacity="0.18" filter="url(#blur)"/>
    <text x="{cx}" y="{y+250}" text-anchor="middle" fill="#f5fbff" opacity="0.86" font-family="Arial, sans-serif" font-size="90" font-weight="900" letter-spacing="-7">01</text>
    <text x="{cx}" y="{y+276}" text-anchor="middle" fill="#9fdfff" opacity="0.85" font-family="Arial, sans-serif" font-size="8" font-weight="700" letter-spacing="2.6">{brand_text}</text>
    <rect x="{cx-45}" y="{y+20}" width="90" height="25" rx="12.5" fill="#030506"/>
    <circle cx="{cx+29}" cy="{y+32.5}" r="4.5" fill="#173e57"/>
    <circle cx="{cx+29}" cy="{y+32.5}" r="1.8" fill="#4dc8ff"/>
    <text x="{x+28}" y="{y+41}" fill="#dcefff" font-family="Arial, sans-serif" font-size="9" font-weight="700">9:41</text>
    <path d="M {x+w-55} {y+35} h 16 M {x+w-47} {y+31} v 8" stroke="#dcefff" stroke-width="1.2" opacity="0.85"/>
    <rect x="{x+w-33}" y="{y+31}" width="12" height="7" rx="2" stroke="#dcefff" stroke-width="1" opacity="0.8"/>
    <path d="M {x+30} {y+h-52} h 54" stroke="#ffffff" stroke-opacity="0.55" stroke-width="2" stroke-linecap="round"/>
    <path d="M {x+30} {y+h-44} h 32" stroke="#ffffff" stroke-opacity="0.22" stroke-width="2" stroke-linecap="round"/>
    <rect x="{x+w-3}" y="{y+104}" width="4" height="54" rx="2" fill="#778899"/>
    <rect x="{x-1}" y="{y+92}" width="4" height="32" rx="2" fill="#778899"/>
    <rect x="{x-1}" y="{y+136}" width="4" height="58" rx="2" fill="#778899"/>
  </g>"""


def phone_back(x=190, y=72, w=220, h=456, rotate=-7, body="url(#steel)", camera="circle", logo="HUAWEI", accent="#4dd8ff"):
    cx = x + w / 2
    if camera == "circle":
        cam = f"""
    <circle cx="{x+70}" cy="{y+78}" r="55" fill="#0a1118" stroke="#8395a6" stroke-width="1.5"/>
    <circle cx="{x+70}" cy="{y+78}" r="43" fill="url(#darkBody)"/>
    <circle cx="{x+56}" cy="{y+65}" r="16" fill="#07131e" stroke="#3b7fa1" stroke-width="2"/>
    <circle cx="{x+84}" cy="{y+78}" r="16" fill="#07131e" stroke="#3b7fa1" stroke-width="2"/>
    <circle cx="{x+68}" cy="{y+99}" r="10" fill="#07131e" stroke="#35576c" stroke-width="1.5"/>
    <circle cx="{x+97}" cy="{y+103}" r="4" fill="{accent}"/>"""
    elif camera == "pill":
        cam = f"""
    <rect x="{x+40}" y="{y+34}" width="{w-80}" height="70" rx="35" fill="#0a1118" stroke="#8ca1b1" stroke-width="1.2"/>
    <circle cx="{x+64}" cy="{y+69}" r="20" fill="#07131e" stroke="#3b7fa1" stroke-width="2"/>
    <circle cx="{x+107}" cy="{y+69}" r="20" fill="#07131e" stroke="#3b7fa1" stroke-width="2"/>
    <circle cx="{x+146}" cy="{y+69}" r="8" fill="{accent}"/>"""
    else:
        cam = f"""
    <circle cx="{cx}" cy="{y+82}" r="68" fill="#0a1118" stroke="#7e92a5" stroke-width="1.5"/>
    <circle cx="{cx}" cy="{y+82}" r="52" fill="url(#darkBody)"/>
    <circle cx="{cx-18}" cy="{y+65}" r="18" fill="#07131e" stroke="#3b7fa1" stroke-width="2"/>
    <circle cx="{cx+20}" cy="{y+75}" r="18" fill="#07131e" stroke="#3b7fa1" stroke-width="2"/>
    <circle cx="{cx-2}" cy="{y+104}" r="13" fill="#07131e" stroke="#35576c" stroke-width="1.5"/>
    <circle cx="{cx+37}" cy="{y+108}" r="4" fill="{accent}"/>"""
    return f"""
  <g transform="rotate({rotate} {cx} 300)" filter="url(#shadow)">
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="38" fill="{body}" stroke="#8b9cac" stroke-width="1.5"/>
    <rect x="{x+5}" y="{y+5}" width="{w-10}" height="{h-10}" rx="34" fill="#0b1016" opacity="0.16"/>
    <path d="M {x+8} {y+48} C {x+60} {y+2}, {x+150} {y+8}, {x+w-8} {y+58}" stroke="#ffffff" stroke-opacity="0.32" stroke-width="2"/>
    {cam}
    <text x="{cx}" y="{y+h-86}" text-anchor="middle" fill="#eef7ff" opacity="0.92" font-family="Arial, sans-serif" font-size="16" font-weight="700" letter-spacing="4">{logo}</text>
    <text x="{cx}" y="{y+h-60}" text-anchor="middle" fill="#93dfff" opacity="0.7" font-family="Arial, sans-serif" font-size="8" font-weight="700" letter-spacing="3">INTELIGENCIA &amp; TECNOLOGÍA</text>
    <rect x="{x+w-2}" y="{y+100}" width="3" height="56" rx="1.5" fill="#4c5d6d"/>
    <rect x="{x-1}" y="{y+120}" width="3" height="42" rx="1.5" fill="#4c5d6d"/>
  </g>"""


# iPhone 15 Pro Max
make(
    "iphone-15.svg",
    "SMARTPHONE",
    phone_front() + """
  <g filter="url(#softShadow)">
    <rect x="392" y="381" width="154" height="62" rx="17" fill="#091019" fill-opacity="0.82" stroke="#ffffff" stroke-opacity="0.12"/>
    <text x="413" y="406" fill="#eff8ff" font-family="Arial, sans-serif" font-size="9" font-weight="700" letter-spacing="1.6">TITANIUM</text>
    <text x="413" y="424" fill="#7edcff" font-family="Arial, sans-serif" font-size="8" letter-spacing="1.3">A17 PRO · 256 GB</text>
  </g>
  <circle cx="458" cy="137" r="5" fill="#7ce8ff" opacity="0.9"/>
  <path d="M 477 111 v 24 M 465 123 h 24" stroke="#7ce8ff" stroke-width="1.4" opacity="0.5"/>
""",
)

# Huawei Nova Y73
make(
    "huawei-nova-y73.svg",
    "SMARTPHONE",
    phone_back(rotate=-9, body="url(#blueAccent)", camera="pill", logo="HUAWEI", accent="#9af4ff") + """
  <g filter="url(#softShadow)">
    <rect x="388" y="372" width="160" height="64" rx="18" fill="#07111b" fill-opacity="0.88" stroke="#74ddff" stroke-opacity="0.18"/>
    <text x="409" y="397" fill="#eefaff" font-family="Arial, sans-serif" font-size="9" font-weight="700" letter-spacing="1.4">NOVA Y73</text>
    <text x="409" y="415" fill="#79dcff" font-family="Arial, sans-serif" font-size="8" letter-spacing="1.2">256 GB · 8 GB RAM</text>
  </g>
  <path d="M 126 144 h 46 M 149 121 v 46" stroke="#80e8ff" stroke-width="1.3" opacity="0.42"/>
""",
    glow="#33d6ff",
    glow2="#087dff",
)

# Infinix Note 40 Pro
make(
    "infinix-note-40.svg",
    "SMARTPHONE",
    phone_back(rotate=7, body="url(#darkBody)", camera="center", logo="Infinix", accent="#3ec8ff") + """
  <circle cx="300" cy="332" r="102" stroke="#2fb8ff" stroke-opacity="0.24" stroke-width="2"/>
  <circle cx="300" cy="332" r="124" stroke="#2fb8ff" stroke-opacity="0.08" stroke-width="1"/>
  <g filter="url(#softShadow)">
    <rect x="382" y="394" width="164" height="64" rx="18" fill="#081018" fill-opacity="0.88" stroke="#ffffff" stroke-opacity="0.12"/>
    <text x="404" y="419" fill="#f0f9ff" font-family="Arial, sans-serif" font-size="9" font-weight="700" letter-spacing="1.5">NOTE 40 PRO</text>
    <text x="404" y="437" fill="#78ddff" font-family="Arial, sans-serif" font-size="8" letter-spacing="1.2">70W · 256 GB</text>
  </g>
""",
    glow="#1ca7ff",
    glow2="#734cff",
)

# Honor Magic 6 Lite
make(
    "honor-magic-6.svg",
    "SMARTPHONE",
    phone_back(rotate=-5, body="url(#whiteBody)", camera="circle", logo="HONOR", accent="#72e3ff") + """
  <g filter="url(#softShadow)">
    <rect x="382" y="374" width="166" height="64" rx="18" fill="#081018" fill-opacity="0.88" stroke="#ffffff" stroke-opacity="0.12"/>
    <text x="403" y="399" fill="#f0f9ff" font-family="Arial, sans-serif" font-size="9" font-weight="700" letter-spacing="1.5">MAGIC 6 LITE</text>
    <text x="403" y="417" fill="#78ddff" font-family="Arial, sans-serif" font-size="8" letter-spacing="1.2">OLED · 256 GB</text>
  </g>
  <g opacity="0.72">
    <path d="M 122 178 l 4 11 11 4 -11 4 -4 11 -4 -11 -11 -4 11 -4z" fill="#dff8ff"/>
    <circle cx="474" cy="312" r="3" fill="#7ce8ff"/>
  </g>
""",
    glow="#b9e8ff",
    glow2="#2fb8ff",
)

# X-Rooc power bank
make(
    "xrooc-powerbank.svg",
    "CARGA RÁPIDA",
    """
  <ellipse cx="300" cy="455" rx="158" ry="28" fill="#000000" opacity="0.45" filter="url(#blur)"/>
  <g transform="rotate(-6 300 300)" filter="url(#shadow)">
    <rect x="138" y="205" width="324" height="204" rx="30" fill="url(#whiteBody)" stroke="#a6b8c8" stroke-width="1.5"/>
    <rect x="138" y="205" width="324" height="204" rx="30" fill="url(#blueAccent)" opacity="0.06"/>
    <rect x="174" y="236" width="130" height="88" rx="17" fill="#071019" stroke="#3f5a70" stroke-width="1"/>
    <text x="194" y="277" fill="#7ce8ff" font-family="Arial, sans-serif" font-size="31" font-weight="900" letter-spacing="-1">20K</text>
    <text x="194" y="298" fill="#7f9cb2" font-family="Arial, sans-serif" font-size="8" font-weight="700" letter-spacing="1.8">mAh · PD 22.5W</text>
    <rect x="194" y="308" width="42" height="4" rx="2" fill="#2fb8ff"/>
    <rect x="240" y="308" width="20" height="4" rx="2" fill="#2fb8ff" opacity="0.65"/>
    <rect x="264" y="308" width="20" height="4" rx="2" fill="#2fb8ff" opacity="0.35"/>
    <g fill="#2fb8ff">
      <circle cx="340" cy="257" r="3"/>
      <circle cx="356" cy="257" r="3" opacity="0.7"/>
      <circle cx="372" cy="257" r="3" opacity="0.4"/>
      <circle cx="388" cy="257" r="3" opacity="0.2"/>
    </g>
    <text x="340" y="285" fill="#54697c" font-family="Arial, sans-serif" font-size="8" font-weight="700" letter-spacing="1.5">FAST CHARGE</text>
    <rect x="338" y="355" width="44" height="15" rx="7.5" fill="#1b2733"/>
    <rect x="390" y="355" width="30" height="15" rx="7.5" fill="#1b2733"/>
    <text x="168" y="382" fill="#273747" font-family="Arial, sans-serif" font-size="12" font-weight="900" letter-spacing="2.2">X-ROOC</text>
    <path d="M 336 374 h 76" stroke="#94a8b9" stroke-width="2" stroke-linecap="round" opacity="0.65"/>
  </g>
  <g filter="url(#softShadow)">
    <rect x="402" y="132" width="142" height="56" rx="16" fill="#08111a" fill-opacity="0.9" stroke="#63d8ff" stroke-opacity="0.18"/>
    <text x="421" y="155" fill="#f1faff" font-family="Arial, sans-serif" font-size="9" font-weight="700" letter-spacing="1.3">CARGA RÁPIDA</text>
    <text x="421" y="172" fill="#70dcff" font-family="Arial, sans-serif" font-size="8" letter-spacing="1">22.5W · 20.000 mAh</text>
  </g>
""",
    glow="#2fb8ff",
    glow2="#0b65e8",
)

# X-Rooc 35W charger
make(
    "xrooc-charger.svg",
    "CARGA RÁPIDA",
    """
  <ellipse cx="300" cy="466" rx="132" ry="24" fill="#000000" opacity="0.5" filter="url(#blur)"/>
  <g transform="rotate(-4 300 300)" filter="url(#shadow)">
    <rect x="246" y="138" width="30" height="76" rx="8" fill="#aebac6"/>
    <rect x="320" y="138" width="30" height="76" rx="8" fill="#aebac6"/>
    <rect x="246" y="156" width="30" height="46" rx="6" fill="#e6edf4"/>
    <rect x="320" y="156" width="30" height="46" rx="6" fill="#e6edf4"/>
    <rect x="172" y="188" width="256" height="252" rx="50" fill="url(#whiteBody)" stroke="#a6b8c8" stroke-width="1.5"/>
    <path d="M 188 220 C 240 196, 353 199, 412 228" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity="0.74"/>
    <text x="300" y="325" text-anchor="middle" fill="#101b27" font-family="Arial, sans-serif" font-size="66" font-weight="900" letter-spacing="-4">35W</text>
    <text x="300" y="351" text-anchor="middle" fill="#547086" font-family="Arial, sans-serif" font-size="9" font-weight="700" letter-spacing="2.2">GAN FAST CHARGE</text>
    <text x="300" y="402" text-anchor="middle" fill="#2a3a49" font-family="Arial, sans-serif" font-size="11" font-weight="900" letter-spacing="2.6">X-ROOC</text>
    <rect x="250" y="416" width="44" height="11" rx="5.5" fill="#1a2733"/>
    <rect x="306" y="416" width="44" height="11" rx="5.5" fill="#1a2733"/>
    <circle cx="384" cy="219" r="4" fill="#2fb8ff"/>
  </g>
  <g filter="url(#softShadow)">
    <rect x="392" y="359" width="154" height="60" rx="17" fill="#08111a" fill-opacity="0.9" stroke="#63d8ff" stroke-opacity="0.18"/>
    <text x="411" y="382" fill="#f1faff" font-family="Arial, sans-serif" font-size="9" font-weight="700" letter-spacing="1.3">3 PUERTOS</text>
    <text x="411" y="400" fill="#70dcff" font-family="Arial, sans-serif" font-size="8" letter-spacing="1.1">USB-C · USB-A</text>
  </g>
""",
    glow="#2fb8ff",
    glow2="#0b65e8",
)

# 1Hora 100W cable
make(
    "cable-1hora.svg",
    "CARGA RÁPIDA",
    """
  <ellipse cx="300" cy="456" rx="166" ry="24" fill="#000000" opacity="0.42" filter="url(#blur)"/>
  <g filter="url(#shadow)">
    <path d="M 215 174 C 129 218, 134 345, 228 376 C 325 407, 414 349, 404 272 C 395 205, 308 187, 262 236 C 218 282, 247 346, 307 345 C 355 344, 374 310, 363 284" fill="none" stroke="#5c7184" stroke-width="26" stroke-linecap="round"/>
    <path d="M 215 174 C 129 218, 134 345, 228 376 C 325 407, 414 349, 404 272 C 395 205, 308 187, 262 236 C 218 282, 247 346, 307 345 C 355 344, 374 310, 363 284" fill="none" stroke="#dce8f3" stroke-width="18" stroke-linecap="round"/>
    <path d="M 215 174 C 129 218, 134 345, 228 376 C 325 407, 414 349, 404 272 C 395 205, 308 187, 262 236 C 218 282, 247 346, 307 345 C 355 344, 374 310, 363 284" fill="none" stroke="#ffffff" stroke-opacity="0.7" stroke-width="3" stroke-linecap="round" stroke-dasharray="2 14"/>
    <rect x="184" y="143" width="56" height="28" rx="10" fill="#e7eef5" stroke="#8fa0b0"/>
    <rect x="178" y="150" width="12" height="14" rx="4" fill="#b6c5d3"/>
    <rect x="349" y="275" width="46" height="26" rx="10" fill="#e7eef5" stroke="#8fa0b0"/>
    <rect x="388" y="281" width="12" height="14" rx="4" fill="#b6c5d3"/>
  </g>
  <g filter="url(#softShadow)">
    <rect x="371" y="130" width="160" height="62" rx="17" fill="#08111a" fill-opacity="0.9" stroke="#63d8ff" stroke-opacity="0.18"/>
    <text x="391" y="154" fill="#f1faff" font-family="Arial, sans-serif" font-size="9" font-weight="700" letter-spacing="1.4">100W</text>
    <text x="391" y="172" fill="#70dcff" font-family="Arial, sans-serif" font-size="8" letter-spacing="1.1">USB-C A USB-C</text>
  </g>
  <text x="95" y="377" fill="#72dcff" font-family="Arial, sans-serif" font-size="9" font-weight="700" letter-spacing="2">1HORA</text>
""",
    glow="#35c4ff",
    glow2="#0b65e8",
)

# 1Hora wireless earbuds
make(
    "earbuds-1hora.svg",
    "AUDIO",
    """
  <ellipse cx="300" cy="455" rx="164" ry="24" fill="#000000" opacity="0.46" filter="url(#blur)"/>
  <g filter="url(#shadow)">
    <rect x="166" y="314" width="268" height="142" rx="54" fill="url(#whiteBody)" stroke="#a9bac9" stroke-width="1.5"/>
    <rect x="166" y="314" width="268" height="142" rx="54" fill="#2fb8ff" opacity="0.045"/>
    <path d="M 178 356 C 230 332, 370 332, 422 356" stroke="#ffffff" stroke-opacity="0.7" stroke-width="2"/>
    <circle cx="300" cy="399" r="4" fill="#2fb8ff"/>
    <text x="300" y="432" text-anchor="middle" fill="#2d3a47" font-family="Arial, sans-serif" font-size="11" font-weight="900" letter-spacing="2.5">1HORA</text>
    <g transform="translate(0 -10)">
      <g transform="rotate(-8 235 250)">
        <ellipse cx="235" cy="231" rx="31" ry="38" fill="url(#whiteBody)" stroke="#a8b8c6"/>
        <rect x="226" y="251" width="18" height="63" rx="9" fill="#eef3f8" stroke="#a8b8c6"/>
        <circle cx="235" cy="230" r="14" fill="#dfe8f0"/>
        <circle cx="235" cy="230" r="6" fill="#2fb8ff" opacity="0.7"/>
      </g>
      <g transform="rotate(10 365 250)">
        <ellipse cx="365" cy="231" rx="31" ry="38" fill="url(#whiteBody)" stroke="#a8b8c6"/>
        <rect x="356" y="251" width="18" height="63" rx="9" fill="#eef3f8" stroke="#a8b8c6"/>
        <circle cx="365" cy="230" r="14" fill="#dfe8f0"/>
        <circle cx="365" cy="230" r="6" fill="#2fb8ff" opacity="0.7"/>
      </g>
    </g>
    <path d="M 166 334 C 146 296, 169 235, 216 210" stroke="#69dbff" stroke-opacity="0.42" stroke-width="2" stroke-linecap="round"/>
    <path d="M 434 334 C 454 296, 431 235, 384 210" stroke="#69dbff" stroke-opacity="0.42" stroke-width="2" stroke-linecap="round"/>
  </g>
  <g filter="url(#softShadow)">
    <rect x="390" y="374" width="154" height="60" rx="17" fill="#08111a" fill-opacity="0.9" stroke="#63d8ff" stroke-opacity="0.18"/>
    <text x="409" y="397" fill="#f1faff" font-family="Arial, sans-serif" font-size="9" font-weight="700" letter-spacing="1.4">TWS</text>
    <text x="409" y="415" fill="#70dcff" font-family="Arial, sans-serif" font-size="8" letter-spacing="1.1">Bluetooth 5.3</text>
  </g>
""",
    glow="#56d7ff",
    glow2="#0a72ff",
)

# 1Hora portable speaker
make(
    "speaker-1hora.svg",
    "AUDIO",
    f"""
  <defs>
    <pattern id="mesh" width="9" height="9" patternUnits="userSpaceOnUse">
      <circle cx="4.5" cy="4.5" r="1.5" fill="#4a5c6e"/>
    </pattern>
  </defs>
  <ellipse cx="300" cy="466" rx="120" ry="23" fill="#000000" opacity="0.5" filter="url(#blur)"/>
  <g filter="url(#shadow)">
    <path d="M 250 146 C 250 116, 350 116, 350 146" stroke="#6b7e90" stroke-width="11" stroke-linecap="round"/>
    <rect x="195" y="142" width="210" height="322" rx="78" fill="url(#darkBody)" stroke="#526375" stroke-width="1.5"/>
    <rect x="209" y="158" width="182" height="290" rx="66" fill="#121c27"/>
    <rect x="218" y="171" width="164" height="264" rx="58" fill="url(#mesh)"/>
    <rect x="209" y="158" width="182" height="290" rx="66" stroke="#2fb8ff" stroke-opacity="0.26" stroke-width="2"/>
    <rect x="221" y="389" width="158" height="48" rx="24" fill="#0b1118" stroke="#354554" stroke-width="1"/>
    <circle cx="257" cy="413" r="7" fill="#162430" stroke="#5cddff" stroke-width="1.5"/>
    <path d="M 286 410 l 15 6 -15 6z" fill="#d8f4ff"/>
    <path d="M 319 410 h 15 M 319 416 h 15" stroke="#76899a" stroke-width="2" stroke-linecap="round"/>
    <circle cx="360" cy="413" r="8" fill="#2fb8ff" opacity="0.75"/>
    <text x="300" y="373" text-anchor="middle" fill="#dceaf5" font-family="Arial, sans-serif" font-size="10" font-weight="900" letter-spacing="2.8">1HORA</text>
  </g>
  <g fill="none" stroke="#5cddff" stroke-linecap="round" opacity="0.5">
    <path d="M 438 232 C 467 271, 467 333, 438 372" stroke-width="2"/>
    <path d="M 456 213 C 496 263, 496 341, 456 391" stroke-width="1.4" opacity="0.65"/>
    <path d="M 162 232 C 133 271, 133 333, 162 372" stroke-width="2"/>
  </g>
  <g filter="url(#softShadow)">
    <rect x="390" y="128" width="154" height="60" rx="17" fill="#08111a" fill-opacity="0.9" stroke="#63d8ff" stroke-opacity="0.18"/>
    <text x="409" y="151" fill="#f1faff" font-family="Arial, sans-serif" font-size="9" font-weight="700" letter-spacing="1.4">BLUETOOTH</text>
    <text x="409" y="169" fill="#70dcff" font-family="Arial, sans-serif" font-size="8" letter-spacing="1.1">20W · IPX6</text>
  </g>
""",
    glow="#30b9ff",
    glow2="#7b4dff",
)

# Frigilux refrigerator
make(
    "frigilux-fridge.svg",
    "LÍNEA BLANCA",
    """
  <ellipse cx="300" cy="521" rx="146" ry="22" fill="#000000" opacity="0.48" filter="url(#blur)"/>
  <g filter="url(#shadow)">
    <rect x="166" y="82" width="268" height="430" rx="26" fill="url(#steel)" stroke="#91a1b0" stroke-width="1.5"/>
    <rect x="173" y="89" width="254" height="416" rx="21" fill="#dfe7ee" opacity="0.35"/>
    <path d="M 170 244 H 430" stroke="#8797a6" stroke-width="2"/>
    <path d="M 170 382 H 430" stroke="#8797a6" stroke-width="2"/>
    <rect x="185" y="124" width="9" height="84" rx="4.5" fill="#748492"/>
    <rect x="406" y="124" width="9" height="84" rx="4.5" fill="#748492"/>
    <rect x="185" y="274" width="9" height="76" rx="4.5" fill="#748492"/>
    <rect x="186" y="405" width="228" height="7" rx="3.5" fill="#8899a8"/>
    <rect x="241" y="106" width="118" height="26" rx="13" fill="#1a2733"/>
    <text x="300" y="123" text-anchor="middle" fill="#72e0ff" font-family="Arial, sans-serif" font-size="8" font-weight="700" letter-spacing="1.3">INVERTER 320L</text>
    <text x="300" y="210" text-anchor="middle" fill="#34495b" font-family="Arial, sans-serif" font-size="19" font-weight="900" letter-spacing="2.5">FRIGILUX</text>
    <text x="300" y="229" text-anchor="middle" fill="#7b8e9d" font-family="Arial, sans-serif" font-size="7" font-weight="700" letter-spacing="2.2">LÍNEA BLANCA</text>
    <path d="M 185 168 C 220 160, 260 160, 290 168" stroke="#ffffff" stroke-opacity="0.6" stroke-width="2"/>
    <path d="M 185 330 C 220 322, 260 322, 290 330" stroke="#ffffff" stroke-opacity="0.5" stroke-width="2"/>
    <rect x="360" y="445" width="16" height="38" rx="4" fill="#647684"/>
    <rect x="384" y="445" width="16" height="38" rx="4" fill="#647684"/>
    <circle cx="260" cy="438" r="4" fill="#2fb8ff"/>
  </g>
  <g filter="url(#softShadow)">
    <rect x="390" y="146" width="162" height="66" rx="18" fill="#08111a" fill-opacity="0.9" stroke="#63d8ff" stroke-opacity="0.18"/>
    <text x="410" y="171" fill="#f1faff" font-family="Arial, sans-serif" font-size="9" font-weight="700" letter-spacing="1.4">FRIGILUX</text>
    <text x="410" y="190" fill="#70dcff" font-family="Arial, sans-serif" font-size="8" letter-spacing="1.1">No Frost · 320 L</text>
  </g>
""",
    glow="#9ddcff",
    glow2="#1e8cff",
)

# Frigilux stand mixer
make(
    "blender-pedestal.svg",
    "LÍNEA BLANCA",
    """
  <ellipse cx="300" cy="498" rx="154" ry="24" fill="#000000" opacity="0.48" filter="url(#blur)"/>
  <g filter="url(#shadow)">
    <rect x="168" y="438" width="264" height="62" rx="30" fill="url(#darkBody)" stroke="#5f7183" stroke-width="1.5"/>
    <rect x="182" y="453" width="92" height="9" rx="4.5" fill="#2fb8ff" opacity="0.75"/>
    <rect x="351" y="248" width="67" height="207" rx="30" fill="url(#darkBody)" stroke="#5f7183" stroke-width="1.2"/>
    <path d="M 279 202 C 279 173, 326 155, 371 157 C 417 159, 439 181, 438 223 L 432 272 C 430 297, 416 307, 393 307 L 327 307 C 284 307, 250 287, 250 254 C 250 231, 261 213, 279 202 Z" fill="url(#darkBody)" stroke="#5f7183" stroke-width="1.5"/>
    <circle cx="397" cy="232" r="25" fill="#1a2733" stroke="#7d8fa0" stroke-width="1.5"/>
    <circle cx="397" cy="232" r="14" fill="#2fb8ff" opacity="0.75"/>
    <path d="M 206 307 H 306 C 309 358, 287 394, 256 394 C 225 394, 203 358, 206 307 Z" fill="url(#steel)" stroke="#8d9dac" stroke-width="1.5"/>
    <ellipse cx="256" cy="307" rx="50" ry="13" fill="#eef5fa" stroke="#8d9dac" stroke-width="1.2"/>
    <path d="M 291 235 C 291 272, 290 303, 286 330" stroke="#7b8d9d" stroke-width="6" stroke-linecap="round"/>
    <path d="M 268 339 C 260 359, 256 368, 256 379" stroke="#aebbc7" stroke-width="7" stroke-linecap="round"/>
    <circle cx="256" cy="385" r="17" fill="#bcc8d3" stroke="#7e8e9d"/>
    <rect x="218" y="478" width="30" height="9" rx="4.5" fill="#1b2733"/>
    <rect x="354" y="478" width="30" height="9" rx="4.5" fill="#1b2733"/>
    <text x="300" y="470" text-anchor="middle" fill="#5d7387" font-family="Arial, sans-serif" font-size="8" font-weight="700" letter-spacing="2">FRIGILUX</text>
  </g>
  <g filter="url(#softShadow)">
    <rect x="390" y="140" width="164" height="66" rx="18" fill="#08111a" fill-opacity="0.9" stroke="#63d8ff" stroke-opacity="0.18"/>
    <text x="410" y="165" fill="#f1faff" font-family="Arial, sans-serif" font-size="9" font-weight="700" letter-spacing="1.4">PEDESTAL</text>
    <text x="410" y="184" fill="#70dcff" font-family="Arial, sans-serif" font-size="8" letter-spacing="1.1">5 L · 6 Velocidades</text>
  </g>
""",
    glow="#63c8ff",
    glow2="#0f74ff",
)

# Air fryer
make(
    "airfryer.svg",
    "LÍNEA BLANCA",
    """
  <ellipse cx="300" cy="502" rx="138" ry="24" fill="#000000" opacity="0.5" filter="url(#blur)"/>
  <g filter="url(#shadow)">
    <rect x="180" y="166" width="240" height="330" rx="72" fill="url(#darkBody)" stroke="#5b6c7e" stroke-width="1.5"/>
    <rect x="196" y="184" width="208" height="294" rx="60" fill="#0d141c"/>
    <rect x="221" y="208" width="158" height="73" rx="24" fill="#05090d" stroke="#344555" stroke-width="1.2"/>
    <text x="300" y="239" text-anchor="middle" fill="#74e1ff" font-family="Arial, sans-serif" font-size="21" font-weight="900" letter-spacing="1">180°</text>
    <text x="300" y="260" text-anchor="middle" fill="#657d90" font-family="Arial, sans-serif" font-size="7" font-weight="700" letter-spacing="1.8">AIRE CALIENTE</text>
    <circle cx="258" cy="306" r="8" fill="#1d2a36" stroke="#517083"/>
    <path d="M 258 301 v 10 M 253 306 h 10" stroke="#7ce8ff" stroke-width="1.5"/>
    <circle cx="286" cy="306" r="8" fill="#1d2a36" stroke="#517083"/>
    <path d="M 281 306 h 10" stroke="#7ce8ff" stroke-width="1.5"/>
    <rect x="312" y="299" width="72" height="14" rx="7" fill="#1a2733" stroke="#405464"/>
    <text x="348" y="309" text-anchor="middle" fill="#78dfff" font-family="Arial, sans-serif" font-size="6" font-weight="700" letter-spacing="1">200°C · 15 MIN</text>
    <path d="M 208 347 H 392" stroke="#324454" stroke-width="2"/>
    <rect x="236" y="372" width="128" height="78" rx="26" fill="#111b25" stroke="#405365" stroke-width="1.2"/>
    <rect x="264" y="360" width="72" height="13" rx="6.5" fill="#506477"/>
    <text x="300" y="422" text-anchor="middle" fill="#6f8ba1" font-family="Arial, sans-serif" font-size="8" font-weight="700" letter-spacing="2.4">TNO HOME</text>
    <rect x="228" y="462" width="36" height="9" rx="4.5" fill="#1b2733"/>
    <rect x="336" y="462" width="36" height="9" rx="4.5" fill="#1b2733"/>
    <circle cx="374" cy="194" r="5" fill="#2fb8ff" opacity="0.8"/>
  </g>
  <g filter="url(#softShadow)">
    <rect x="390" y="154" width="164" height="66" rx="18" fill="#08111a" fill-opacity="0.9" stroke="#63d8ff" stroke-opacity="0.18"/>
    <text x="410" y="179" fill="#f1faff" font-family="Arial, sans-serif" font-size="9" font-weight="700" letter-spacing="1.4">AIR FRYER</text>
    <text x="410" y="198" fill="#70dcff" font-family="Arial, sans-serif" font-size="8" letter-spacing="1.1">5.5 L · 1700W</text>
  </g>
""",
    glow="#4fcaff",
    glow2="#0e73f2",
)

# Hero device composition
hero_defs = common_defs("#2fb8ff", "#0f6dff")
hero_front = phone_front(x=126, y=54, w=258, h=544, rotate=-8).replace("filter=\"url(#shadow)\"", "filter=\"url(#heroShadow)\"")
hero_back = phone_back(x=402, y=104, w=232, h=482, rotate=12, body="url(#darkBody)", camera="center", logo="", accent="#4dd8ff").replace("filter=\"url(#shadow)\"", "filter=\"url(#heroShadow)\"")
hero_back = hero_back.replace('<text x="518" y="502" text-anchor="middle" fill="#eef7ff" opacity="0.92" font-family="Arial, sans-serif" font-size="16" font-weight="700" letter-spacing="4"></text>', "")
hero_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="720" height="720" viewBox="0 0 720 720" fill="none">
  <defs>
    {hero_defs.split('<defs>',1)[1].rsplit('</defs>',1)[0]}
    <filter id="heroShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feDropShadow dx="0" dy="28" stdDeviation="26" flood-color="#000000" flood-opacity="0.7"/>
    </filter>
    <radialGradient id="heroHalo" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="#2fb8ff" stop-opacity="0.34"/>
      <stop offset="0.55" stop-color="#0b78ee" stop-opacity="0.11"/>
      <stop offset="1" stop-color="#0b78ee" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <circle cx="365" cy="355" r="295" fill="url(#heroHalo)"/>
  {hero_back}
  {hero_front}
  <g opacity="0.75" fill="#8de8ff">
    <circle cx="92" cy="130" r="3"/>
    <circle cx="640" cy="250" r="2.5"/>
    <circle cx="594" cy="590" r="2"/>
    <path d="M 104 190 v 22 M 93 201 h 22" stroke="#8de8ff" stroke-width="1.4" opacity="0.6"/>
    <path d="M 622 486 v 16 M 614 494 h 16" stroke="#8de8ff" stroke-width="1.2" opacity="0.5"/>
  </g>
</svg>
"""
(ROOT / "assets" / "hero-device.svg").write_text(hero_svg, encoding="utf-8")

# Brand mark
brand = """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64" fill="none">
  <defs>
    <linearGradient id="b" x1="5" y1="3" x2="59" y2="61" gradientUnits="userSpaceOnUse">
      <stop stop-color="#86EBFF"/>
      <stop offset="0.45" stop-color="#2FB8FF"/>
      <stop offset="1" stop-color="#0768D9"/>
    </linearGradient>
    <linearGradient id="s" x1="18" y1="14" x2="44" y2="52" gradientUnits="userSpaceOnUse">
      <stop stop-color="#FFFFFF"/>
      <stop offset="1" stop-color="#DDF7FF"/>
    </linearGradient>
  </defs>
  <rect x="2" y="2" width="60" height="60" rx="16" fill="url(#b)"/>
  <rect x="2" y="2" width="60" height="60" rx="16" stroke="#FFFFFF" stroke-opacity="0.28" stroke-width="1.5"/>
  <path d="M21 25.8 38.2 15V49H27.3V30.9L21 34.8V25.8Z" fill="url(#s)"/>
  <path d="M21 49H43V55H21V49Z" fill="url(#s)"/>
  <path d="M47 20.5 54 16.5M47.5 30H56M47.5 39H53" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round" opacity="0.48"/>
  <path d="M8 45.5 15.5 41" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" opacity="0.28"/>
</svg>
"""
(ROOT / "assets" / "brand-mark.svg").write_text(brand, encoding="utf-8")
(ROOT / "favicon.svg").write_text(brand, encoding="utf-8")

# Social crops from the supplied brand references
sources = [
    (ROOT / "assets" / "perfil.png", (0, 0, 287, 304), "social-store.jpg"),
    (ROOT / "assets" / "perfil.png", (287 * 3, 304, 287 * 4, 608), "social-frigilux.jpg"),
    (ROOT / "assets" / "perfil2.png", (282 * 3, 330 * 2, 282 * 4, 330 * 3), "social-iphone.jpg"),
    (ROOT / "assets" / "perfil2.png", (282 * 4, 330 * 1, 282 * 5, 330 * 2), "social-honor.jpg"),
]
for src, box, name in sources:
    img = Image.open(src).convert("RGB")
    crop = img.crop(box)
    side = min(crop.size)
    x = (crop.width - side) // 2
    y = (crop.height - side) // 2
    crop = crop.crop((x, y, x + side, y + side)).resize((640, 640), Image.Resampling.LANCZOS)
    crop = ImageEnhance.Contrast(crop).enhance(1.04)
    crop.save(SOCIAL / name, quality=88, optimize=True)

print("Assets generated:", len(list(PRODUCTS.glob('*.svg'))), "products,", len(list(SOCIAL.glob('*.jpg'))), "social images")
