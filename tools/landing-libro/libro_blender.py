"""Rende il libro in 3D (Blender come modulo Python: pip install bpy).
Uso: python libro_blender.py copertina.png uscita.png [campioni] [scala%] [solo-libro]
La copertina è copertina.html fotografata a 720x930 (dorso 80 + fronte 640), a scala 3."""
import bpy, sys, math
cov, out = sys.argv[1], sys.argv[2]
samples = int(sys.argv[3]) if len(sys.argv) > 3 else 96
pct = int(sys.argv[4]) if len(sys.argv) > 4 else 100
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
W, H, D, T = 6.4, 9.3, .9, .075   # larghezza, altezza, spessore, cartone

def mat(name, rough=.5, color=(1, 1, 1, 1)):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Base Color'].default_value = color
    return m, b

img = bpy.data.images.load(cov)
cover, b = mat('cover', .55)
nt = cover.node_tree
tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = img; tex.interpolation = 'Cubic'
nt.links.new(tex.outputs['Color'], b.inputs['Base Color'])
b.inputs['Specular IOR Level'].default_value = .28
noise = nt.nodes.new('ShaderNodeTexNoise'); noise.inputs['Scale'].default_value = 260; noise.inputs['Detail'].default_value = 3
bump = nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = .06; bump.inputs['Distance'].default_value = .02
co = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(co.outputs['Object'], noise.inputs['Vector'])
nt.links.new(noise.outputs['Fac'], bump.inputs['Height']); nt.links.new(bump.outputs['Normal'], b.inputs['Normal'])

paper, pb = mat('paper', .85, (.86, .79, .70, 1))
pn = paper.node_tree; w = pn.nodes.new('ShaderNodeTexWave'); w.bands_direction = 'Y'; w.inputs['Scale'].default_value = 13; w.inputs['Distortion'].default_value = 1.6; w.inputs['Detail'].default_value = 3
ramp = pn.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].color = (.62, .53, .44, 1); ramp.color_ramp.elements[1].color = (.90, .84, .76, 1)
pc = pn.nodes.new('ShaderNodeTexCoord'); pn.links.new(pc.outputs['Object'], w.inputs['Vector']); pn.links.new(w.outputs['Fac'], ramp.inputs['Fac']); pn.links.new(ramp.outputs['Color'], pb.inputs['Base Color'])

def box(name, x0, x1, y0, y1, z0, z1, m, bevel=.02, uv=None):
    v = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update()
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o); me.materials.append(m)
    if uv:
        lay = me.uv_layers.new()
        for p in me.polygons:
            for li in p.loop_indices: lay.data[li].uv = uv(me.vertices[me.loops[li].vertex_index].co)
    if bevel:
        bv = o.modifiers.new('b', 'BEVEL'); bv.width = bevel; bv.segments = 4; bv.harden_normals = False
        for p in me.polygons: p.use_smooth = True
        wn = o.modifiers.new('w', 'WEIGHTED_NORMAL')
    return o

# Fronte verso -Y. Il dorso sta a x=0. La cerniera è una fessura tra dorso e piatto.
fu = lambda c: ((80 + max(0, min(1, c.x / W)) * 640) / 720, max(0, min(1, c.z / H)))
su = lambda c: ((80 - (c.y / D) * 80) / 720 if True else 0, max(0, min(1, c.z / H)))
hinge = .30
objs = [
    box('fronte', hinge, W, 0, T, 0, H, cover, .03, fu),
    box('cerniera', .0, hinge + .04, .035, T, 0.004, H - .004, cover, .02, fu),
    box('labbro', .0, .17, -.006, T, 0, H, cover, .035, fu),
    box('retro', 0, W, D - T, D, 0, H, cover, .03, fu),
    box('dorso', -.02, T, 0, D, 0, H, cover, .06, su),
    box('pagine', .1, W - .13, T, D - T, .05, H - .05, paper, .01),
]
root = bpy.data.objects.new('libro', None); S.collection.objects.link(root)
for o in objs: o.parent = root
root.rotation_euler = (0, 0, math.radians(20))

plane = box('piano', -60, 60, -60, 60, -.2, 0, mat('piano', .9, (.93, .87, .83, 1))[0], 0); plane.is_shadow_catcher = True

def area(loc, target, size, power, color):
    l = bpy.data.lights.new('l', 'AREA'); l.size = size; l.energy = power; l.color = color
    o = bpy.data.objects.new('l', l); o.location = loc; S.collection.objects.link(o)
    c = o.constraints.new('TRACK_TO'); c.target = target; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
aim = bpy.data.objects.new('aim', None); aim.location = (2.7, .8, 4.75); S.collection.objects.link(aim)
area((-8, -15, 19), aim, 11, 5500, (1, .965, .93))
area((14, -14, 8), aim, 12, 900, (1, .90, .90))
world = bpy.data.worlds.new('w'); S.world = world; world.use_nodes = True
world.node_tree.nodes['Background'].inputs[0].default_value = (.93, .80, .82, 1); world.node_tree.nodes['Background'].inputs[1].default_value = .34

cam = bpy.data.cameras.new('c'); cam.lens = 85; cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 36
co = bpy.data.objects.new('c', cam); S.collection.objects.link(co); S.camera = co
# Camera orizzontale e un po' alta: si vede il taglio delle pagine e le verticali restano dritte.
co.location = (3.0, -30, 15.2); co.rotation_euler = (math.pi / 2, 0, 0)
cam.shift_y = -.84

S.render.engine = 'CYCLES'; S.cycles.samples = samples; S.cycles.use_denoising = True; S.cycles.device = 'CPU'
S.render.film_transparent = True; S.view_settings.view_transform = 'Standard'; S.view_settings.look = 'None'
S.render.resolution_x, S.render.resolution_y, S.render.resolution_percentage = 1100, 1300, pct
plane.hide_render = len(sys.argv) > 5
S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'; S.render.filepath = out
bpy.ops.render.render(write_still=True)
