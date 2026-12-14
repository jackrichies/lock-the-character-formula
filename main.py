import os

TEXT = """1 SHEET original front/3-4/side/back+6 expressions+4 poses. Lock CHAR_v1: face/eye-gap,hair silhouette/part,skin+eye hex,4.5-head ratio,outfit+shoes,5-hex palette,prop.
2 HOLD: sheet+prior frame;fixed seeds,ref .75-.90,LoRA/adapter if offered(20-30 crops,1 trigger). Wardrobe/prop/room:hex/side/layout;vary action/camera;end=start next.
3 VOICE age/pitch/accent/150wpm+30s clean ref;same clone/TTS,-16LUFS,max 12 words/shot,.3s breaths. Lip-sync post-lock,check p/b/m. Ambience-28dB,music duck12dB,SFX on contact.
4 FINISH: edit,2x upscale,interp. pans 24/30fps,deflicker,1080p H.264 16Mbps/AAC192k.
5 TEMPLATE '[CHAR_v1],[action/pose/expression],[shot 35mm],[light],[style],[bg]' neg 'new face/hair/outfit,extra fingers/limbs,morphing prop,text,watermark'. 4 takes,keep anchor match.
6 FIX: drift>ref up/motion down;outfit swap>restate hex+side;lip lag>80ms shifts;flicker>lock seed/bg,denoise-;voice shift>rerender 30s ref.
Silhouette+voice name them in 2s or regenerate: never explain drift away."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
print(TEXT)
print(len(TEXT))
