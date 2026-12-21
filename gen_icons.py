from PIL import Image, ImageDraw, ImageFilter
for n in (192, 512):
    c = n / 2
    g = Image.new("RGB", (n, n), (5, 7, 13))
    gd = ImageDraw.Draw(g)
    gd.ellipse([c - n * .2, c - n * .2, c + n * .2, c + n * .2], fill=(0, 229, 255))
    g = g.filter(ImageFilter.GaussianBlur(n * .07))
    im = Image.blend(Image.new("RGB", (n, n), (5, 7, 13)), g, .9)
    d = ImageDraw.Draw(im)
    for r, col, w in ((.40, (0, 229, 255), .025), (.31, (255, 159, 28), .02), (.22, (0, 229, 255), .015)):
        d.ellipse([c - n * r, c - n * r, c + n * r, c + n * r], outline=col, width=max(2, int(n * w)))
    d.ellipse([c - n * .09, c - n * .09, c + n * .09, c + n * .09], fill=(255, 255, 255))
    im.save(f"icon-{n}.png")
