# Lock the Character, Lock the Look — Mina Lock Formula

![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg) ![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/berkahmuse/character-lock-formula-berkahmuse-0111/rank.svg) ![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/berkahmuse/character-lock-formula-berkahmuse-0111/reward.svg)

Entry for the make.fun bounty
[Lock the Character, Lock the Look](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976).

A deterministic, stdlib-only Python program that writes one reusable
AI-video formula (under 1,000 characters) for keeping an original animated
character — Mina, with fixed face/hair/outfit/palette/proportion anchors —
recognizable in every shot, with a steady voice and clean sound.

The formula is written from a solo creator's shot-by-shot production angle:
build a reference sheet and lock identity anchors, fill one shot card per
shot (character, action, camera, lighting, style, negative prompt), batch
four takes and reject drift, then climb a fix ladder
(ref weight → keyframe → inpaint → seed → cutaway) instead of polishing
broken takes. It also covers continuity (seed, reference image,
LoRA/adapter, wardrobe/props/background, transitions), sound (voice
profile, dialogue timing, lip-sync, ambience/music/SFX), and QC
(deflicker, artifact repair, upscale, frame interpolation, export).

## Run

```bash
python3 main.py            # writes /output/entry.txt
python3 main.py out.txt    # optional: write to a custom path (local test)
```

Two runs produce byte-identical output. No network, no dependencies.

## License

MIT — see [LICENSE](LICENSE).
