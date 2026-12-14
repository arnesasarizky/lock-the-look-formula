import os

TEXT = """LOCK-THE-LOOK FORMULA
1 SHEET front/side/back, 6 expressions, 4 poses. Milo: round face, amber eyes, teal bob+orange clip, mustard hoodie #E8A020, navy shorts, red shoes, head:body 1:3. Anchor verbatim, never paraphrase.
2 SHOT [anchor]+[action]+[place]+[35mm eye-level, push-in]+[soft key L, warm rim]+[flat 2D, thick outline]. Neg: extra fingers, morph face/hair/outfit, new colours, text, watermark, blur, duplicate.
3 LOCK same seed+sheet ref wt .75-.9 or LoRA .7; wardrobe/props/bg fixed; 4 takes keep 1; last frame=next start, match eyeline/direction, 6f dissolve scene only.
4 VOICE 1 clone: pitch 0, speed .95, stability .65; 1 line/clip, max 12 words/4s, .3s pauses; lip-sync to audio, check mouths/frame; ambience -24dB, music -18dB duck 6dB, SFX on action.
5 QC edit>2x upscale, 24fps interp, deflicker/denoise, inpaint hands/eyes; export 1080x1920 H.264 16Mbps AAC 320k -14LUFS.
FIX drift>raise ref/LoRA, shorten; flicker>lower motion; lip lag>shift 2f; colour>re-lock palette/seed."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
