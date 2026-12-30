"""Makes the two pictures used by the banner: a seamless planet texture and the graded portrait."""
import numpy as np
from PIL import Image, ImageFilter
from svgkit import HERE

rng = np.random.default_rng(25)


def noise(h, w, fy, fx):
    """Periodic noise, so the texture loops without a seam."""
    y, x = np.fft.fftfreq(h)[:, None] * h, np.fft.fftfreq(w)[None] * w
    spec = np.fft.fft2(rng.standard_normal((h, w))) * np.exp(-((y / fy) ** 2 + (x / fx) ** 2))
    n = np.real(np.fft.ifft2(spec))
    return n / np.abs(n).max()


def planet(w=960, h=360):
    y = np.linspace(0, 1, h)[:, None]
    warp = noise(h, w, 10, 14) * .06 + noise(h, w, 26, 40) * .028
    v = y + warp
    bands = .5 + .22 * np.sin(v * 21) + .16 * np.sin(v * 47 + 1.3) + .1 * np.sin(v * 83 + .4)
    bands += noise(h, w, 50, 26) * .16 + noise(h, w, 120, 110) * .13
    bands = np.clip(bands, 0, 1)
    stops = np.array([0, .3, .55, .78, 1])
    cols = np.array([[34, 9, 3], [122, 38, 12], [214, 78, 28], [250, 128, 66], [255, 205, 156]])
    img = np.stack([np.interp(bands, stops, cols[:, c]) for c in range(3)], -1)
    Image.fromarray(img.astype("uint8")).save(HERE / "img/planet.webp", quality=72, method=6)


def portrait(scale=2.2):
    im = Image.open(HERE / "img/portrait-source.png").convert("RGBA").crop((56, 62, 320, 512))
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    a = np.asarray(im.getchannel("A"), float) / 255
    g = np.asarray(im.convert("RGB").convert("L"), float) / 255
    g = np.clip((g - .04) / .80, 0, 1) ** .86
    g = g * g * (3 - 2 * g) * .55 + g * .45
    g += rng.normal(0, .035, g.shape)
    rgb = np.clip(g, 0, 1)[..., None] * np.array([240, 234, 226])

    def rim(dx, blur, color, gain):
        s = np.asarray(im.getchannel("A").filter(ImageFilter.GaussianBlur(blur)), float) / 255
        s = np.roll(s, dx, 1)
        e = np.clip((1 - s) * a * gain, 0, 1)[..., None]
        return e, np.array(color, float)

    for e, c in (rim(-9, 5, (255, 100, 40), 1.5), rim(9, 5, (92, 112, 214), .95)):
        rgb = rgb * (1 - e) + c * e
    fade = np.clip((im.height - np.arange(im.height)) / (im.height * .26), 0, 1)[:, None]
    out = np.dstack([np.clip(rgb, 0, 255), a * fade * 255]).astype("uint8")
    Image.fromarray(out, "RGBA").save(HERE / "img/portrait.webp", quality=80, method=6)


if __name__ == "__main__":
    planet(); portrait()
