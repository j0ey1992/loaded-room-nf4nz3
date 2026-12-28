"""A real supermarket by day: pale polished floor under strip lights, a wall of chillers, the in-store bakery, and a glass front onto the car park."""
from kit import *
from parts import *
import os

HEIGHT = 4.5
FONT = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
LAB = ('#e8503f', '#f2a63a', '#2f8f7a', '#f4d35e', '#3c6fb4', '#8a4fa3', '#f08a9c', '#7cc46a')


def text(s, size, depth, m, mw, align='CENTER'):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.size = size; c.extrude = depth / 2; c.align_x = align; c.align_y = 'CENTER'; c.space_character = 1.14
    c.bevel_depth = min(.012, depth / 5); c.bevel_resolution = 2; c.font = bpy.data.fonts.load(FONT, check_existing=True)
    o = bpy.data.objects.new('t', c); o.matrix_world = mw
    return add(o, m, smooth=False)


BACK = lambda x, z, y=-.5: T(x, -y, z, rx=pi / 2)               # on the right wall, facing the room
SIDE = lambda y, z, x=-.5: T(x, -y, z, rx=pi / 2, rz=pi / 2)    # on the left wall, facing the room


def terrazzo(name, base, chips, rough=.16):
    """Polished stone with chips of other colours in it."""
    m = mat(name, base, rough, coat=.6); nt = m.node_tree; n = nt.nodes; l = nt.links
    b = n['Principled BSDF']; g = n.new('ShaderNodeNewGeometry')
    mix = b.inputs['Base Color'].links[0].from_node; prev = None
    for i, (c, sc, th) in enumerate(chips):
        v = n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = sc; l.new(g.outputs['Position'], v.inputs['Vector'])
        r = n.new('ShaderNodeMath'); r.operation = 'LESS_THAN'; r.inputs[1].default_value = th; l.new(v.outputs['Distance'], r.inputs[0])
        k = n.new('ShaderNodeMix'); k.data_type = 'RGBA'; k.inputs['A'].default_value = lin(base); k.inputs['B'].default_value = lin(c); l.new(r.outputs[0], k.inputs['Factor'])
        if prev: l.new(prev, k.inputs['A'])
        prev = k.outputs['Result']
    l.new(prev, mix.inputs['A'])
    return m


def sector(cx, cy, r0, r1, a0, a1, z, h, m, N=64, edge=.004):
    P = [(r1 * math.cos(a0 + (a1 - a0) * i / N), r1 * math.sin(a0 + (a1 - a0) * i / N)) for i in range(N + 1)]
    if r0: P += [(r0 * math.cos(a1 - (a1 - a0) * i / N), r0 * math.sin(a1 - (a1 - a0) * i / N)) for i in range(N + 1)]
    elif a1 - a0 > 6.2: P = P[:-1]
    return extrude(P, h, cx, cy, z, m, edge=edge, seg=1)


def make():
    dark = mat('dark', '#17242a', .5)
    green = mat('tilegreen', '#eef1f0', .2, coat=.6)
    green2 = mat('tilegreen2', '#e2e7e6', .2, coat=.6)
    deep = mat('deep', '#123c33', .5)
    cream = mat('plaster', '#f1f3f1', .8, bump=.08, scale=30)
    wood = mat('trim', '#c3cacd', .35, metal=.5)
    brass = mat('brass', '#aeb8be', .28, metal=.8)
    steel = mat('steel', '#c2ccd2', .3, metal=.8)
    white = mat('white', '#f7f2e6', .4, coat=.3)
    ink = mat('ink', '#20242c', .5)
    flesh = mat('flesh', '#e9493f', .3, coat=.5)
    rind = mat('rind', '#8fcf72', .3, coat=.5)
    warm = mat('warm', '#fff6e6', emit=1.6)
    cool = mat('cool', '#d8f6ff', emit=2.4)

    # ---- floor: big cream and mint slabs, a green border with a brass line
    a = terrazzo('floorA', '#dcdfdb', (('#d3d8d6', 10, .16), ('#f8f9f7', 9, .15)), .10)
    b = terrazzo('floorB', '#cbd2cf', (('#cad1cf', 10, .16), ('#f1f3f1', 9, .15)), .10)
    e = terrazzo('floorE', '#aab4b3', (('#b7c0bf', 10, .16), ('#dce1e0', 8, .12)), .12)
    fresh_ = terrazzo('fresh', '#a9d3a5', (('#97c594', 10, .15), ('#c3e3bd', 9, .14)), .12)
    oak = mat('oak', '#c08a55', .3, kind='wood', coat=.4); oak2 = mat('oak2', '#ae7843', .3, kind='wood', coat=.4)
    for x, y, z in floors():
        bx(x - .5, x + .5, y - .5, y + .5, z - .42, z - .02, dark, 0)
        edge = x in (0, W - 1) or y in (0, D - 1)
        if 13 <= x <= 16 and 9 <= y <= 13:  # planks under the cafe
            for i in range(3): bx(x - .5, x + .498, y - .497 + i / 3, y - .503 + (i + 1) / 3, z - .05, z, (oak, oak2)[(i + x * 2 + y) % 2], .004, seg=1)
            continue
        bx(x - .496, x + .496, y - .496, y + .496, z - .05, z, fresh_ if x <= 3 and 1 <= y <= 4 else e if edge else (a, b)[(x + y) % 2], .005, seg=1)
    # a green guide line from the door, and waiting lines at the checkouts
    line = mat('line', '#16894a', .3, coat=.4); red = mat('redline', '#e23b35', .3, coat=.4)
    bx(.5, 12.4, 10.02, 10.10, 0, .004, line, 0)
    for x in (5, 8, 11): bx(x - .40, x + .40, 10.36, 10.44, 0, .004, red, 0)
    # a coir mat at the door
    slab(1.5, 2.5, .03, .08, .42, -13, .0, mat('mat', '#3b4148', .95, bump=1, scale=90), .01); ringline(outline(1.3, 2.3, .05)[::4], .012, mat('matline', '#8a949b', .8), .42, -13, .031)
    # the edge of the floor
    bx(-.5, W - .5, D - .5, D - .44, -.42, -.0, wood, .02); bx(W - .5, W - .44, -.5, D - .44, -.42, -.0, wood, .02)
    bx(-.5, W - .5, D - .47, D - .42, -.10, -.03, brass, .01); bx(W - .47, W - .42, -.5, D - .44, -.10, -.03, brass, .01)

    x1, y1, top = W - .5, D - .5, HEIGHT - .35

    # ---- right wall
    f0, f1, zb, zt = .55, 11.35, .22, 2.42                 # the fridges
    o0, o1 = 12.45, 17.05                                  # the bakery
    bx(-.86, x1, -1.25, -1.05, -.42, top, deep, .01)
    bx(-.86, f0, -1.05, -.5, -.42, top, cream, 0); bx(f1, o0, -1.05, -.5, -.42, top, cream, 0); bx(o1, x1, -1.05, -.5, -.42, top, cream, 0)
    bx(f0, f1, -1.05, -.5, zt + .02, top, cream, 0); bx(o0, o1, -1.05, -.5, 2.55, top, cream, 0); bx(f0, f1, -1.05, -.5, -.42, zb, dark, 0); bx(o0, o1, -1.05, -.5, -.42, .05, dark, 0)
    # fridges: a bright box, shelves of bottles, cartons and cheese, glass doors
    bx(f0, f1, -1.04, -1.01, zb, zt, mat('fback', '#e4f7fb', emit=.75), 0)
    bx(f0, f1, -1.01, -.55, zt - .08, zt, white, 0); n = 8; w = (f1 - f0) / n
    for i in range(n + 1): bx(f0 + i * w - .035, f0 + i * w + .035, -1.01, -.56, zb, zt, white, .008)
    zs = (.30, .82, 1.32, 1.82)
    for k, z in enumerate(zs):
        bx(f0, f1, -1.01, -.66, z - .035, z, white, .006); bx(f0, f1, -.67, -.64, z - .05, z + .025, steel, .004)
        for i in range(n):
            xx = f0 + i * w + .10; end = f0 + (i + 1) * w - .10
            while xx < end - .06:
                kind = R.choice('bbcmjy'); col = R.choice(LAB); run = R.randint(3, 5)
                for q in range(run):
                    if xx > end - .08: break
                    if kind == 'b':
                        lathe([(.045, 0), (.05, .01), (.05, .22), (.022, .32), (.02, .38), (.024, .385), (.024, .41)], xx + .05, .76, z, mat('btl' + col, col, .15, coat=.5), 16)
                        lathe([(.0515, .07), (.0515, .17)], xx + .05, .76, z, white, 16, cap=False); xx += .115
                    elif kind == 'c':
                        bx(xx, xx + .12, -.84, -.70, z, z + .28, mat('crt' + col, col, .5), .006, seg=1); bx(xx + .015, xx + .105, -.70, -.697, z + .08, z + .18, white, 0); extrude([(-.06, 0), (.06, 0), (0, .07)], .13, xx + .06, .835, z + .28, white, edge=.004, rx=pi / 2, seg=1); xx += .135
                    elif kind == 'm':
                        lathe([(.05, 0), (.055, .01), (.055, .20), (.03, .27), (.03, .31)], xx + .06, .76, z, white, 16); lathe([(.034, .29), (.034, .33)], xx + .06, .76, z, mat('btl' + col, col, .3), 14); xx += .125
                    elif kind == 'j':
                        for s in (0, 1): lathe([(.058, 0), (.05, .10), (.056, .105)], xx + .065, .76, z + s * .11, mat('crt' + col, col, .4), 16)
                        xx += .135
                    else:
                        sector(xx + .1, .76, 0, .1, .0, 2 * pi - (.9 if q % 2 else 0), z, .10, mat('cheese' + str(q % 2), ('#f2b632', '#f7dc8a')[q % 2], .5), 24); sector(xx + .1, .76, 0, .1, .0, 2 * pi - (.9 if q % 2 else 0), z + .11, .10, mat('cheese2', '#d9452f', .4), 24); xx += .22
                xx += .03
    for i in range(n):  # doors: a frame, a pane with a streak of light, a long brass handle
        xa, xb = f0 + i * w + .02, f0 + (i + 1) * w - .02
        for p in ((xa, xa + .06, zb + .02, zt - .02), (xb - .06, xb, zb + .02, zt - .02), (xa, xb, zb + .02, zb + .09), (xa, xb, zt - .09, zt - .02)): bx(p[0], p[1], -.53, -.47, p[2], p[3], ink, .012)
        s = 1 if i % 2 else 0; hx = xa + .11 if s else xb - .11
        tube([(hx, .47, .85), (hx, .41, .90), (hx, .41, 1.55), (hx, .47, 1.60)], .02, brass)
        q = xa + w * .30
        add(mesh([(q, .495, zb + .1), (q + .13, .495, zb + .1), (q + .62, .495, zt - .1), (q + .42, .495, zt - .1)], [(0, 1, 2, 3)]), mat('streak', '#ffffff', emit=.6, trans=.88))
        bx(xa + .1, xb - .1, -.60, -.57, zt - .13, zt - .10, cool, 0)
    # a green canopy with a scalloped edge over the fridges
    bx(f0 - .1, f1 + .1, -.52, -.215, zt + .0, zt + .22, white, .02); bx(f0, f1, -.40, -.36, zt - .0, zt + .022, cool, 0)
    # the big fascia: white letters on green, as every shop has it
    fas = mat('fascia', '#16894a', .35, coat=.4); lit = mat('letters', '#ffffff', emit=1.0)
    for a_, b_, m_ in ((f0 - .1, f1 + .1, fas), (o0 - .1, o1 + .1, mat('fascia2', '#d8332f', .35, coat=.4))): bx(a_, b_, -.52, -.38, 2.86, 3.96, m_, .03); bx(a_, b_, -.385, -.365, 2.86, 2.91, white, .004)
    text('SUPERMARKET', 1.02, .02, lit, BACK((f0 + f1) / 2, 3.44, -.365)); text('BAKERY', .74, .02, lit, BACK((o0 + o1) / 2, 3.44, -.365))
    for x_, t_ in ((2.0, 'MILK'), (4.65, 'CHEESE'), (7.3, 'JUICE'), (9.95, 'READY MEALS')): text(t_, .2, .01, fas, BACK(x_, zt + .10, -.20))

    # bakery: steel ovens with lit windows between two racks of bread
    bx(o0, o1, -1.05, -1.02, .05, 2.55, white, 0); mid = (o0 + o1) / 2; steel2 = mat('steel2', '#9aa5ac', .3, metal=.8)
    bx(mid - 1.02, mid + 1.02, -1.02, -.56, .05, 2.5, steel, .02)
    for k in range(3):
        z = .30 + k * .72
        bx(mid - .94, mid + .60, -.57, -.52, z, z + .62, steel2, .02); bx(mid - .84, mid + .50, -.53, -.515, z + .10, z + .48, mat('ovenin', '#ffb45e', emit=.8), .01)
        for q in range(5): egg(.10, .02, .07, mid - .68 + q * .255, .508, z + .22, mat('ovbread', '#a8622a', .6))
        bx(mid - .84, mid + .50, -.512, -.50, z + .13, z + .145, ink, 0); tube([(mid - .80, .46, z + .555), (mid + .46, .46, z + .555)], .02, brass)
        bx(mid + .66, mid + .96, -.57, -.54, z, z + .62, ink, .01); bx(mid + .71, mid + .91, -.54, -.53, z + .42, z + .54, mat('disp', '#7fe8a8', emit=.9), 0)
        for q in range(2): disc(.045, .03, 0, 0, 0, white, .006, seg=24); Item.cur.objs[-1].matrix_world = Item.cur.m @ BACK(mid + .81, z + .28 - q * .14, -.545)
    for s in (-1, 1):  # racks
        xa, xb = (o0 + .06, mid - 1.08) if s < 0 else (mid + 1.08, o1 - .06)
        for z in (.36, .86, 1.36, 1.86):
            bx(xa, xb, -1.02, -.58, z - .04, z, steel, .01); bx(xa, xb, -.60, -.56, z - .06, z + .05, white, .008); x = xa + .13
            bx(xa + .1, xa + .32, -.558, -.55, z - .05, z + .04, mat('yel', '#ffd83a', .5), 0)
            while x < xb - .08:
                c = R.choice(('#c98138', '#b86c2e', '#dc9c4e', '#a35a28')); crust = mat('cr' + c, c, .5, vary=.25, scale=40, coat=.2)
                if R.random() < .5: egg(.12, .20, .10, x, .80, z + .09, crust); [egg(.07, .012, .012, x, .74 + j * .07, z + .175, mat('flour', '#f6dfae', .8), Matrix.Rotation(.4, 4, 'Z')) for j in range(3)]
                else: [egg(.055, .25, .05, x - .05 + j * .09, .82, z + .06 + .03 * j, crust) for j in range(2)]
                x += .26
        for xq in (xa, xb): bx(xq - .03, xq + .03, -1.02, -.54, .05, 2.5, steel, .012)
    bx(o0 - .1, o1 + .1, -.52, -.30, 2.52, 2.72, white, .02); bx(o0, o1, -.42, -.38, 2.50, 2.522, warm, 0)

    # ---- left wall: the street at night behind tall windows, then the sliding door
    bx(-1.05, -.86, -1.25, y1, -.42, top, deep, .01)
    wins = [(.55, 3.05), (3.2, 5.7), (5.85, 8.35), (8.5, 11.0)]; door = (11.7, 14.3); lo, hi = .32, 3.05
    segs = [(-.86, wins[0][0]), (3.05, 3.2), (5.7, 5.85), (8.35, 8.5), (11.0, door[0]), (door[1], y1)]
    for p, q in segs: bx(-.86, -.5, p, q, -.42, top, cream, 0)
    for p, q in wins: bx(-.86, -.5, p, q, hi, top, cream, 0); bx(-.86, -.5, p, q, -.42, lo, cream, 0)
    bx(-.86, -.5, door[0], door[1], 2.75, top, cream, 0)
    skyA = mat('skyA', '#5fb1ea', emit=.8); skyB = mat('skyB', '#8fcbf2', emit=.85); skyC = mat('skyC', '#c4e4f6', emit=.85); skyD = mat('skyD', '#8f989e', emit=.5)
    def night(p, q, z0, z1):
        cuts = [(-1, 1.10, skyD), (1.10, 1.75, skyC), (1.75, 2.4, skyB), (2.4, 9, skyA)]
        for za, zb_, m in cuts:
            u, v = max(za, z0), min(zb_, z1)
            if v > u: bx(-.855, -.85, p, q, u, v, m, 0)
    for p, q in wins: night(p, q, lo, hi)
    night(*door, 0, 2.75)
    # hedge, houses, clouds, parked cars
    def flat(P, y, z, x, m): extrude(P, .006, 0, 0, 0, m, edge=0).matrix_world = Item.cur.m @ SIDE(y, z, x)
    q = random.Random(4); y = .3
    while y < 14.3:
        w_ = q.uniform(.9, 1.5); h = q.uniform(.55, .95); c = q.choice(('#e3b18c', '#d98e73', '#efe0c2', '#c9d4da')); m = mat('house' + c, c, emit=.6)
        flat([(-w_ / 2, 0), (w_ / 2, 0), (w_ / 2, h), (-w_ / 2, h)], y + w_ / 2, 1.1, -.848, m); flat([(-w_ / 2 - .06, 0), (w_ / 2 + .06, 0), (w_ / 2 - .2, .28), (-w_ / 2 + .2, .28)], y + w_ / 2, 1.1 + h, -.847, mat('roof', '#8a4a3c', emit=.5))
        for i in (-1, 1): flat([(-.09, 0), (.09, 0), (.09, .22), (-.09, .22)], y + w_ / 2 + i * w_ * .24, 1.1 + h * .45, -.842, mat('pane2', '#5d87a3', emit=.6))
        y += w_ + q.uniform(.1, .5)
    y = .2
    while y < 14.3: g = q.uniform(.22, .36); sector(0, 0, 0, g, 0, pi, 0, .004, mat('hedge%d' % (int(y * 7) % 2), ('#4f9a4a', '#3f8641')[int(y * 7) % 2], emit=.55), 20).matrix_world = Item.cur.m @ SIDE(y, 1.08, -.838); y += .3
    for y, z in ((1.6, 2.75), (4.9, 2.62), (7.2, 2.82), (9.9, 2.6)):
        for a_, b_, g in ((-.32, 0, .13), (0, .04, .2), (.3, 0, .14)): sector(0, 0, 0, g, 0, 2 * pi, 0, .004, mat('cloud', '#ffffff', emit=.9), 24).matrix_world = Item.cur.m @ SIDE(y + a_, z + b_, -.838)
    for i, y in enumerate((1.7, 4.4, 7.1, 9.8)):
        m = mat('car%d' % i, ('#d8332f', '#2f6fc0', '#f2f4f5', '#e8a62c')[i], emit=.7); flat([(-.85, 0), (.85, 0), (.88, .22), (.55, .32), (.30, .56), (-.42, .56), (-.68, .32), (-.88, .28)], y, .62, -.83, m)
        flat([(-.55, .33), (-.06, .33), (-.06, .51), (-.38, .51)], y, .62, -.822, mat('carw', '#2b4456', emit=.4)); flat([(.02, .33), (.43, .33), (.26, .51), (.02, .51)], y, .62, -.822, M['carw'])
        for a_ in (-.5, .52): sector(0, 0, 0, .15, 0, 2 * pi, 0, .006, ink, 24).matrix_world = Item.cur.m @ SIDE(y + a_, .63, -.82); sector(0, 0, 0, .07, 0, 2 * pi, 0, .006, white, 20).matrix_world = Item.cur.m @ SIDE(y + a_, .63, -.812)
    for y in (.5, 3.1, 5.8, 8.45, 11.1): flat([(-.03, 0), (.03, 0), (.03, .5), (-.03, .5)], y, .35, -.845, white)
    # window frames, sills with herbs, a scalloped blind
    for p, q_ in wins:
        for yy in (p, (p + q_) / 2, q_): bx(-.66, -.46, yy - .05, yy + .05, lo, hi, brass, .015)
        for zz in (lo, hi): bx(-.66, -.46, p - .05, q_ + .05, zz - .05, zz + .05, brass, .015)
        add(mesh([(-.55, -(p + .5), lo), (-.55, -(p + .9), lo), (-.55, -(p + 1.7), hi), (-.55, -(p + 1.25), hi)], [(0, 1, 2, 3)]), mat('streak', '#ffffff', emit=.6, trans=.88))
        bx(-.52, -.40, p - .1, q_ + .1, hi + .12, hi + .84, mat('fascia', '#16894a'), .02)
    for y_, t_ in ((1.85, 'FRESH'), (4.45, 'GOOD PRICES'), (7.1, 'EVERY DAY'), (9.75, 'WELCOME')): text(t_, .34, .02, M['letters'], SIDE(y_, hi + .48, -.385))
    for y_, t_, u_ in ((8.0, '2 for 1', 'JUICE'), (10.55, '-20%', 'PASTA')):  # offers stuck on the glass
        bx(-.47, -.455, y_ - .36, y_ + .36, 1.75, 2.75, mat('yel', '#ffd83a', .5), .004); text(t_, .22, .01, mat('redline', '#e23b35'), SIDE(y_, 2.40, -.445)); text(u_, .15, .01, ink, SIDE(y_, 2.02, -.445))
    # sliding door
    d0, d1 = door; dm = (d0 + d1) / 2
    for yy in (d0, d1): bx(-.70, -.42, yy - .09, yy + .09, 0, 2.75, brass, .025)
    bx(-.70, -.38, d0 - .12, d1 + .12, 2.66, 3.06, fas, .035); bx(-.39, -.37, d0 + .0, d1 - .0, 2.70, 2.73, warm, 0); text('IN  &  OUT', .25, .02, M['letters'], SIDE(dm, 2.88, -.36))
    for p, q_ in ((d0 + .08, dm - .28), (dm + .28, d1 - .08)):
        for a_, b_, c_, d_ in ((p, p + .06, .03, 2.66), (q_ - .06, q_, .03, 2.66), (p, q_, .03, .14), (p, q_, 2.56, 2.66)): bx(-.62, -.54, a_, b_, c_, d_, brass, .01)
        add(mesh([(-.58, -p, .1), (-.58, -q_, .1), (-.58, -q_, 2.6), (-.58, -p, 2.6)], [(0, 1, 2, 3)]), mat('pane', '#d9f2f5', .05, trans=.88)); sector(0, 0, 0, .15, 0, 2 * pi, 0, .015, flesh, 32).matrix_world = Item.cur.m @ SIDE((p + q_) / 2, 1.35, -.56)
        sector(0, 0, .15, .19, 0, 2 * pi, 0, .015, white, 32).matrix_world = Item.cur.m @ SIDE((p + q_) / 2, 1.35, -.56)
    # a clock and a basket-of-the-week board
    bx(-.50, -.45, 14.62, 15.38, 1.10, 2.30, white, .02); bx(-.452, -.44, 14.67, 15.33, 1.15, 2.25, fas, 0); text('OPEN', .19, .01, M['letters'], SIDE(15, 1.98, -.43)); text('7 - 22', .2, .01, mat('yel', '#ffd83a', .5), SIDE(15, 1.62, -.43))
    disc(.42, .08, 0, 0, 0, brass, .025, seg=60); Item.cur.objs[-1].matrix_world = SIDE(15, 3.02, -.5); disc(.36, .03, 0, 0, 0, white, .008, seg=60); Item.cur.objs[-1].matrix_world = SIDE(15, 3.02, -.44)
    for i in range(12): t = i * pi / 6; o = box(.025, .07, .012, 0, 0, 0, ink, .002, seg=1); o.matrix_world = Item.cur.m @ SIDE(15, 3.02, -.405) @ Matrix.Rotation(t, 4, 'Z') @ T(0, .29, 0)
    for t, L, w_ in ((-.35, .18, .035), (.95, .27, .024)): o = box(w_, L, .012, 0, 0, 0, flesh if L > .2 else ink, .003, seg=1); o.matrix_world = Item.cur.m @ SIDE(15, 3.02, -.395) @ Matrix.Rotation(t, 4, 'Z') @ T(0, L / 2 - .03, 0)

    # ---- glazed tiles along the foot of both walls, a rail, a cap with hidden light
    def tiles(along, p, q, z1=.92):
        s = .235; k = int((q - p) / s); s = (q - p) / k; rows = 4; hz = z1 / rows
        for i in range(k):
            for j in range(rows):
                m = green if R.random() < .72 else green2; a_, b_ = p + i * s + .006, p + (i + 1) * s - .006
                bx(a_, b_, -.5, -.47, j * hz + .006, (j + 1) * hz - .006, m, .012, seg=2) if along == 'x' else bx(-.5, -.47, a_, b_, j * hz + .006, (j + 1) * hz - .006, m, .012, seg=2)
        bx(p, q, -.5, -.44, z1, z1 + .07, wood, .015) if along == 'x' else bx(-.5, -.44, p, q, z1, z1 + .07, wood, .015)
    tiles('x', -.5, f0 - .02); tiles('x', f1 + .02, o0 - .02); tiles('x', o1 + .02, x1); tiles('y', -.47, door[0] - .1, .28); tiles('y', door[1] + .1, y1)
    bx(f0, f1, -.52, -.45, 0, zb, green, .02)
    for i in range(24): xx = f0 + .2 + i * (f1 - f0 - .4) / 23; bx(xx - .1, xx + .1, -.455, -.445, .07, .10, ink, 0)
    for xx in (f0 - .02, f1 + .02): bx(xx - .07, xx + .07, -.55, -.40, 0, zt + .1, wood, .02)
    for xx in (o0 - .02, o1 + .02): bx(xx - .07, xx + .07, -.55, -.40, 0, 2.62, wood, .02)
    cap = mat('cap', '#5b666d', .4); bx(-1.08, -.40, -1.28, y1 + .04, top, top + .2, cap, .03); bx(-.41, x1 + .04, -1.28, -.40, top, top + .199, cap, .03); bx(-.42, -.40, -.4, y1, top + .03, top + .07, brass, 0); bx(-.4, x1, -.42, -.40, top + .03, top + .07, brass, 0)
    bx(-.5, -.45, -.42, y1 - .06, top - .06, top - .015, warm, 0); bx(-.42, x1 - .06, -.5, -.45, top - .06, top - .015, warm, 0)
    bx(-1.05, -.5, y1 - .001, y1 + .03, -.42, top, cap, .01); bx(x1 - .001, x1 + .03, -1.25, -.5, -.42, top, cap, .01)

    # ---- light: white and even; long strips that shine in the polished floor
    studio(warm='#fff8ee', cool='#eaf2ff', strength=.56)
    for k in range(4): area((3.2 + k * 4, 7.5, 6), (3.2 + k * 4, 7.5, 0), .22, 12, 70, '#ffffff', mirrored=True)
    for k in range(3): area((f0 + (k + .5) * (f1 - f0) / 3, -.42, 1.7), (f0 + (k + .5) * (f1 - f0) / 3, 2.2, 0), 3.2, 1.6, 45, '#dff4ff')
    area((mid, 0, 2.5), (mid, 1.8, 0), 3.6, .6, 45, '#fff0d8')
    area((-.4, 6, 2.6), (4, 6.5, 0), 10, 1.6, 110, '#fff0d6')
