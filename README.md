# The Product Photo Prompt Formula


[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Arkanjak/product-photo-prompt-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Arkanjak/product-photo-prompt-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
make.fun entry point is `main.ts` (Node 22, standard library only): it copies
A reusable AI image prompt formula for small-product photos. Every
photographic decision is locked into a named slot — product, surface and
prop, background, lighting, shadow/reflection, camera angle, lens, and
style — plus negative constraints (no text, logo, hands, watermark,
clutter, or distortion), so a seller never has to guess. A filled example
(an amber glass serum dropper bottle) shows the same slots resolved into a
scene that can actually be photographed.

## How to use

Copy the `FORMULA:` line into any image tool and swap only the bracketed
placeholders — usually just `[PRODUCT: mat./color]` and one other slot such
as `[SURFACE + one prop]`. Keep the locked defaults (soft daylight from the
left, 45° eye-level hero angle, 85mm f/8, premium e-commerce style) as they
are for a consistent catalog look across products.

## Run

```sh
python3 main.py
```

This writes the formula and example to `/output/entry.txt` (UTF-8).

## License

MIT
