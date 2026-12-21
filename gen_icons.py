from PIL import Image, ImageDraw
for n in (192, 512):
    c = n / 2
    im = Image.new("RGB", (n, n), (5, 7, 13))
    d = ImageDraw.Draw(im)
    d.ellipse([n * .08, n * .08, n * .92, n * .92], outline=(0, 229, 255), width=max(2, int(n * .025)))
    d.ellipse([n * .15, n * .15, n * .85, n * .85], outline=(255, 159, 28), width=max(2, int(n * .015)))
    d.polygon([(n * .31, n * .34), (n * .21, n * .15), (n * .43, n * .29)], fill=(0, 229, 255))
    d.polygon([(n * .69, n * .34), (n * .79, n * .15), (n * .57, n * .29)], fill=(0, 229, 255))
    d.polygon([(n * .27, n * .34), (n * .34, n * .24), (n * .73, n * .27), (n * .78, n * .48), (n * .68, n * .72), (n * .50, n * .80), (n * .32, n * .70), (n * .22, n * .52)], fill=(0, 229, 255))
    d.polygon([(n * .50, n * .40), (n * .70, n * .47), (n * .65, n * .61), (n * .50, n * .64), (n * .35, n * .61), (n * .30, n * .47)], fill=(5, 7, 13))
    d.ellipse([n * .35, n * .43, n * .42, n * .50], fill=(255, 159, 28))
    d.ellipse([n * .58, n * .43, n * .65, n * .50], fill=(255, 159, 28))
    d.polygon([(n * .46, n * .61), (n * .54, n * .61), (n * .50, n * .67)], fill=(255, 255, 255))
    im.save(f"icon-{n}.png")
