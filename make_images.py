"""Makes the info-site images from the Play store graphics. Run: python -I make_images.py
Sources: C:/dev/stitch-parade/store/play (phone cards, feature graphic, icon-512)."""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = 'C:/dev/stitch-parade/store/play'
os.makedirs(os.path.join(HERE, 'img'), exist_ok=True)


def save_jpg(im, path, limit):
    for q in (86, 80, 74, 68, 60, 52):
        im.save(path, 'JPEG', quality=q, optimize=True)
        if os.path.getsize(path) <= limit:
            break
    print(os.path.basename(path), os.path.getsize(path))


def main():
    # screenshots shown on the page: level, win, gallery, daily
    for i, n in enumerate([2, 4, 7, 6], 1):
        im = Image.open(f'{SRC}/phone/phone-{n}.png').convert('RGB')
        im = im.resize((420, 840), Image.LANCZOS)
        save_jpg(im, os.path.join(HERE, 'img', f'shot-{i}.jpg'), 200 * 1024)
    f = Image.open(f'{SRC}/feature-1024x500.png').convert('RGB')
    og = f.resize((1200, 586), Image.LANCZOS)
    canvas = Image.new('RGB', (1200, 630), (245, 236, 218))
    canvas.paste(og, (0, 22))
    save_jpg(canvas, os.path.join(HERE, 'og-image.jpg'), 150 * 1024)
    ic = Image.open('C:/dev/stitch-parade/store/icon-2027/icon-512.png').convert('RGBA')
    ic.resize((48, 48), Image.LANCZOS).save(os.path.join(HERE, 'favicon.png'))
    bgc = Image.new('RGB', (180, 180), (245, 236, 218))
    ic180 = ic.resize((180, 180), Image.LANCZOS)
    bgc.paste(ic180, (0, 0), ic180)
    bgc.save(os.path.join(HERE, 'apple-touch-icon.png'))
    print('images done')


if __name__ == '__main__':
    main()
