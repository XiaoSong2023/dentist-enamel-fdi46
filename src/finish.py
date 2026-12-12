import sys,json,struct
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from studio import *
obj=preview(D/'live.npz')
del obj['FDI46_auto']
SC.name="46  •  右下第一磨牙   |   哑光环视"
SC.render.fps=30
SC.frame_start=1;SC.frame_end=1380;SC.sync_mode='FRAME_DROP'
SC.render.resolution_x=1500;SC.render.resolution_y=1500
SC.render.resolution_percentage=100
SC.render.engine='CYCLES';SC.cycles.samples=36
SC.cycles.use_denoising=True
SC.render.image_settings.file_format='PNG'
SC.render.filepath='//frames/46_'
SC.view_settings.view_transform='AgX'
SC.view_settings.look='AgX - Medium High Contrast'
SC.view_settings.exposure=.13
m=obj.data
print('mesh corrected?',m.validate(verbose=True),flush=True)
X=np.load(D/'live.npz')
v=X['v'];f=X['f'];rgb=X['rgb'];n=X['n']
assert len(m.vertices)==len(v) and len(f)==len(m.polygons)
assert len(m.edges)==2*len(f) and len(v)-len(m.edges)+len(f)==2
obj['FDI']='46'
obj['Anatomy']='Right mandibular first permanent molar • external surface'
obj['Orientation']='X+ distal   Y+ buccal   Z+ occlusal'
obj['Units']='mm'
obj['Scope']='Outer surface and three short apical recesses only. No full canal system.'
for i,label in enumerate(['近中颊侧根尖孔 | MB','近中舌侧根尖孔 | ML','远中根尖孔 | D']):
    ptr=X['port'+str(i)]
    assert np.count_nonzero(ptr>.4)>120
    obj.vertex_groups.new(name=label).add(np.flatnonzero(ptr>.08).tolist(),1.,'REPLACE')
    print(label,'lining vertices',np.count_nonzero(ptr>.4))
for name,vals in [('Enamel',X['enamel']),('Fissure',X['stain']),('Occlusion',X['occ'])]:
    att=m.attributes.new(name=name,type='FLOAT',domain='POINT')
    att.data.foreach_set('value',np.ascontiguousarray(vals,'f'))
for name,mask in [('牙冠 | Crown',X['enamel']>.5),('牙根 | Root',X['enamel']<=.5),('近中根 | Mesial',(v[:,0]<0)&(v[:,2]<-3.5)),('远中根 | Distal',(v[:,0]>0)&(v[:,2]<-3.5)),('窝沟 | Fissure',X['stain']>.135)]:
    obj.vertex_groups.new(name=name).add(np.flatnonzero(mask).tolist(),1.,'REPLACE')
mat=bpy.data.materials.new("46   |   哑光漫反射 · 象牙白冠与暖色根")
mat.use_nodes=True;m.materials.append(mat)
nodes=mat.node_tree.nodes;link=mat.node_tree.links.new
bs=nodes.get('Principled BSDF');bs.location=(510,220)
nodes.get('Material Output').location=(870,220)
def attr(n,x,y):
    a=nodes.new('ShaderNodeAttribute');a.attribute_name=n;a.location=(x,y);return a
def ramp(a,name,u,v,x,y):
    r=nodes.new('ShaderNodeMapRange');r.location=(x,y);r.label=name;r.inputs['To Min'].default_value=u;r.inputs['To Max'].default_value=v
    link(a.outputs['Fac'],r.inputs[0]);link(r.outputs[0],bs.inputs[name])
col=attr('Shade',-40,470);link(col.outputs['Color'],bs.inputs['Base Color'])
en=attr('Enamel',-400,60)
# Broad diffuse reflection and a modest subsurface component for lost-light transport.
# The viewport, material preview and final render all have their specular lobes off.
mat.roughness=1.
mat.specular_intensity=0.
bs.inputs['Specular IOR Level'].default_value=0.
bs.inputs['Metallic'].default_value=0.
bs.inputs['Roughness'].default_value=1.
bs.inputs['Coat Weight'].default_value=0.
bs.inputs['Sheen Weight'].default_value=0.
bs.inputs['Transmission Weight'].default_value=0.
if bs.inputs.get('Diffuse Roughness') is not None:bs.inputs['Diffuse Roughness'].default_value=.18
ramp(en,'Subsurface Weight',.038,.085,180,60)
bs.inputs['Subsurface Scale'].default_value=.32
bs.inputs['Subsurface Radius'].default_value=(1.,.72,.47)
SC.display.shading.show_specular_highlight=False
# Always leave the tooth in anatomical coordinates. Only the camera moves.
rig=bpy.data.collections.new("环视相机与柔光箱");SC.collection.children.link(rig)
cam=bpy.data.cameras.new("46 | 正交");cam.type='ORTHO';cam.clip_start=.1;cam.clip_end=160
ob=bpy.data.objects.new("46 | 46 秒环视",cam);rig.objects.link(ob);SC.camera=ob
keys=json.loads((D/'tour.json').read_text(encoding='utf-8-sig'))
for i,(t,y,p,name) in enumerate(keys[:-1]):
    if i==0 or name!=keys[i-1][3]:SC.timeline_markers.new(name,frame=round(t*30)+1)
p=v[::230].astype('d')
for frame in range(1,1382,3):
    time=(frame-1)/30
    for (a,y1,e1,_),(b,y2,e2,_) in zip(keys,keys[1:]):
        if time<=b:break
    u=(time-a)/(b-a);w=u*u*u*(10-15*u+6*u*u)
    yaw=math.radians(y1+(y2-y1)*w);pitch=math.radians(e1+(e2-e1)*w)
    if abs(y2-y1)>50 and e1==e2==0:pitch+=.23*math.sin(math.pi*w)**2
    ob.rotation_euler=(math.pi/2-pitch,0,math.pi-yaw)
    R=np.array(ob.rotation_euler.to_matrix())
    vv=p@R
    lo=vv.min(axis=0);hi=vv.max(axis=0)
    center=(lo+hi)*.5;center[2]=42
    ob.location=R@center
    cam.ortho_scale=max((hi-lo)[:2])*1.20
    ob.keyframe_insert(data_path="location",frame=frame);ob.keyframe_insert(data_path="rotation_euler",frame=frame)
    cam.keyframe_insert(data_path="ortho_scale",frame=frame)
# Orthographic inspection cameras aligned with the apical terminal axes.
def apex_camera(name,centre,normal,size):
    data=bpy.data.cameras.new(name)
    data.type='ORTHO';data.clip_start=.1;data.clip_end=160;data.ortho_scale=size
    o=bpy.data.objects.new(name,data);rig.objects.link(o)
    d=Vector(normal).normalized()
    o.location=Vector(centre)+d*39.
    right=Vector((-1,0,0));right=(right-right.dot(d)*d).normalized()
    up=d.cross(right)
    from mathutils import Matrix
    o.rotation_euler=Matrix((right,up,d)).transposed().to_euler()
    return o
apex_camera('MB-ML',(-2.04,.27,-13.88),(.065,.098,-1),3.35)
apex_camera('D-apex',(5.513,.119,-13.221),(.019,.09,-.99),2.81)
SC.frame_set(1231)
def light(name,position,power,size,size2,color):
    L=bpy.data.lights.new(name,'AREA');L.energy=power;L.specular_factor=0.;L.shape='RECTANGLE';L.size=size;L.size_y=size2;L.color=color
    a=bpy.data.objects.new(name,L);rig.objects.link(a);a.location=position
    a.rotation_euler=(Vector((0,0,-1))-Vector(position)).to_track_quat('-Z','Y').to_euler()
light("左上主光",(-19,19,16),12400,15,12,(1,.96,.89))
light("舌侧轮廓光",(19,-13,10),3050,14,18,(.77,.89,1))
light("颊侧柔光",(17,17,4),2360,12,19,(.88,.94,1))
light("根尖补光",(-4,-14,-13),3260,16,14,(1,.85,.66))
light("根尖孔斜向漫射光",(7,7,-26),2720,16,14,(.92,.963,1))
light("咬合面漫射填光",(2,-3,25),1470,27,24,(1,.95,.89))
SC.world.use_nodes=True
worldnodes=SC.world.node_tree.nodes
bg=worldnodes.get("Background")
bg.inputs[0].default_value=(.092,.131,.173,1);bg.inputs[1].default_value=.53
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            s=area.spaces.active
            s.region_3d.view_perspective='CAMERA';s.region_3d.view_camera_zoom=1.5
            s.camera=ob
            s.shading.studio_light="studio.sl"
            s.shading.cavity_type='WORLD';s.shading.cavity_valley_factor=.48;s.shading.cavity_ridge_factor=.10
            s.shading.show_specular_highlight=False
            s.overlay.show_overlays=False
            s.region_3d.view_distance=31
cam.passepartout_alpha=.58
notes=bpy.data.texts.new("46 · 阅读说明")
notes.write("右下第一恒磨牙 / FDI 46\n空格播放或暂停。小键盘 0 切换环视相机。小键盘 7 观察咬合面。\n1 Blender unit = 1 mm.  +X 远中、+Y 颊侧、+Z 咬合。\n模型含外表面及着色属性，无内部层次。Shade 为色彩，Enamel 为釉质区域权重，Fissure 为沟染权重。\n牙体静止在解剖坐标中，动画只驱动相机。根尖孔采用近中根两孔、远中根一孔的示意形态，仅含开口和内部短段。MB-ML、D-apex 是独立的根尖特写相机。\n")
# Export the actual Blender mesh with delta-encoded coordinates and quad corners.
co=np.empty(v.size,'f');m.vertices.foreach_get('co',co);co=co.reshape(-1,3)
ix=np.empty(f.size,'i');m.loops.foreach_get('vertex_index',ix);ix=ix.reshape(-1,4)
assert np.allclose(co,v) and np.array_equal(ix,f)
def planar(file,array,typ,delta=True):
    a=np.rint(array).astype(np.int32)
    if delta:a=np.diff(a,axis=0,prepend=0)
    file.write(np.ascontiguousarray(a.T,typ).tobytes())
with open(D/'geometry.bin','wb') as out:
    out.write(struct.pack('<II',len(co),len(ix)))
    planar(out,co*2000,'<i2')
    planar(out,n*32766,'<i2')
    planar(out,np.column_stack([rgb,255*X['enamel'],255*X['occ'],255*np.clip(X['stain'],0,1)]),'B')
    planar(out,ix,'<i4')
for scene in bpy.data.scenes:
    scene['Author']='Dentist enamel'
    scene.render.use_stamp_filename=False
    scene.render.stamp_note_text='Dentist enamel'
    for item in scene.objects:
        if item.type=='MESH':item['Artist']='Dentist enamel'
mark=bpy.data.images.load(str(D.parent/'images'/'signature.png'))
mark.name='Dentist enamel  |  Signature'
mark.use_fake_user=True
mark.pack()
mark.filepath='//../images/signature.png'
bpy.ops.wm.save_as_mainfile(filepath=str(D.parent/'FDI46-Matte.blend'),compress=True)
print('SAVED',len(co),len(ix),SC.frame_end,flush=True)
