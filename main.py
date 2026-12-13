#!/usr/bin/env python3
"""Write one reusable AI-video character-lock formula to /output/entry.txt.

Stdlib only, deterministic, no network. Optional argv[1] overrides the
output path (used for local testing).
"""
import os
import sys

ENTRY = """MINA LOCK, solo shot-by-shot: 9yo round face,amber eyes,left-cheek mole,teal bob+red ribbon,mustard raincoat,striped socks,red boots,3-heads tall; teal/mustard/coral; brass-key/frog-umbrella.
1 REF sheet front/side/back,6 faces,hands/props>hero; LoRA/IP-Adapter .75; seed 4217+shot#; flat-2D storybook,ink.
2 SHOT=[anchors verbatim]+[action/expression]+[camera/move]+[place/light]+[style]; NEG extra fingers,hair/outfit change,new face,text,morph. Keyframe OK>img2vid 4-6s; no txt2vid heroes.
3 LOCK wardrobe/props/bg; last frame=next first; match eyeline/dir; cut on action,dissolve=time-skip.
4 BATCH 4 takes; reject drift/hands/flicker. Fix ref↑>keyframe>inpaint>seed>cutaway.
5 VOICE clone/profile pitch+2 pace.95 EQ/reverb; lines first ≤12 words/shot,.3s breaths; lip-sync waveform M/B/P; ambience -24dB,music -18 ducked,SFX on hits.
6 QC deflicker/repair morphs,2× upscale,24fps interp,palette LUT; 1080×1920 H.264 -14LUFS. Drift ref↑,lip retime,flicker motion↓,muddy upscale last."""


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
