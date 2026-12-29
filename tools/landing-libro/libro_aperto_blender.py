"""Libro aperto in 3D (pip install bpy).
Uso: python libro_aperto_blender.py pagine.png uscita.png [campioni] [scala%] [solo-libro]
pagine.png è pagine.html fotografata a 1280x880, scala 3."""
import bpy, sys, math
pag, out = sys.argv[1], sys.argv[2]
samples = int(sys.argv[3]) if len(sys.argv) > 3 else 64
pct = int(sys.argv[4]) if len(sys.argv) > 4 else 100
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
W, L, A = 6.4, 8.8, .62     # larghezza e altezza della pagina, spessore delle pagine al centro

def mat(name, rough, color):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough
    b.inputs['Base Color'].default_value = color; b.inputs['Specular IOR Level'].default_value = .2
    return m, b
carta, b = mat('carta', .8, (1, 1, 1, 1))
t = carta.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(pag); t.interpolation = 'Cubic'
carta.node_tree.links.new(t.outputs['Color'], b.inputs['Base Color'])
bianca = mat('bianca', .85, (.93, .88, .81, 1))[0]
taglio, tb = mat('taglio', .9, (.86, .79, .70, 1)); n = taglio.node_tree
w = n.nodes.new('ShaderNodeTexWave'); w.bands_direction = 'Z'; w.inputs['Scale'].default_value = 9; w.inputs['Distortion'].default_value = .8
r = n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (.66, .57, .48, 1); r.color_ramp.elements[1].color = (.92, .86, .78, 1)
c = n.nodes.new('ShaderNodeTexCoord'); n.links.new(c.outputs['Object'], w.inputs['Vector']); n.links.new(w.outputs['Fac'], r.inputs['Fac']); n.links.new(r.outputs['Color'], tb.inputs['Base Color'])
cop = mat('copertina', .55, (.071, .012, .016, 1))[0]

def profilo(u, alza=0):
    """Altezza della pagina: sale in fretta dalla piega, poi scende piano verso il bordo."""
    k = min(u / .26, 1); sale = math.sin(k * math.pi / 2) ** .8
    return .10 + A * sale * (1 - .42 * max(0, (u - .16) / .84) ** 1.5) + alza * u ** 3

def pagina(lato, alza, m, quota, dentro=0):
    NU, NV = 90, 2; v = []; f = []; uv = []
    for i in range(NU + 1):
        u = i / NU
        for j in range(NV + 1):
            y = j / NV
            v.append((lato * u * (W - dentro), y * L, profilo(u, alza) + quota)); uv.append((.5 + lato * u / 2, y))
    for i in range(NU):
        for j in range(NV):
            q = [i * (NV + 1) + j, (i + 1) * (NV + 1) + j, (i + 1) * (NV + 1) + j + 1, i * (NV + 1) + j + 1]
            f.append(q if lato > 0 else q[::-1])
    me = bpy.data.meshes.new('p'); me.from_pydata(v, [], f); me.materials.append(m)
    ul = me.uv_layers.new()
    for l in me.loops: ul.data[l.index].uv = uv[l.vertex_index]
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new('p', me); S.collection.objects.link(o)

def blocco(lato):
    NU = 90; v = []; f = []
    for i in range(NU + 1):
        u = i / NU; x = lato * u * W
        for y in (.0, L): v += [(x, y, .06), (x, y, profilo(u) - .004)]
    for i in range(NU):
        a, d = i * 4, (i + 1) * 4
        f += [(a, d, d + 1, a + 1), (a + 2, a + 3, d + 3, d + 2)]
    e = NU * 4; f.append((e, e + 2, e + 3, e + 1))
    me = bpy.data.meshes.new('b'); me.from_pydata(v, [], f); me.materials.append(taglio)
    o = bpy.data.objects.new('b', me); S.collection.objects.link(o)
for lato in (-1, 1): blocco(lato)
pagina(-1, 0, carta, 0); pagina(1, 0, bianca, 0)
pagina(1, .10, bianca, .004); pagina(1, .24, carta, .008)     # due fogli un po' sollevati
def box(x0, x1, y0, y1, z0, z1, m, bev):
    v = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    me = bpy.data.meshes.new('c'); me.from_pydata(v, [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); me.materials.append(m)
    o = bpy.data.objects.new('c', me); S.collection.objects.link(o)
    if bev: q = o.modifiers.new('b', 'BEVEL'); q.width = bev; q.segments = 4
    return o
g = .16
box(-W - g, W + g, -g, L + g, 0, .075, cop, .03)
piano = box(-60, 60, -60, 60, -.2, -.001, mat('piano', .9, (.93, .87, .83, 1))[0], 0); piano.is_shadow_catcher = True

aim = bpy.data.objects.new('aim', None); aim.location = (0, L * .47, .2); S.collection.objects.link(aim)
def area(loc, size, power, color):
    l = bpy.data.lights.new('l', 'AREA'); l.size = size; l.energy = power; l.color = color
    o = bpy.data.objects.new('l', l); o.location = loc; S.collection.objects.link(o)
    q = o.constraints.new('TRACK_TO'); q.target = aim; q.track_axis = 'TRACK_NEGATIVE_Z'; q.up_axis = 'UP_Y'
area((-12, 12, 17), 10, 3000, (1, .965, .93)); area((14, -8, 17), 12, 1900, (1, .95, .93))
world = bpy.data.worlds.new('w'); S.world = world; world.use_nodes = True
world.node_tree.nodes['Background'].inputs[0].default_value = (.95, .88, .87, 1); world.node_tree.nodes['Background'].inputs[1].default_value = .42
cam = bpy.data.cameras.new('c'); cam.lens = 72; cam.sensor_width = 36
co = bpy.data.objects.new('c', cam); S.collection.objects.link(co); S.camera = co
co.location = (0, -12.5, 28.5); q = co.constraints.new('TRACK_TO'); q.target = aim; q.track_axis = 'TRACK_NEGATIVE_Z'; q.up_axis = 'UP_Y'
S.render.engine = 'CYCLES'; S.cycles.samples = samples; S.cycles.use_denoising = True; S.cycles.device = 'CPU'
S.render.film_transparent = True; S.view_settings.view_transform = 'Standard'; S.view_settings.look = 'None'
S.render.resolution_x, S.render.resolution_y, S.render.resolution_percentage = 1600, 1150, pct
piano.hide_render = len(sys.argv) > 5
S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'; S.render.filepath = out
bpy.ops.render.render(write_still=True)
