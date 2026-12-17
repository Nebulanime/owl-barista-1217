from PIL import Image, ImageDraw, ImageFilter
import os, math, random

N = 2048
TAU = math.tau

def C(h, a=255):
    h = h.lstrip('#')
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)

def L():
    return Image.new('RGBA', (N, N), (0, 0, 0, 0))

def add(base, lay, blur=0):
    if blur:
        lay = lay.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(lay)

def arch(d, box, fill):
    x0, y0, x1, y1 = box
    r = (x1 - x0) // 2
    d.rectangle((x0, y0 + r, x1, y1), fill=fill)
    d.pieslice((x0, y0, x1, y0 + r * 2), 180, 360, fill=fill)

def shadow(base, box, amount=100, blur=36):
    lay = L()
    ImageDraw.Draw(lay).ellipse(box, fill=(55, 28, 16, amount))
    add(base, lay, blur)

def jar(d, x, y, w, h, body, lid):
    d.rounded_rectangle((x, y + 34, x + w, y + h), 26, fill=body, outline=C('523529'), width=7)
    d.ellipse((x, y + 8, x + w, y + 64), fill=body, outline=C('523529'), width=7)
    d.rounded_rectangle((x + w * .12, y - 20, x + w * .88, y + 24), 18, fill=lid, outline=C('523529'), width=7)
    d.arc((x + 18, y + 76, x + w - 24, y + h - 20), 196, 326, fill=C('FFF3D6', 115), width=12)
    d.ellipse((x + w * .24, y + 30, x + w * .77, y + 48), fill=C('FFF3D6', 70))

def cup(d, x, y, w, h, body):
    d.ellipse((x + w * .72, y + h * .18, x + w * 1.33, y + h * .72), outline=body, width=25)
    d.polygon([(x, y), (x + w, y), (x + w * .82, y + h), (x + w * .18, y + h)], fill=body, outline=C('523529'), width=7)
    d.ellipse((x, y - 19, x + w, y + 28), fill=C('F4D8A4'), outline=C('523529'), width=7)
    d.ellipse((x + w * .08, y - 9, x + w * .92, y + 15), fill=C('7B4329'))
    d.line((x + w * .24, y + 25, x + w * .24, y + h - 27), fill=C('FFF5DF', 125), width=12)

def background():
    im = Image.new('RGBA', (N, N))
    d = ImageDraw.Draw(im)
    for y in range(N):
        t = y / (N - 1)
        k = t * t * (3 - 2 * t)
        col = (int(247 - 60 * k), int(229 - 113 * k), int(198 - 127 * k), 255)
        d.line((0, y, N, y), fill=col)
    glow = L()
    gd = ImageDraw.Draw(glow)
    gd.ellipse((-90, -140, 1040, 1010), fill=C('FFF2C9', 135))
    gd.ellipse((90, 60, 720, 720), fill=C('FFF9E9', 105))
    add(im, glow, 150)
    rays = L()
    rd = ImageDraw.Draw(rays)
    for pts, a in [([(455, 530), (535, 475), (1760, 1130), (1530, 1370)], 20),
                   ([(465, 590), (540, 625), (1500, 1590), (1290, 1710)], 18),
                   ([(470, 330), (585, 315), (1820, 825), (1590, 995)], 13)]:
        rd.polygon(pts, fill=C('FFF4D2', a))
    add(im, rays, 30)
    shadow(im, (1320, 735, 2000, 900), 90, 45)
    frame = C('70452C')
    arch(ImageDraw.Draw(im), (126, 78, 798, 1055), frame)
    arch(ImageDraw.Draw(im), (185, 142, 739, 1055), C('F7E3B6'))
    glass = L()
    gd = ImageDraw.Draw(glass)
    arch(gd, (210, 166, 714, 1042), C('F8E8C3'))
    gd.ellipse((250, 185, 665, 620), fill=C('FFF9E9', 145))
    gd.ellipse((430, 365, 610, 535), fill=C('FFF4CD', 90))
    add(im, glass, 8)
    d = ImageDraw.Draw(im)
    d.rectangle((440, 168, 482, 1040), fill=frame)
    d.rectangle((208, 617, 716, 653), fill=frame)
    d.arc((208, 168, 716, 676), 180, 360, fill=frame, width=19)
    d.rounded_rectangle((102, 1014, 822, 1092), 22, fill=C('5B3827'))
    d.rectangle((102, 1014, 822, 1030), fill=C('94603B'))
    d.ellipse((550, 212, 684, 286), fill=C('FFF4CC', 105))
    shelf = L()
    sd = ImageDraw.Draw(shelf)
    for yy in (384, 596, 808):
        sd.rounded_rectangle((1450, yy, 2005, yy + 34), 12, fill=C('6A3D29'))
        sd.rectangle((1450, yy, 2005, yy + 10), fill=C('A76B40'))
    for xx in (1505, 1810):
        sd.rectangle((xx, 330, xx + 34, 850), fill=C('5A3324'))
    add(im, shelf, 5)
    feats = L()
    fd = ImageDraw.Draw(feats)
    jar(fd, 1540, 238, 128, 158, C('AFC2A1'), C('E9D7AD'))
    jar(fd, 1710, 255, 106, 140, C('C88C54'), C('F2DFB7'))
    cup(fd, 1870, 264, 93, 112, C('EAD9B9'))
    jar(fd, 1545, 468, 116, 142, C('D8B16C'), C('7F8D67'))
    cup(fd, 1718, 474, 104, 118, C('B5C2AE'))
    cup(fd, 1878, 474, 92, 112, C('E8C69A'))
    jar(fd, 1544, 675, 125, 145, C('9DA98F'), C('E4C999'))
    cup(fd, 1730, 687, 123, 118, C('EAD8B4'))
    add(im, feats, 2)
    lamp = L()
    ld = ImageDraw.Draw(lamp)
    ld.line((1580, 0, 1580, 214), fill=C('3A2B22'), width=12)
    ld.polygon([(1450, 344), (1710, 344), (1668, 222), (1494, 222)], fill=C('CB7642'), outline=C('573326'), width=9)
    ld.ellipse((1470, 333, 1690, 370), fill=C('F7C66D'), outline=C('573326'), width=8)
    ld.ellipse((1535, 356, 1625, 400), fill=C('FFF2B8', 100))
    add(im, lamp, 2)
    halo = L()
    ImageDraw.Draw(halo).ellipse((1420, 300, 1740, 500), fill=C('FFD990', 80))
    add(im, halo, 60)
    return im

def hero(im):
    dark = C('4A2D22')
    brown = C('805039')
    warm = C('A16B47')
    cream = C('F1D6AD')
    sage = C('7E9276')
    sage_dark = C('5F745B')
    shadow(im, (905, 800, 1425, 1500), 78, 55)
    stool = L()
    sd = ImageDraw.Draw(stool)
    sd.line((900, 1370, 870, 1510), fill=C('5B3725'), width=42)
    sd.line((1160, 1370, 1198, 1510), fill=C('5B3725'), width=42)
    sd.ellipse((836, 1315, 1218, 1438), fill=C('9A5D32'), outline=C('51301F'), width=11)
    sd.ellipse((872, 1332, 1180, 1414), fill=C('B77843'))
    add(im, stool, 3)
    fur = L()
    fd = ImageDraw.Draw(fur)
    for pts in [[(822, 485), (738, 455), (812, 540)], [(792, 575), (698, 600), (790, 644)],
                [(802, 666), (730, 724), (814, 735)], [(832, 774), (785, 833), (862, 812)],
                [(1204, 486), (1287, 452), (1218, 548)], [(1228, 574), (1320, 592), (1230, 648)],
                [(1214, 671), (1284, 722), (1207, 738)], [(1189, 776), (1248, 827), (1165, 811)],
                [(860, 424), (810, 318), (908, 388)], [(1086, 404), (1174, 306), (1200, 444)],
                [(1116, 394), (1242, 342), (1220, 448)], [(928, 1320), (892, 1394), (970, 1352)],
                [(1080, 1368), (1138, 1427), (1150, 1360)]]:
        fd.polygon(pts, fill=brown, outline=dark, width=6)
    add(im, fur, 1)
    body = L()
    bd = ImageDraw.Draw(body)
    bd.ellipse((822, 650, 1240, 1435), fill=brown, outline=dark, width=11)
    bd.ellipse((790, 374, 1255, 914), fill=brown, outline=dark, width=11)
    bd.ellipse((886, 518, 1178, 884), fill=warm)
    bd.ellipse((918, 735, 1150, 1390), fill=cream)
    bd.ellipse((892, 708, 1044, 826), fill=C('B87B50', 55))
    bd.ellipse((1075, 705, 1214, 822), fill=C('4B2C21', 60))
    bd.arc((842, 702, 940, 836), 90, 265, fill=C('C88B59'), width=12)
    bd.arc((1150, 718, 1240, 844), 270, 95, fill=C('4A2C21'), width=16)
    for yy, xx in [(946, 966), (1004, 940), (1062, 974), (1120, 952), (978, 1225), (1060, 1228)]:
        bd.ellipse((xx - 11, yy - 7, xx + 11, yy + 7), fill=C('8C5B3D', 105))
    add(im, body, 1)
    face = L()
    qd = ImageDraw.Draw(face)
    qd.ellipse((850, 512, 1018, 724), fill=C('F5DDB4'), outline=dark, width=8)
    qd.ellipse((1026, 509, 1194, 714), fill=C('F5DDB4'), outline=dark, width=8)
    qd.ellipse((872, 746, 976, 801), fill=C('E99B87', 95))
    qd.ellipse((1072, 742, 1182, 797), fill=C('E99B87', 95))
    add(im, face, 3)
    eyes = L()
    ed = ImageDraw.Draw(eyes)
    ed.ellipse((916, 598, 994, 690), fill=C('E0A047'), outline=dark, width=5)
    ed.ellipse((942, 618, 980, 678), fill=C('38251D'))
    ed.ellipse((953, 627, 965, 641), fill=C('FFF8DF'))
    ed.polygon([(846, 523), (1017, 528), (1010, 619), (938, 647), (855, 611)], fill=brown)
    ed.line((856, 606, 921, 638, 1005, 624), fill=dark, width=17, joint='curve')
    ed.ellipse((1080, 579, 1152, 664), fill=C('C68E4A'), outline=dark, width=5)
    ed.ellipse((1102, 613, 1131, 648), fill=C('6D5942'))
    ed.ellipse((1106, 619, 1115, 628), fill=C('FFF8DF'))
    ed.polygon([(1050, 512), (1198, 514), (1176, 598), (1112, 618), (1056, 585)], fill=brown)
    ed.line((1052, 579, 1117, 613, 1176, 586), fill=dark, width=14, joint='curve')
    ed.arc((888, 477, 984, 551), 198, 337, fill=C('583725'), width=10)
    ed.arc((1052, 470, 1150, 546), 203, 342, fill=C('583725'), width=10)
    add(im, eyes, 3)
    beak = L()
    kd = ImageDraw.Draw(beak)
    kd.polygon([(1021, 704), (1071, 740), (1022, 784), (987, 744)], fill=C('D99A3E'), outline=dark, width=7)
    kd.ellipse((1007, 736, 1041, 772), fill=C('4D2B1E'))
    kd.ellipse((1012, 741, 1036, 766), fill=C('2F1C16'))
    add(im, beak, 2)
    apron = L()
    ad = ImageDraw.Draw(apron)
    ad.line((936, 916, 872, 1070), fill=sage_dark, width=26)
    ad.line((1112, 909, 1180, 1050), fill=sage_dark, width=26)
    ad.polygon([(933, 907), (1117, 906), (1180, 1318), (870, 1318)], fill=sage, outline=sage_dark, width=9)
    ad.rounded_rectangle((938, 1080, 1112, 1234), 25, fill=C('657C60'), outline=C('D5DDBF'), width=7)
    ad.line((956, 1086, 1094, 1086), fill=C('536C52'), width=9)
    ad.rounded_rectangle((1063, 1008, 1127, 1067), 8, fill=C('EFE0B8'), outline=C('5A4330'), width=6)
    ad.line((1095, 1007, 1095, 988), fill=C('5A4330'), width=5)
    ad.ellipse((1087, 1024, 1103, 1040), fill=C('B16B4F'))
    add(im, apron, 2)
    wing = L()
    wd = ImageDraw.Draw(wing)
    wd.polygon([(1158, 886), (1236, 765), (1322, 653), (1372, 704), (1305, 823), (1240, 985)], fill=brown, outline=dark, width=9)
    wd.polygon([(1219, 941), (1260, 825), (1316, 747), (1285, 883)], fill=warm)
    for p in [(1280, 690), (1302, 720), (1328, 674)]:
        wd.polygon([(p[0], p[1]), (p[0] + 24, p[1] - 38), (p[0] + 34, p[1] + 4)], fill=brown, outline=dark, width=5)
    wd.polygon([(846, 910), (795, 1082), (803, 1314), (876, 1358), (905, 1162)], fill=brown, outline=dark, width=9)
    wd.polygon([(854, 970), (824, 1110), (835, 1280), (866, 1248)], fill=warm)
    add(im, wing, 2)
    pitcher = L()
    pd = ImageDraw.Draw(pitcher)
    pd.ellipse((1440, 516, 1540, 670), outline=C('4A4C4D'), width=28)
    pd.ellipse((1456, 532, 1524, 654), outline=C('D6D8D5'), width=12)
    pd.polygon([(1304, 482), (1446, 502), (1471, 691), (1320, 711), (1287, 626)], fill=C('9EA7A7'), outline=C('3E4344'), width=10)
    pd.polygon([(1247, 660), (1300, 610), (1327, 651), (1296, 704)], fill=C('B9C1C0'), outline=C('3E4344'), width=9)
    pd.ellipse((1294, 465, 1456, 524), fill=C('D6DCD8'), outline=C('3E4344'), width=9)
    pd.ellipse((1322, 478, 1428, 513), fill=C('7D8788'))
    pd.line((1330, 542, 1338, 664), fill=C('F0F2EA'), width=15)
    pd.line((1378, 526, 1390, 662), fill=C('6D7779', 110), width=12)
    add(im, pitcher, 2)

def wing_tip(im):
    lay = L()
    d = ImageDraw.Draw(lay)
    d.polygon([(763, 1434), (820, 1395), (876, 1445), (850, 1516), (803, 1540), (770, 1494)], fill=C('805039'), outline=C('4A2D22'), width=8)
    for x in (790, 826, 858):
        d.ellipse((x - 19, 1485, x + 19, 1538), fill=C('9E6945'), outline=C('4A2D22'), width=5)
    add(im, lay, 1)

def counter(im):
    lay = L()
    d = ImageDraw.Draw(lay)
    d.rectangle((0, 1418, N, N), fill=C('7A442B'))
    d.rectangle((0, 1428, N, 1540), fill=C('B86F3E'))
    d.rectangle((0, 1540, N, 1570), fill=C('8B4E30'))
    d.rectangle((0, 1570, N, N), fill=C('71402A'))
    d.line((0, 1438, N, 1438), fill=C('D69457'), width=13)
    d.line((0, 1570, N, 1570), fill=C('4E2C20'), width=16)
    for y in range(1618, N, 52):
        pts = [(x, y + int(9 * math.sin(x / 133 + y / 61))) for x in range(0, N + 24, 24)]
        d.line(pts, fill=C('B36E42', 34), width=7)
    for x in range(130, N, 290):
        d.line((x, 1574, x + 55, N), fill=C('44271D', 30), width=5)
    add(im, lay, 1)
    shadow(im, (610, 1755, 1540, 1995), 110, 48)

def heart_points(cx, cy, w, squash=.62, bend=.18):
    raw = []
    for i in range(241):
        t = TAU * i / 240
        hx = 16 * math.sin(t) ** 3
        hy = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        nx = hx / 16
        ny = (5 - hy) / 22
        if nx < 0:
            nx *= 1.16
        else:
            nx *= .84
            if ny < 0:
                ny *= .68
        nx += bend * max(0, (ny - .18) / .82) ** 2
        raw.append((nx, ny))
    top = min(y for _, y in raw)
    bottom = max(y for _, y in raw)
    h = w * .66 * squash
    return [(cx + x * w / 2, cy - h / 2 + (y - top) / (bottom - top) * h) for x, y in raw]

def mug(im):
    lay = L()
    d = ImageDraw.Draw(lay)
    d.ellipse((640, 1772, 1518, 1972), fill=C('D9C39F'), outline=C('6F4B35'), width=11)
    d.ellipse((696, 1802, 1460, 1938), fill=C('F2E0C1'), outline=C('C2A27C'), width=7)
    d.ellipse((1352, 1494, 1628, 1774), outline=C('6F4B35'), width=111)
    d.ellipse((1366, 1511, 1611, 1756), outline=C('D9C6A6'), width=88)
    d.ellipse((1396, 1540, 1580, 1726), outline=C('F2E1C2'), width=30)
    d.rounded_rectangle((710, 1488, 1422, 1872), 190, fill=C('E6CFAC'), outline=C('6F4B35'), width=12)
    shade = L()
    ImageDraw.Draw(shade).ellipse((1160, 1508, 1490, 1882), fill=C('7B5139', 75))
    add(lay, shade, 33)
    d = ImageDraw.Draw(lay)
    d.arc((746, 1520, 980, 1850), 98, 250, fill=C('FFF0D4'), width=26)
    d.ellipse((690, 1400, 1445, 1720), fill=C('EFDCBA'), outline=C('6F4B35'), width=12)
    d.ellipse((749, 1438, 1387, 1687), fill=C('F8E9CE'), outline=C('B99772'), width=11)
    d.ellipse((774, 1462, 1361, 1662), fill=C('8B5439'), outline=C('6C3F2D'), width=8)
    d.ellipse((800, 1474, 1332, 1648), fill=C('99613E'))
    d.arc((818, 1487, 1308, 1634), 188, 348, fill=C('CFA171', 120), width=18)
    add(im, lay, 2)
    heart_shape = heart_points(1058, 1560, 330)
    hs = L()
    ImageDraw.Draw(hs).polygon([(x + 7, y + 11) for x, y in heart_shape], fill=C('5C3526', 118))
    add(im, hs, 9)
    heart = L()
    hd = ImageDraw.Draw(heart)
    hd.polygon(heart_shape, fill=C('F8E7C6'), outline=C('C28D63'), width=5)
    add(im, heart, 2)
    rim = L()
    rd = ImageDraw.Draw(rim)
    rd.arc((766, 1445, 1373, 1684), 28, 151, fill=C('FFF3DA', 165), width=14)
    rd.arc((770, 1460, 1368, 1674), 205, 330, fill=C('6B422F', 90), width=9)
    add(im, rim, 3)

def curve_points(p0, p1, p2, p3, n=80, wig=0, freq=4):
    pts = []
    for i in range(n + 1):
        t = i / n
        a, b, c, k = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t ** 2, t ** 3
        x = a * p0[0] + b * p1[0] + c * p2[0] + k * p3[0] + wig * math.sin(t * TAU * freq)
        y = a * p0[1] + b * p1[1] + c * p2[1] + k * p3[1]
        pts.append((x, y))
    return pts

def stream_edges(pts, w0, w1, ox=0, oy=0):
    left, right = [], []
    last = len(pts) - 1
    for i, (x, y) in enumerate(pts):
        t = i / last
        tx = pts[min(i + 1, last)][0] - pts[max(i - 1, 0)][0]
        ty = pts[min(i + 1, last)][1] - pts[max(i - 1, 0)][1]
        s = math.hypot(tx, ty) or 1
        nx, ny = -ty / s, tx / s
        half = w0 + (w1 - w0) * t
        px, py = x + ox, y + oy
        left.append((px + nx * half, py + ny * half))
        right.append((px - nx * half, py - ny * half))
    return left, right

def pour(im):
    pts = curve_points((1252, 676), (1328, 972), (1040, 1224), (1070, 1512), 120, 13, 7)
    lay = L()
    d = ImageDraw.Draw(lay)
    sl, sr = stream_edges(pts, 15, 7, 11, 13)
    d.polygon(sl + sr[::-1], fill=C('5B3526', 80))
    add(im, lay, 7)
    milk = L()
    md = ImageDraw.Draw(milk)
    ml, mr = stream_edges(pts, 10, 5)
    md.polygon(ml + mr[::-1], fill=C('FFF9E7'))
    md.line([(x - 3, y) for x, y in pts[:-8]], fill=C('FFFFFF'), width=5, joint='curve')
    md.ellipse((1038, 1492, 1107, 1537), fill=C('FFF8E6'))
    add(im, milk, 1)
    steam = L()
    sd = ImageDraw.Draw(steam)
    for p in [(850, 1502), (1055, 1480), (1288, 1515)]:
        sd.line(curve_points(p, (p[0] - 46, 1320), (p[0] + 73, 1190), (p[0] + 17, 1035), 85, 20, 3), fill=C('FFF7E0', 38), width=30, joint='curve')
        sd.line(curve_points(p, (p[0] - 30, 1400), (p[0] + 35, 1265), (p[0] + 10, 1130), 85, 11, 4), fill=C('FFFDF0', 55), width=9, joint='curve')
    add(im, steam, 15)

def bean(d, x, y, w=44, h=30):
    d.ellipse((x - w / 2, y - h / 2, x + w / 2, y + h / 2), fill=C('6B3C25'), outline=C('4A291C'), width=4)
    d.arc((x - w / 2 + 6, y - h / 2 + 4, x + w / 2 - 6, y + h / 2 - 4), 105, 260, fill=C('C18A57'), width=5)

def details(im):
    lay = L()
    d = ImageDraw.Draw(lay)
    d.line((355, 1940, 684, 1834), fill=C('5E5D59'), width=39)
    d.line((355, 1940, 684, 1834), fill=C('C7C9C4'), width=24)
    d.ellipse((605, 1772, 782, 1882), fill=C('B9BEBA'), outline=C('4E504D'), width=9)
    d.ellipse((639, 1794, 751, 1861), fill=C('E5E3D6'), outline=C('838782'), width=5)
    d.ellipse((1510, 1730, 1990, 1962), fill=C('C7B092'), outline=C('684839'), width=11)
    d.ellipse((1552, 1761, 1948, 1937), fill=C('EBD9BA'), outline=C('AA8B6D'), width=6)
    d.arc((1602, 1756, 1930, 1932), 198, 343, fill=C('8D5428'), width=121)
    d.arc((1624, 1776, 1907, 1920), 205, 335, fill=C('D9973F'), width=91)
    d.arc((1654, 1798, 1878, 1903), 212, 328, fill=C('F0B85F'), width=45)
    for x, y in [(1644, 1814), (1694, 1788), (1747, 1777), (1801, 1784), (1851, 1800)]:
        d.arc((x - 25, y - 14, x + 27, y + 24), 200, 342, fill=C('B96D2C'), width=7)
    d.polygon([(1590, 1845), (1628, 1810), (1621, 1870)], fill=C('C78233'))
    d.polygon([(1918, 1845), (1881, 1808), (1890, 1872)], fill=C('C78233'))
    for x, y in [(254, 1690), (337, 1740), (445, 1646), (520, 1884), (1562, 1688), (1487, 1902), (1912, 1664), (1942, 1903)]:
        bean(d, x, y)
    for x, y, s in [(698, 1812, 19), (1474, 1824, 15), (686, 1880, 11), (1541, 1888, 13), (604, 1692, 8)]:
        d.ellipse((x - s, y - s, x + s, y + s), fill=C('FFF7E3'), outline=C('D7BA8F'), width=3)
    d.polygon([(1030, 1118), (1052, 1142), (1035, 1195), (1007, 1148)], fill=C('FFF8E6'), outline=C('D8BE99'), width=3)
    d.ellipse((990, 1156, 1017, 1179), fill=C('FFF8E6'))
    add(im, lay, 2)

def finish(im):
    mask = Image.new('L', (N, N), 175)
    ImageDraw.Draw(mask).ellipse((170, 145, 1878, 1905), fill=0)
    mask = mask.filter(ImageFilter.GaussianBlur(175))
    vig = Image.new('RGBA', (N, N), C('5B321F'))
    vig.putalpha(mask)
    im.alpha_composite(vig)
    rng = random.Random(1217)
    grain = L()
    gd = ImageDraw.Draw(grain)
    for _ in range(9000):
        x, y = int(rng.random() * N), int(rng.random() * N)
        gd.point((x, y), fill=(255, 244, 218, rng.randint(8, 25)))
    add(im, grain, 0)
    out = im.convert('RGB').resize((1024, 1024), Image.Resampling.LANCZOS)
    try:
        os.makedirs('/output', exist_ok=True)
        path = '/output/entry.png'
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'entry.png')
    out.save(path, 'PNG', optimize=True)
    if os.path.getsize(path) > 1048576:
        out.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG).save(path, 'PNG', optimize=True)

def main():
    im = background()
    hero(im)
    counter(im)
    mug(im)
    wing_tip(im)
    pour(im)
    details(im)
    finish(im)

if __name__ == '__main__':
    main()
