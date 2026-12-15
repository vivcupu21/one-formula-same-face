# one-formula-same-face

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/vivcupu21/one-formula-same-face/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/vivcupu21/one-formula-same-face/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github)

One reusable AI image formula that locks one named character's face, a
35mm Portra style and a fixed window-key/amber-rim light across three
scenes, with fill-in slots for scene, pose, wardrobe and camera and a
pass/fail checklist for likeness drift, light mismatch and palette creep.
Copy the face and style+light locks verbatim, change only the slots, and
swap the face block alone to reuse the formula for another character.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

`main.py` is standard-library only. It validates that the stored
`entry.txt` is 1–1000 non-blank UTF-8 characters, then writes it exactly
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
