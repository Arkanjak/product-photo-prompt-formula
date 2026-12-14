import os

TEXT = (
    "FORMULA: [PRODUCT: mat./color] centered on [SURFACE + one prop], "
    "[BACKGROUND: seamless soft fade], "
    "[LIGHTING: soft daylight from left], "
    "[SHADOW: soft natural shadow, faint reflection], "
    "[ANGLE: 45° eye-level hero], [LENS: 85mm f/8, all tack-sharp], "
    "[STYLE: premium e-commerce, airy square crop], one item, "
    "true color, crisp label; no text/logo/hands/watermark/clutter/distortion.\n"
    "EXAMPLE: amber glass serum dropper bottle centered on wet stone slab "
    "+ fern sprig, solo bottle, front view, pale cream seamless backdrop, "
    "soft daylight from left, soft shadow, faint reflection "
    "on stone, 45° eye-level hero shot, 85mm, f/8, tack-sharp throughout, "
    "premium e-commerce style, airy square crop, true amber color, crisp label; "
    "no text/logo/hands/watermark/clutter/distortion."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
