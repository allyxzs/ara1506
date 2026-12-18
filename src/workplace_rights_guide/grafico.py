
"""Deterministic SVG chart builder (stdlib only)."""
import html

def build_grafico(series, title, accent):
    w, h, base, top = 900, 420, 340, 90
    peak = max([1.0] + [abs(float(s["value"])) for s in series])
    slot = (w - 120) / max(1, len(series))
    bw = min(90.0, slot * 0.58)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
             f'<rect width="{w}" height="{h}" rx="18" fill="#0a0f1c"/>',
             f'<text x="48" y="52" fill="#eef2ff" font-size="26" font-weight="800" font-family="sans-serif">{html.escape(title)}</text>',
             f'<line x1="60" y1="{base}" x2="{w-40}" y2="{base}" stroke="#334155" stroke-width="2"/>']
    for i, s in enumerate(series):
        v = float(s["value"])
        bh = max(4.0, abs(v) / peak * (base - top))
        x = 70 + i * slot + (slot - bw) / 2
        y = base - bh
        parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="8" fill="{accent}"/>')
        parts.append(f'<text x="{x+bw/2:.1f}" y="{y-10:.1f}" fill="#eef2ff" font-size="16" font-weight="700" text-anchor="middle">{v:.2f}</text>')
        parts.append(f'<text x="{x+bw/2:.1f}" y="{base+28}" fill="#a5b4cf" font-size="14" text-anchor="middle">{html.escape(str(s["label"]))}</text>')
    parts.append("</svg>\n")
    return "".join(parts)
