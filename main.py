import os

ENTRY = '''MILO & THE RAIN LANTERN 5x5s 16:9 24fps

CAT-LOCK: "Milo, 6-month orange tabby, 24cm shoulder, round amber eyes, white muzzle/chest/paws, 3 tail rings, left-ear notch." Paste verbatim in each prompt; IPAdapter 0.85 on front/side/back sheet from CAT-LOCK.

SOUND-LOCK: rain -18LUFS steady; hum 110Hz -24LUFS; score 72BPM Fmaj7 pno/cello -20LUFS; voice warm young male 130wpm close-mic; splash -12LUFS.

PIPE: ComfyUI FLUX.1-dev fp8,1024x576,28 steps,CFG 4.5,dpmpp2m-karras,seed 7741+shot#;ControlNet depth 0.6;Kling 1.6 i2v 5s,motion 0.4,camera locked;ESRGAN2x;Resolve teal-8,orange+6,lift+0.12,sat 1.08,grain 0.3. Neg: no 2nd cat,extra limbs,text,watermark

1 Street: Milo [CAT-LOCK],6 sodium 3200K drips;rain -18LUFS;35mm f2.8
2 Alley: Milo [CAT-LOCK],neon 5600K rim;rain -18LUFS;35mm f2.8
3 Find: Milo [CAT-LOCK] lifts lantern,2 sparks;hum -24LUFS;35mm f2.8
4 Glow: Milo [CAT-LOCK],2700K fur,backlit rain;score -20LUFS;35mm f2.8
5 Home: Milo [CAT-LOCK],window bokeh,curls;score resolves;35mm f2.8'''


def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(ENTRY)


if __name__ == '__main__':
    main()
