"""Genera el diagrama general de la sección Arquitectura y lo escribe en src/components/v4/Architecture.astro.

El diagrama está descrito aquí como datos (grupos, pastillas, conexiones y paquetes animados) y se pinta con las
clases del portfolio (g-box, d-grp, d-e, t-usr, t-a2a…; sus colores están en src/styles/v4.css). Hay dos versiones:
horizontal para escritorio (.dk) y vertical para móvil (.mb). El script sustituye el contenido y el viewBox de los
dos <svg> del componente; el resto del componente (aria-label, leyenda, textos) se edita a mano.

Uso, desde la raíz del repo:  python3 scripts/diagrama-arquitectura.py
"""
import re
from pathlib import Path

ASTRO = Path(__file__).resolve().parent.parent / "src/components/v4/Architecture.astro"
SVGS = {}
f = lambda v: f"{v:g}"


class D:
    def __init__(self, pfx, w, h, text_dy):
        self.pfx, self.w, self.h, self.dy = pfx, w, h, text_dy
        self.groups, self.edges, self.labels, self.packets, self.used = [], [], [], [], set()

    def cluster(self, x, y, w, h, label):
        self.groups.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="16" class="g-k8s"/>')
        self.labels.append(f'<text x="{f(x + 18)}" y="{f(y + 24)}" class="g-lab">{label}</text>')

    def group(self, x, y, w, h, t, label, outside=False):
        cls = "g-ext" if outside else f"d-grp t-{t}"
        self.groups.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="12" class="{cls}"/>')
        self.labels.append(f'<text x="{f(x + 14)}" y="{f(y + 21)}" class="g-lab d-lab t-{t}">{label}</text>')

    def pill(self, x, y, w, t, text):
        self.labels.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="32" rx="8" class="g-box d-pill t-{t}"/>')
        self.labels.append(f'<text x="{f(round(x + w / 2, 1))}" y="{f(round(y + self.dy, 1))}" text-anchor="middle" class="g-t d-t">{text}</text>')

    def pills(self, x, y0, w, t, texts):  # una columna, 40 de paso
        for k, s in enumerate(texts):
            self.pill(x, y0 + 40 * k, w, t, s)

    def edge(self, d, t, end=True, start=False):
        m = (f' marker-end="url(#{self.pfx}-{t})"' if end else "") + (f' marker-start="url(#{self.pfx}-{t}-s)"' if start else "")
        if end or start:
            self.used.add(t)
        self.edges.append(f'<path d="{d}" class="d-e t-{t}"{m}/>')

    def packet(self, d, cls, dur, begin="0s"):  # va antes de las pastillas: solo se ve sobre las conexiones
        i = len(self.packets)
        self.packets.append(
            f'<path id="{self.pfx}-flow{i}" d="{d}" fill="none" stroke="none"/>'
            f'<circle r="4.5" class="{cls}"><animateMotion dur="{dur}" begin="{begin}" repeatCount="indefinite"><mpath href="#{self.pfx}-flow{i}"/></animateMotion></circle>'
        )

    def write(self, name):
        markers = "".join(
            f'<marker id="{self.pfx}-{t}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,1 L9,5 L0,9 z" class="d-m t-{t}"/></marker>'
            f'<marker id="{self.pfx}-{t}-s" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M10,1 L1,5 L10,9 z" class="d-m t-{t}"/></marker>'
            for t in sorted(self.used)
        )
        body = "\n".join([f"<defs>{markers}</defs>", *self.groups, *self.edges, "".join(self.packets), *self.labels])
        SVGS[name] = (f"0 0 {self.w} {self.h}", body)


MODELS = ["Azure", "AWS", "Google", "OpenAI", "Anthropic", "VM GPU"]


def models_grid(d, x0, y0, w):  # dos columnas, 4 de hueco
    for k, s in enumerate(MODELS):
        d.pill(x0 + (k % 2) * (w + 4), y0 + 40 * (k // 2), w, "id", s)


# ---------------- Horizontal (escritorio): consumidores | clúster (3 columnas) | modelos y herramientas
dk = D("ad", 1120, 640, 20.7)
dk.cluster(232, 20, 656, 600, "CLÚSTER · OPENSHIFT / AZURE VM")
# fuera del clúster, a la izquierda: los consumidores, a la altura de los canales
dk.group(28, 212, 176, 120, "ext", "CONSUMIDORES", outside=True)
dk.pills(42, 246, 148, "ext", ["Usuarios", "Sistemas"])
# columna 1: seguridad, canales
dk.group(256, 60, 176, 80, "seg", "SEGURIDAD Y GOBIERNO")
dk.pill(270, 94, 148, "seg", "Guardrails")
dk.group(256, 212, 176, 120, "usr", "CANALES")
dk.pills(270, 246, 148, "usr", ["Open WebUI", "Orquestador de jobs"])
# columnas 2 y 3: LLM gateway arriba, agentes y MCP en el centro, estado debajo
dk.group(472, 60, 392, 80, "llm", "LLM GATEWAY")
dk.pill(521.9, 94, 76.2, "llm", "LiteLLM")
dk.group(472, 192, 176, 160, "a2a", "AGENTES")
dk.pills(486, 226, 148, "a2a", ["Supervisores", "Especialistas", "Agente directo"])
dk.group(688, 192, 176, 160, "mcp", "SERVIDORES MCP")
dk.pills(702, 226, 148, "mcp", ["Remotos", "Locales", "Propios"])
dk.group(472, 388, 130, 80, "dat", "ESTADO")
dk.pill(486, 422, 102, "dat", "PostgreSQL")
dk.group(256, 516, 608, 80, "otel", "OBSERVABILIDAD")
dk.pill(268.4, 550, 71.2, "otel", "MLflow")
dk.pill(574.2, 550, 111.6, "otel", "OTel Collector")
# fuera del clúster, a la derecha
dk.group(916, 26, 176, 156, "id", "MODELOS", outside=True)
models_grid(dk, 930, 60, 72)
dk.group(916, 192, 176, 160, "ext", "HERRAMIENTAS", outside=True)
dk.pills(930, 226, 148, "ext", ["SaaS", "Cloud pública", "Sistemas propios"])
dk.group(916, 526, 176, 80, "ext", "MONITORIZACIÓN", outside=True)
dk.pill(930, 560, 148, "ext", "New Relic")
# conexiones
dk.edge("M204,272 H256", "usr")
dk.edge("M432,272 H472", "a2a")
dk.edge("M648,272 H688", "mcp")
dk.edge("M864,272 H916", "ext")
dk.edge("M344,212 V140", "seg", start=True)
dk.edge("M560,192 V140", "llm")
dk.edge("M598.1,110 H916", "llm")
dk.edge("M537,352 V388", "dat")
for x in (344, 630, 776):
    dk.edge(f"M{x},{352 if x != 344 else 332} V516", "otel")
dk.edge("M574.2,566 H339.6", "otel")
dk.edge("M685.8,566 H916", "otel")
dk.packet("M204,272 H916", "g-pk", "6s")
dk.packet("M560,226 V110 H916", "g-pk d-pk-llm", "5s", "1.5s")
dk.write("dk")

# ---------------- Vertical (móvil): consumidores arriba y dos columnas debajo
mb = D("am", 420, 1048, 21.0)
mb.group(30, 16, 380, 80, "ext", "CONSUMIDORES", outside=True)
mb.pill(105, 50, 110, "ext", "Usuarios")
mb.pill(225, 50, 110, "ext", "Sistemas")
mb.group(30, 132, 180, 120, "usr", "CANALES")
mb.pills(44, 166, 152, "usr", ["Open WebUI", "Orquestador de jobs"])
mb.group(234, 132, 176, 80, "seg", "SEGURIDAD Y GOBIERNO")
mb.pill(248, 166, 148, "seg", "Guardrails")
mb.group(30, 288, 180, 160, "a2a", "AGENTES")
mb.pills(44, 322, 152, "a2a", ["Supervisores", "Especialistas", "Agente directo"])
mb.group(234, 328, 176, 80, "dat", "ESTADO")
mb.pill(248, 362, 148, "dat", "PostgreSQL")
mb.group(30, 484, 180, 80, "llm", "LLM GATEWAY")
mb.pill(44, 518, 152, "llm", "LiteLLM")
mb.group(234, 484, 176, 160, "mcp", "SERVIDORES MCP")
mb.pills(248, 518, 148, "mcp", ["Remotos", "Locales", "Propios"])
mb.group(30, 600, 180, 160, "id", "MODELOS", outside=True)
models_grid(mb, 44, 634, 74)
mb.group(234, 680, 176, 160, "ext", "HERRAMIENTAS", outside=True)
mb.pills(248, 714, 148, "ext", ["SaaS", "Cloud pública", "Sistemas propios"])
mb.group(30, 796, 180, 120, "otel", "OBSERVABILIDAD")
mb.pills(44, 830, 152, "otel", ["OTel Collector", "MLflow"])
mb.group(30, 952, 180, 80, "ext", "MONITORIZACIÓN", outside=True)
mb.pill(44, 986, 152, "ext", "New Relic")
mb.edge("M120,96 V132", "usr")
mb.edge("M210,172 H234", "seg", start=True)
mb.edge("M120,252 V288", "a2a")
mb.edge("M210,368 H234", "dat")
mb.edge("M120,448 V484", "llm")
mb.edge("M210,428 H322 V484", "mcp")
mb.edge("M120,564 V600", "llm")
mb.edge("M322,644 V680", "ext")
for y in (192, 368, 524):  # telemetría de canales, agentes y gateway por el margen izquierdo
    mb.edge(f"M30,{y} H13", "otel", end=False)
mb.edge("M13,192 V856 H30", "otel")
mb.edge("M120,916 V952", "otel")
mb.packet("M120,96 V634", "g-pk", "7s")
mb.write("mb")


# ---------------- Escribir en el componente
astro = ASTRO.read_text(encoding="utf-8")
for name, (view, body) in SVGS.items():
    pat = re.compile(rf'(<svg class="{name}" viewBox=")[^"]+(" role="img" aria-label="[^"]*">\n).*?(\n</svg>)', re.S)
    if len(pat.findall(astro)) != 1:
        raise SystemExit(f'No encuentro un único <svg class="{name}"> en {ASTRO}')
    astro = pat.sub(lambda m: m.group(1) + view + m.group(2) + body + m.group(3), astro)
ASTRO.write_text(astro, encoding="utf-8")
print(f"Diagrama escrito en {ASTRO.relative_to(ASTRO.parent.parent.parent.parent)}: " + ", ".join(f"{n} {v}" for n, (v, _) in SVGS.items()))
