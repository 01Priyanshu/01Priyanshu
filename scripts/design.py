"""Original SIGNAL SVG design primitives. Standard library only."""
from html import escape

NAVY = "#091320"
PANEL = "#0e1c2d"
LINE = "#25384a"
TEAL = "#56e0c2"
AMBER = "#f2b76b"
WHITE = "#f0f5fa"
MUTED = "#a8bacb"
DIM = "#748a9e"
SANS = "'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', monospace"
SERIF = "Georgia, 'Times New Roman', serif"


def text(x, y, value, size=20, color=WHITE, family=SANS, weight=400,
         anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
            f'font-family="{family}" font-weight="{weight}" '
            f'text-anchor="{anchor}" {extra}>{escape(str(value))}</text>')


def label(x, y, value, color=MUTED, size=12, anchor="start"):
    return text(x, y, value, size, color, MONO, anchor=anchor,
                extra='letter-spacing="1.4"')


def rect(x, y, w, h, fill=PANEL, stroke=LINE, radius=16, extra=""):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" '
            f'fill="{fill}" stroke="{stroke}" {extra}/>')


def line(x1, y1, x2, y2, color=LINE, extra=""):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'stroke="{color}" {extra}/>')


def svg(width, height, title, body, description=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">{escape(description or title)}</desc>
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#102338"/><stop offset="1" stop-color="{NAVY}"/></linearGradient>
 <linearGradient id="signal" x1="0" y1="0" x2="1" y2="0"><stop stop-color="{TEAL}"/><stop offset="1" stop-color="{AMBER}"/></linearGradient>
 <radialGradient id="halo"><stop stop-color="{TEAL}" stop-opacity=".12"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient>
 <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{LINE}" stroke-opacity=".32" stroke-width=".7"/></pattern>
</defs>
<style>
 .pulse {{ animation: pulse 4s ease-in-out infinite; transform-box:fill-box; transform-origin:center; }}
 .trace {{ stroke-dasharray: 9 13; animation: trace 14s linear infinite; }}
 .breathe {{ animation: breathe 5s ease-in-out infinite; }}
 @keyframes pulse {{ 0%,100% {{opacity:.3; transform:scale(.94)}} 50% {{opacity:.8; transform:scale(1.04)}} }}
 @keyframes trace {{ to {{stroke-dashoffset:-220}} }}
 @keyframes breathe {{ 0%,100% {{opacity:.5}} 50% {{opacity:1}} }}
 .still {{display:none}}
 @media (prefers-reduced-motion:reduce) {{ .pulse,.trace,.breathe {{animation:none!important}} .motion {{display:none}} .still {{display:inline}} }}
</style>
{rect(.5,.5,width-1,height-1,'url(#bg)',LINE,20)}
{body}
</svg>'''
