"""Read GPT Draw's Markdown tables and emit layout guidance or SVG styles."""
import argparse
import json
import math
import re
from pathlib import Path


def table(prefix):
    lines = (Path(__file__).resolve().parents[1] / "SKILL.md").read_text(
        encoding="utf-8"
    ).splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith(prefix))
    rows = {}
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        name, *cells = (s.strip() for s in line.strip("|").split("|"))
        if name in rows:
            raise ValueError(f"Duplicate entry: {name}")
        rows[name] = cells
    return rows


TYPES = table("| 图型 ID |")
STYLES = table("| 风格 | 文字 |")
NOTES = table("| 风格 | 总览")
PARTS = ("routing", "material", "font", "accent")


def resolve(kind, style=None, borrow=None, part=None, width=170, viewbox=1700, dpi=300):
    if bool(borrow) != bool(part) or (part and part not in PARTS):
        raise ValueError("Provide both --borrow and --part for a single override.")
    if not all(math.isfinite(x) and x > 0 for x in (width, viewbox, dpi)):
        raise ValueError("Dimensions and DPI must be positive finite numbers.")
    task, layout, default, check = TYPES[kind]
    style = style or default
    ink, primary, secondary, tint, font, sizes, weights, radius = STYLES[style]
    routing, material, data = NOTES[style]
    if borrow:
        if borrow == style:
            raise ValueError("Choose a different secondary style or omit --borrow.")
        if part == "routing":
            routing = NOTES[borrow][0]
        elif part == "material":
            material = NOTES[borrow][1]
        elif part == "font":
            font = STYLES[borrow][4]
        elif part == "accent":
            primary, secondary = STYLES[borrow][1:3]

    factor = 25.4 * viewbox / (72 * width)
    title, label, small = [float(x) for x in sizes.split("/")]
    main, auxiliary = [float(x) for x in weights.split("/")]
    points = dict(title=title, label=label, small=small, main=main,
                  auxiliary=auxiliary, radius=label * float(radius))
    return dict(
        kind=kind, task=task, layout=layout, check=check,
        default_style=default, style=style, override={part: borrow} if part else {},
        guidance=dict(routing=routing, material=material, comparison=data),
        colors=dict(ink=ink, primary=primary, secondary=secondary, tint=tint),
        font=font, pt=points,
        svg={k: round(v * factor, 5) for k, v in points.items()},
        width_mm=width, viewbox_width=viewbox, dpi=dpi,
        png_width=math.ceil(width / 25.4 * dpi)
    )


def css(config):
    """Inline in SVG with the matching viewBox. Set rect rx/ry separately."""
    c, u, family = config["colors"], config["svg"], config["font"]
    fallback = ('"Noto Serif CJK SC", serif' if "Serif" in family
                else '"Noto Sans CJK SC", sans-serif')
    lines = [
        f'/* viewBox width {config["viewbox_width"]:g}, print width '
        f'{config["width_mm"]:g} mm, optional rect rx/ry {u["radius"]} */',
        f'.gd-title, .gd-label, .gd-small {{font-family: "{family}", {fallback}; '
        f'fill: {c["ink"]};}}',
        f'.gd-title {{font-size: {u["title"]}px; font-weight: 700;}}',
        f'.gd-label {{font-size: {u["label"]}px;}}',
        f'.gd-small {{font-size: {u["small"]}px;}}',
        f'.gd-panel {{fill: {c["tint"]};}}',
        f'.gd-main {{fill: none; stroke: {c["ink"]}; stroke-width: {u["main"]};}}',
        f'.gd-aux {{fill: none; stroke: {c["ink"]}; stroke-width: {u["auxiliary"]};}}'
    ]
    for key in ("primary", "secondary"):
        lines.extend([f'.gd-{key}-stroke {{stroke: {c[key]};}}',
                      f'.gd-{key}-fill {{fill: {c[key]};}}'])
    return "\n".join(lines)


def topics():
    """Use the skill's links as the topic index without loading image files."""
    skill = Path(__file__).resolve().parents[1] / "SKILL.md"
    return re.findall(r"references/tum-vision[.]md#([a-z-]+)", skill.read_text(encoding="utf-8"))


def examples(kind, number, topic=None):
    """Read the gallery only on request. Keep paths relative to the skill root."""
    root = Path(__file__).resolve().parents[1]
    gallery = root / "references" / "tum-vision.md"
    source = gallery.read_text(encoding="utf-8")
    if topic:
        if topic not in topics():
            raise ValueError(f"Unknown topic: {topic}")
        sections = re.split(r'<a id="([a-z]+)"></a>', source)
        source = dict(zip(sections[1::2], sections[2::2]))[topic]
    results = []
    for block in source.split("\n### ")[1:]:
        heading, body = block.split("\n", 1)
        key, title = heading.split(" · ", 1)
        if number != "all" and key != number.zfill(2):
            continue
        kinds = re.findall(r"`([a-z]+)`", body.split("**先看**")[0])
        if kind not in kinds:
            continue
        image = re.search(r"\]\(\.\./(assets/tum/[^)]+)\)", body)
        if not image or not (root / image[1]).is_file():
            raise ValueError(f"Missing preview for example {key}")
        sections = dict(re.findall(r"\*\*(先看|画法|核对)\*\*\s*([^\n]+)", body))
        item = dict(id=key, title=title, image=image[1], check=sections["核对"])
        if number != "all":
            item.update(observe=sections["先看"], draw=sections["画法"])
        results.append(item)
    if not results:
        raise ValueError(f"No example {number} for {kind}. Use {kind} --examples to list choices.")
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=TYPES)
    parser.add_argument("--style", choices=STYLES)
    parser.add_argument("--borrow", choices=STYLES)
    parser.add_argument("--part", choices=PARTS)
    parser.add_argument("--width-mm", type=float, default=170, dest="width")
    parser.add_argument("--viewbox", type=float, default=1700, help="SVG viewBox width")
    parser.add_argument("--dpi", type=float, default=300)
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--css", action="store_true", help="Print SVG stylesheet only")
    output.add_argument("--examples", nargs="?", const="all", metavar="ID",
                        help="List matching TUM examples or include details for one ID")
    parser.add_argument("--topic", choices=topics(), help="Restrict --examples to one gallery topic")
    args = vars(parser.parse_args())
    as_css = args.pop("css")
    number = args.pop("examples")
    topic = args.pop("topic")
    if topic and number is None:
        parser.error("--topic requires --examples")
    try:
        cfg = resolve(**args)
        if number is not None:
            cfg["examples"] = examples(cfg["kind"], number, topic)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(css(cfg) if as_css else json.dumps(cfg, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
