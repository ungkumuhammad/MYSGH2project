"""Line icons for MYSGH2 decks (ported from the Taurus pipeline) (48 x 48 viewBox, Gentari Purple stroke, Cyan accent).
ico(name, size) -> inline <svg>; badge(name) -> icon on a soft purple rounded square."""

P, C = "#60269E", "#00C8E8"

_I = {
    "ship": f'<path d="M4,30 L44,30 L39,40 L9,40 Z" fill="{P}" stroke="{P}"/><rect x="9" y="22" width="22" height="8" rx="2" fill="#F1EAF6"/><rect x="12" y="17" width="6" height="5" rx="2.5" fill="{C}" stroke="none"/><rect x="21" y="17" width="6" height="5" rx="2.5" fill="{C}" stroke="none"/><rect x="33" y="14" width="7" height="16" fill="#F1EAF6"/><path d="M2,44 Q8,41 14,44 T26,44 T38,44 T48,44" stroke="{C}"/>',
    "tank": f'<path d="M10,14 L10,40 Q24,46 38,40 L38,14" fill="#F1EAF6"/><ellipse cx="24" cy="14" rx="14" ry="5" fill="#fff"/><path d="M16,28 L32,28" stroke="{C}"/><path d="M16,33 L32,33" stroke="{C}"/>',
    "pump": f'<circle cx="20" cy="26" r="12" fill="#F1EAF6"/><path d="M20,26 L20,16 M20,26 L29,31 M20,26 L11,31" stroke="{C}"/><path d="M32,26 L44,26 L44,10"/><path d="M4,26 L8,26"/>',
    "snow": f'<g stroke="{C}"><path d="M24,6 L24,42 M8.4,15 L39.6,33 M8.4,33 L39.6,15"/><path d="M19,9 L24,13 L29,9 M19,39 L24,35 L29,39"/></g>',
    "gauge": f'<circle cx="24" cy="26" r="16" fill="#F1EAF6"/><path d="M24,26 L32,16" stroke="#DC2828"/><circle cx="24" cy="26" r="2.5" fill="{P}"/><path d="M12,30 L15,30 M33,30 L36,30 M24,13 L24,16"/>',
    "dollar": f'<circle cx="24" cy="24" r="18" fill="#F1EAF6"/><path d="M30,16 Q24,12 19,15 Q15,19 21,22 L27,25 Q33,29 28,33 Q23,36 17,32" stroke="{P}"/><path d="M24,9 L24,39" stroke="{C}"/>',
    "clock": f'<circle cx="24" cy="24" r="18" fill="#F1EAF6"/><path d="M24,13 L24,24 L32,29" stroke="{C}"/>',
    "calendar": f'<rect x="7" y="10" width="34" height="31" rx="3" fill="#F1EAF6"/><path d="M7,19 L41,19"/><path d="M15,6 L15,13 M33,6 L33,13"/><rect x="14" y="25" width="7" height="6" fill="{C}" stroke="none"/>',
    "anchor": f'<circle cx="24" cy="10" r="4"/><path d="M24,14 L24,42 M15,21 L33,21"/><path d="M8,30 Q10,41 24,42 Q38,41 40,30" stroke="{C}"/>',
    "flame": f'<path d="M24,42 Q11,40 12,28 Q13,19 21,12 Q21,20 26,22 Q28,14 33,10 Q37,20 36,29 Q36,40 24,42 Z" fill="#F1EAF6"/><path d="M24,40 Q19,38 20,32 Q22,28 24,27 Q27,30 28,33 Q28,38 24,40 Z" fill="{C}" stroke="none"/>',
    "doc": f'<path d="M12,5 L30,5 L38,13 L38,43 L12,43 Z" fill="#F1EAF6"/><path d="M30,5 L30,13 L38,13"/><path d="M17,21 L33,21 M17,27 L33,27 M17,33 L27,33" stroke="{C}"/>',
    "crane": f'<path d="M12,44 L12,8 M12,8 L42,8 M12,14 L20,8"/><path d="M36,8 L36,20" stroke="{C}"/><rect x="31" y="20" width="10" height="7" fill="{C}" stroke="{C}"/><path d="M6,44 L20,44"/><path d="M12,8 L4,14"/>',
    "chat": f'<path d="M5,8 L31,8 Q34,8 34,11 L34,24 Q34,27 31,27 L16,27 L9,33 L10,27 L8,27 Q5,27 5,24 Z" fill="#F1EAF6"/><path d="M38,18 L42,18 Q44,18 44,21 L44,33 Q44,35 42,35 L40,35 L40,41 L33,35 L24,35 Q22,35 22,33 L22,31" stroke="{C}"/>',
    "pencil": f'<path d="M8,40 L10,31 L32,9 L39,16 L17,38 Z" fill="#F1EAF6"/><path d="M28,13 L35,20" stroke="{C}"/><path d="M5,44 L43,44" stroke="{C}"/>',
    "globe": f'<circle cx="24" cy="24" r="18" fill="#F1EAF6"/><ellipse cx="24" cy="24" rx="8" ry="18"/><path d="M6,24 L42,24 M9,15 L39,15 M9,33 L39,33" stroke="{C}"/>',
    "pin": f'<path d="M24,44 Q10,28 10,19 Q10,6 24,6 Q38,6 38,19 Q38,28 24,44 Z" fill="#F1EAF6"/><circle cx="24" cy="19" r="5" fill="{C}" stroke="none"/>',
    "weight": f'<path d="M10,42 L15,18 L33,18 L38,42 Z" fill="#F1EAF6"/><circle cx="24" cy="11" r="5"/><text x="24" y="36" font-size="13" font-weight="700" text-anchor="middle" fill="{P}" stroke="none" font-family="Carlito,Calibri">t</text>',
    "link": f'<rect x="4" y="18" width="18" height="12" rx="6" fill="#F1EAF6"/><rect x="26" y="18" width="18" height="12" rx="6" fill="#F1EAF6"/><path d="M15,24 L33,24" stroke="{C}"/>',
    "shield": f'<path d="M24,5 L40,11 L40,24 Q40,37 24,44 Q8,37 8,24 L8,11 Z" fill="#F1EAF6"/><path d="M16,24 L22,30 L33,18" stroke="{C}"/>',
    "bulb": f'<path d="M24,6 Q36,6 37,18 Q37,26 30,31 L30,36 L18,36 L18,31 Q11,26 11,18 Q12,6 24,6 Z" fill="#F1EAF6"/><path d="M19,41 L29,41"/><path d="M21,22 L24,27 L27,22" stroke="{C}"/>',
    "question": f'<circle cx="24" cy="24" r="18" fill="#F1EAF6"/><path d="M18,18 Q18,11 24,11 Q31,11 31,18 Q31,23 24,25 L24,29" stroke="{P}"/><circle cx="24" cy="35" r="2" fill="{C}" stroke="{C}"/>',
    "warn": f'<path d="M24,6 L44,40 L4,40 Z" fill="#FDECC8" stroke="#B26B00"/><path d="M24,18 L24,28" stroke="#B26B00"/><circle cx="24" cy="34" r="1.8" fill="#B26B00" stroke="#B26B00"/>',
    "book": f'<path d="M6,10 Q15,6 24,11 Q33,6 42,10 L42,40 Q33,36 24,41 Q15,36 6,40 Z" fill="#F1EAF6"/><path d="M24,11 L24,41"/><path d="M11,18 L19,16 M11,24 L19,22 M29,16 L37,18 M29,22 L37,24" stroke="{C}"/>',
    "drop": f'<path d="M24,5 Q36,20 36,29 Q36,42 24,42 Q12,42 12,29 Q12,20 24,5 Z" fill="#F1EAF6"/><path d="M18,30 Q18,36 24,37" stroke="{C}"/>',
    "gear": f'<circle cx="24" cy="24" r="8" fill="{C}" stroke="{C}"/><path d="M24,4 L24,10 M24,38 L24,44 M4,24 L10,24 M38,24 L44,24 M10,10 L14,14 M34,34 L38,38 M10,38 L14,34 M34,14 L38,10"/><circle cx="24" cy="24" r="14" fill="none"/>',
    "flag": f'<path d="M10,44 L10,5"/><path d="M10,7 L38,7 L32,15 L38,23 L10,23 Z" fill="{C}" stroke="{P}"/>',
    "route": f'<circle cx="9" cy="37" r="5" fill="#F1EAF6"/><circle cx="39" cy="11" r="5" fill="{C}" stroke="{C}"/><path d="M13,34 Q24,30 22,22 Q20,14 34,12" stroke-dasharray="4 4"/>',
    "chart": f'<path d="M6,6 L6,42 L44,42"/><rect x="12" y="26" width="7" height="16" fill="#F1EAF6"/><rect x="23" y="18" width="7" height="24" fill="{C}" stroke="{C}"/><rect x="34" y="10" width="7" height="32" fill="#F1EAF6"/>',
    "check": f'<circle cx="24" cy="24" r="18" fill="#F1EAF6"/><path d="M15,24 L22,31 L34,17" stroke="{C}"/>',
    "berth": f'<path d="M2,32 L46,32"/><rect x="4" y="32" width="10" height="12" fill="#F1EAF6"/><rect x="34" y="32" width="10" height="12" fill="#F1EAF6"/><path d="M8,30 L40,30 L36,22 L12,22 Z" fill="{P}" stroke="{P}"/><path d="M28,22 L28,10 L40,10 L40,30" stroke="{C}"/>',
    "lock": f'<path d="M4,40 L44,40"/><path d="M10,40 L10,14 M38,40 L38,14"/><path d="M10,22 L38,22" stroke="{C}" stroke-dasharray="4 3"/><path d="M14,34 L34,34 L31,28 L17,28 Z" fill="{P}" stroke="{P}"/>',
    "people": f'<circle cx="16" cy="15" r="6" fill="#F1EAF6"/><circle cx="33" cy="15" r="6" fill="{C}" stroke="{C}"/><path d="M5,40 Q5,26 16,26 Q27,26 27,40"/><path d="M27,30 Q29,26 33,26 Q44,26 44,40"/>',
}


def ico(name, size=40):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 48 48" fill="none" stroke="{P}" stroke-width="3" '
            f'stroke-linecap="round" stroke-linejoin="round" style="flex:none;vertical-align:middle">{_I[name]}</svg>')


def badge(name, size=56):
    pad = size * 0.16
    return (f'<span style="display:inline-flex;align-items:center;justify-content:center;width:{size}px;height:{size}px;'
            f'border-radius:14px;background:#F8F4FC;border:1px solid #E6D9F2;flex:none">{ico(name, size - 2 * pad)}</span>')


def kpi(icon, value, label, vsize=44):
    return (f'<div class="kpi" style="display:flex;gap:16px;align-items:center">{badge(icon, 62)}'
            f'<div><div class="v" style="font-size:{vsize}px">{value}</div><div class="l">{label}</div></div></div>')


def ihead(icon, text, size=34):
    """Inline icon + bold text, for card titles and table cells."""
    return f'<span style="display:inline-flex;align-items:center;gap:10px">{ico(icon, size)}<span>{text}</span></span>'


def ico_at(name, x, y, size):
    """Icon placed inside an SVG at (x, y)."""
    return (f'<svg x="{x:.0f}" y="{y:.0f}" width="{size}" height="{size}" viewBox="0 0 48 48" fill="none" stroke="{P}" '
            f'stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{_I[name]}</svg>')


def icall(icon, html, style=""):
    """Callout box with an icon on the left."""
    return (f'<div class="callout" style="display:flex;gap:14px;align-items:flex-start;{style}">{ico(icon, 38)}'
            f'<div>{html}</div></div>')


def fleet(n, size=30):
    return '<span style="display:inline-flex;gap:3px;vertical-align:middle">' + "".join(ico("ship", size) for _ in range(n)) + "</span>"
