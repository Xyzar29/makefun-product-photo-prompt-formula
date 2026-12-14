import os

TEXT = (
    "FORMULA—swap [PRODUCT]+[DETAIL] only: \"Studio e-commerce photo "
    "of [PRODUCT: color/material/item], [DETAIL: texture/feature], [ANGLE: centered "
    "three-quarter, eye-level], on [BACKGROUND: seamless warm-white sweep], [LIGHT: "
    "softbox upper-left, fill-card right, soft shadow beneath], [LENS: 85mm, f/8, sharp "
    "front-to-back], [STYLE: premium catalogue, true color, wide margin]; no hands, "
    "props, text, watermark, glare, clutter.\"\n"
    "EXAMPLE: \"Studio e-commerce photo of a matte sage ceramic mug, speckled glaze, "
    "visible handle, centered three-quarter, eye-level, on a seamless warm-white sweep, "
    "softbox upper-left, fill-card right, soft shadow beneath, 85mm, f/8, sharp "
    "front-to-back, premium catalogue, true color, wide margin; no hands, props, text, "
    "watermark, glare, clutter.\""
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
