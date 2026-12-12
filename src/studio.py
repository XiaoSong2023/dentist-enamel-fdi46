"""Blender 5.1 • FDI 46. Run in an independent window, also usable in background mode."""
import bpy, math, sys, os, time, numpy as np
from pathlib import Path
from mathutils import Vector
D=Path(__file__).resolve().parent
SC=bpy.context.scene
SC.unit_settings.system='METRIC'
SC.unit_settings.scale_length=.001
SC.unit_settings.length_unit='MILLIMETERS'
bpy.context.preferences.filepaths.save_version=0
for obj in list(bpy.data.objects):
    bpy.data.objects.remove(obj,do_unlink=True)
coll=bpy.data.collections.new("46  •  右下第一磨牙")
SC.collection.children.link(coll)
SC.name="46 | 右下第一磨牙"
SC.world.color=(0.07,0.095,0.125)
def view(d):
    return Vector(d).to_track_quat('Z','Y')
def layout():
    for screen in bpy.data.screens:
        for a in screen.areas:
            if a.type=='VIEW_3D':
                s=a.spaces.active
                s.overlay.show_overlays=False
                s.shading.type='SOLID'
                s.shading.color_type='VERTEX'
                s.shading.light='STUDIO'
                try:s.shading.studio_light='paint.sl'
                except:pass
                s.shading.show_cavity=True
                s.shading.cavity_type='WORLD'
                s.shading.curvature_valley_factor=1.2
                s.shading.cavity_ridge_factor=.23
                s.shading.cavity_valley_factor=1.05
                s.shading.background_type='VIEWPORT'
                s.shading.background_color=(.038,.052,.072)
                s.region_3d.view_distance=32.8
                s.region_3d.view_perspective='ORTHO'
                s.region_3d.view_rotation=view((.47,1,.62))
                s.region_3d.view_location=(0,0,-2.62)
                s.clip_start=.01
                s.clip_end=500
                s.lens=52
def activate(obj):
    bpy.context.view_layer.objects.active=obj
    obj.select_set(True)
def mesh_object(name,v,f,c):
    m=bpy.data.meshes.new(name)
    m.from_pydata(v,[],f)
    m.update()
    m.polygons.foreach_set('use_smooth',np.ones(len(f),dtype=bool))
    col=m.color_attributes.new(name="Shade",type="BYTE_COLOR",domain="POINT")
    col.data.foreach_set("color_srgb",np.tile(np.array([*c,1],np.float32),len(v)))
    o=bpy.data.objects.new(name,m)
    coll.objects.link(o)
    return o
def rough():
    def loft(name,rings,col):
        v=[]; f=[]; n=64
        for i,(z,x,y,w,h,p) in enumerate(rings):
            for j in range(n):
                t=math.tau*j/n
                k=i*n+j;l=i*n+(j+1)%n
                def power(a):return math.copysign(abs(a)**(2/p),a)
                v.append((x+w*power(math.cos(t)),y+h*power(math.sin(t)),z))
                if i:f.append((k-n,l-n,l,k))
        f.append(tuple(range(n-1,-1,-1)))
        f.append(tuple(range(len(v)-n,len(v))))
        o=mesh_object(name,v,f,col)
        mod=o.modifiers.new('轮廓平滑','SUBSURF'); mod.levels=2
        return o
    warm=(.85,.70,.52)
    crown=loft('01   牙冠轮廓 · 初稿',[(-.3,0,0,4.35,4.38,2.4),(.85,0,0,4.84,4.85,2.6),(2.15,0,-.17,5.17,5.3,2.8),(4,0,-.44,5.5,5.08,2.9),(5.4,0,-.62,5.49,4.61,3.0),(6,0,-.92,4.7,3.75,2.8),(6.1,0,-.9,3.5,2.7,2.6)],(.99,.932,.81))
    loft("02   根干",[(-3.55,0,0,4.15,3.42,2.4),(-2.39,0,0,4.58,4.13,2.6),(.2,0,0,4.48,4.43,2.5)],warm)
    loft('03   近中根',[(-14,-1.96,0,.18,.46,2),(-13.6,-2.48,0,.9,1.39,2),(-11.4,-3.45,0,1.25,2.3,2.05),(-8,-3.64,0,1.54,3.11,2),(-4,-2.85,0,1.99,3.88,2.35),(-1,-2.23,0,2.11,4,2.35)],warm)
    loft('04   远中根',[(-13.1,4.9,0,.19,.3,2),(-12.4,4.75,0,.83,1.12,2),(-9.1,4,0,1.29,2.1,2),(-4,2.68,0,1.89,3.26,2),(-1,2,0,2.23,3.84,2.25)],warm)
    activate(crown)
    SC.name='46  •  01   冠根比例与轮廓'
layout()
def preview(file):
    with np.load(file,allow_pickle=False) as data:
        v,f,c,idx=[data[k] for k in ('v','f','rgb','stage')]
    m=bpy.data.meshes.new('FDI46  •  连续外表面')
    m.vertices.add(len(v))
    m.vertices.foreach_set('co',np.ascontiguousarray(v,'f').ravel())
    m.loops.add(f.size)
    m.loops.foreach_set('vertex_index',np.ascontiguousarray(f,'i').ravel())
    m.polygons.add(len(f))
    m.polygons.foreach_set('loop_start',np.arange(len(f),dtype='i')*f.shape[1])
    m.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
    m.update(calc_edges=True)
    col=m.color_attributes.new(name="Shade",type="BYTE_COLOR",domain="POINT")
    col.data.foreach_set('color_srgb',np.ascontiguousarray(np.column_stack((c/255.,np.ones(len(c)))),'f').ravel())
    m.color_attributes.active_color=col
    for old in list(coll.objects):
        if old.get('FDI46_auto') or old.get('FDI46_study'):
            oldm=old.data
            bpy.data.objects.remove(old,do_unlink=True)
            if not oldm.users: bpy.data.meshes.remove(oldm)
    obj=bpy.data.objects.new("46  •  右下颌第一恒磨牙",m)
    obj['FDI46_auto']=True
    coll.objects.link(obj)
    activate(obj)
    SC.name=str(idx)
    print("UPDATE:",str(idx),len(v),len(f),flush=True)
    for a in bpy.context.screen.areas if bpy.context.screen else []:a.tag_redraw()
    return obj
last=-1
def check():
    global last
    try:
        if (D/'finish.flag').exists():
            path=D.parent/'FDI46.blend'
            if path.exists() and bpy.context.mode=='OBJECT':
                if SC.get("local_46")==True:
                    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=True)
                return None
        file=D/'live.npz'
        if file.exists() and file.stat().st_mtime_ns!=last and bpy.context.mode=='OBJECT' and SC.get("local_46"):
            last=file.stat().st_mtime_ns
            preview(file)
            (D/'status.txt').write_text(SC.name,encoding='utf8')
    except Exception as e:
        (D/'status.txt').write_text(str(e),encoding='utf8')
    return 1.0
if __name__=="__main__":
    SC['local_46']=True
    rough()
    for item in coll.objects:item['FDI46_study']=True
    (D/'status.txt').write_text(SC.name,encoding='utf8')
    bpy.app.timers.register(check,first_interval=1)
