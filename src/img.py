"""Grade + resize photos for the FANOVA site.
python3 img.py            -> src/photos/*.jpg  => site/assets/img/<name>-<w>.webp  (+ manifest)
Team portraits (src/team/*.jpg) get a gentle clean-up only, never a colour grade.
"""
import json, os
from PIL import Image, ImageEnhance, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'site', 'assets', 'img')
os.makedirs(OUT, exist_ok=True)
SIZES = [640, 1080, 1600, 2400]


def grade(im):
    """Warm, quiet, consistent: slight desaturation, plum shadows, champagne highlights."""
    im = im.convert('RGB')
    im = ImageEnhance.Color(im).enhance(0.88)
    im = ImageEnhance.Contrast(im).enhance(1.04)
    r, g, b = im.split()
    # shadows lean plum (lift R/B a touch in the darks), highlights lean warm
    r = r.point(lambda v: min(255, int(v * 1.0 + (14 if v < 70 else 4))))
    g = g.point(lambda v: min(255, int(v * 0.985 + (4 if v < 70 else 2))))
    b = b.point(lambda v: min(255, int(v * 0.96 + (16 if v < 70 else 0))))
    return Image.merge('RGB', (r, g, b))


def save_set(im, name, sizes=SIZES, q=78):
    out = []
    for w in sizes:
        if im.width < w * 0.9 and w != sizes[0]:
            continue
        x = im.copy()
        if x.width > w:
            x = x.resize((w, round(x.height * w / x.width)), Image.LANCZOS)
        x.save(os.path.join(OUT, f'{name}-{w}.webp'), 'WEBP', quality=q, method=6)
        out.append(w)
    return out


def main():
    man = {}
    src = os.path.join(HERE, 'photos')
    for f in sorted(os.listdir(src)):
        if not f.endswith('.jpg'):
            continue
        name = f[:-4]
        im = ImageOps.exif_transpose(Image.open(os.path.join(src, f)))
        im = grade(im)
        man[name] = dict(w=im.width, h=im.height, sizes=save_set(im, name))
    # team portraits: crop to 4:5 head-and-shoulders, no grade
    tdir = os.path.join(HERE, 'team')
    crops = json.load(open(os.path.join(tdir, 'crops.json')))
    for name, box in crops.items():
        im = ImageOps.exif_transpose(Image.open(os.path.join(tdir, name + '.jpg'))).convert('RGB')
        im = im.crop(tuple(box))
        im = ImageEnhance.Contrast(im).enhance(1.02)
        man[name] = dict(w=im.width, h=im.height, sizes=save_set(im, name, [480, 960], q=84))
    json.dump(man, open(os.path.join(HERE, 'img-manifest.json'), 'w'), indent=1)
    print(len(man), 'images')


if __name__ == '__main__':
    main()
