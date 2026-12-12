import sys,json,struct
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from studio import *

SC.name='46 · 01'
SC.render.fps=30
SC.frame_start=1;SC.frame_end=1380;SC.sync_mode='FRAME_DROP'
SC.render.resolution_x=1400;SC.render.resolution_y=1400
SC.render.resolution_percentage=100
SC.render.engine='CYCLES';SC.cycles.samples=24
SC.cycles.use_denoising=True
SC.render.image_settings.file_format='PNG'
SC.render.filepath='//endo-frames/46_'
SC.view_settings.view_transform='AgX'
SC.view_settings.look='AgX - Medium High Contrast'
SC.view_settings.exposure=.08
fade=json.loads((D/'fade.json').read_text(encoding='utf-8-sig'))
def material(red):
    mat=bpy.data.materials.new('02 · 髓室和根管  |  朱红' if red else '01 · 牙体  |  哑光透视')
    mat.use_nodes=True
    mat.roughness=1.
    mat.specular_intensity=0.
    mat.diffuse_color=(.91,.042,.03,1) if red else (.86,.77,.57,1)
    nodes=mat.node_tree.nodes;link=mat.node_tree.links.new
    bs=nodes.get('Principled BSDF');bs.location=(560,240)
    nodes.get('Material Output').location=(915,240)
    bs.inputs['Specular IOR Level'].default_value=0.
    bs.inputs['Roughness'].default_value=1.
    att=nodes.new('ShaderNodeAttribute');att.attribute_name='Shade';att.location=(-420,420)
    link(att.outputs['Color'],bs.inputs['Base Color'])
    if red:
        link(att.outputs['Color'],bs.inputs['Emission Color'])
        bs.inputs['Emission Strength'].default_value=.105
        contrast=nodes.new("ShaderNodeMixRGB");contrast.blend_type='MULTIPLY'
        contrast.location=(117,360);contrast.inputs[0].default_value=1
        contrast.inputs[2].default_value=(.82,.47,.47,1)
        link(att.outputs['Color'],contrast.inputs[1]);link(contrast.outputs[0],bs.inputs['Base Color'])
    else:
        mat.surface_render_method='BLENDED'
        mat.use_transparency_overlap=False
        mat.use_backface_culling=True
        # A single front-facing shell blend over the opaque lumen. Avoid alpha stacking.
        u=nodes.new('ShaderNodeValue');u.label='牙体不透明度 | 0 隐藏   1 不透明';u.name='Body opacity';u.location=(-440,85);u.width=224
        for t,k in fade:
            u.outputs[0].default_value=k
            u.outputs[0].keyframe_insert('default_value',frame=1+round(t*30))
        def op(kind,a,b,x,y):
            m=nodes.new('ShaderNodeMath');m.operation=kind;m.location=(x,y)
            for i,val in enumerate([a,b]):
                if isinstance(val,(float,int)):m.inputs[i].default_value=val
                else:link(val,m.inputs[i])
            return m.outputs[0]
        lw=nodes.new('ShaderNodeLayerWeight');lw.location=(-460,-110)
        lw.inputs['Blend'].default_value=.5
        rim=op('POWER',lw.outputs['Facing'],2.4,-238,-155)
        strength=op('MULTIPLY_ADD',rim,1.58,-56,-161);strength.node.inputs[2].default_value=1.
        al=op('MULTIPLY',u.outputs[0],strength,130,-70);al.node.use_clamp=True
        # With Cycles, the far surfaces and cavity lining should not obscure the cast.
        geo=nodes.new('ShaderNodeNewGeometry');geo.location=(-436,-368)
        front=op('SUBTRACT',1.,geo.outputs['Backfacing'],-213,-392)
        wall=nodes.new('ShaderNodeAttribute');wall.attribute_name='LumenWall';wall.location=(-230,-620)
        thin=op('MULTIPLY',wall.outputs['Fac'],.98,-48,-500)
        inv=op('SUBTRACT',1.,u.outputs[0],-230,-855)
        fadein=op('MULTIPLY',thin,inv,128,-642)
        side=op('SUBTRACT',front,fadein,136,-365);side.node.use_clamp=True
        link(op('MULTIPLY',al,side,337,-140),bs.inputs['Alpha'])
    return mat
mat=material(False);scarlet=material(True)
groups=[]
for stage,label in [(3,'1-2-1'),(4,'2-1')]:
    group=bpy.data.collections.new('46 · 近中 2-1-2   /   远中 '+label)
    SC.collection.children.link(group);groups.append(group)
    for red in [False,True]:
        path=D/(('core' if red else 'shell')+str(stage)+'.npz')
        obj=preview(path);del obj['FDI46_auto']
        group.objects.link(obj);coll.objects.unlink(obj)
        X=dict(np.load(path))
        v=X['v'];f=X['f'];rgb=X['rgb'];n=X['n']
        m=obj.data
        obj.name=('02  髓室与根管  •  ' if red else '01  牙体与内壁  •  ')+label
        m.name=obj.name
        assert not m.validate() and len(m.edges)==2*len(f)
        obj['FDI']='46'
        obj['Anatomy']='M 2-1-2 / D '+label
        obj['Orientation']='X+ distal   Y+ buccal   Z+ occlusal'
        obj['Units']='mm'
        obj['Scope']='Illustrative anatomy, no patient scan'
        obj.visible_shadow=False
        m.materials.append(scarlet if red else mat)
        if red:
            obj.color=(.97,.018,.02,1)
            areas=[('髓角区',v[:,2]>.85),('髓室',v[:,2]>-1.6),('近中根管', (v[:,2]<-1.6)&(v[:,0]<0)),('远中根管',(v[:,2]<-1.6)&(v[:,0]>0)),('近中根峡部区',(v[:,2]<-5.8)&(v[:,2]>-7.03)&(abs(v[:,1])<1.28)&(v[:,0]<0))]
        else:
            for name,key in [('Enamel','enamel'),('Fissure','stain'),('Occlusion','occ'),('LumenWall','wall')]:
                att=m.attributes.new(name=name,type='FLOAT',domain='POINT')
                att.data.foreach_set('value',np.ascontiguousarray(X[key],'f'))
            areas=[('牙冠',X['enamel']>.5),('牙根',(X['enamel']<=.5)&~X['wall']),('髓腔壁',X['wall']),('近中根',(v[:,0]<0)&(v[:,2]<-3.5)),('远中根',(v[:,0]>0)&(v[:,2]<-3.5)),('窝沟',X['stain']>.135)]
            areas+=[(name,X['port'+str(i)]>.08) for i,name in enumerate(['近中颊侧根尖孔','近中舌侧根尖孔','远中根尖孔'])]
        for name,mask in areas:obj.vertex_groups.new(name=name).add(np.flatnonzero(mask).tolist(),1.,'REPLACE')
        obj.select_set(False)
        xyz=np.empty(v.size,'f');m.vertices.foreach_get('co',xyz)
        ids=np.empty(f.size,'i');m.loops.foreach_get('vertex_index',ids)
        assert np.allclose(xyz,v.ravel()) and np.array_equal(ids,f.ravel())
SC.display.shading.show_specular_highlight=False
v=np.load(D/'shell3.npz')['v']
# Always leave the tooth in anatomical coordinates. Only the camera moves.
rig=bpy.data.collections.new("环视相机与柔光箱");SC.collection.children.link(rig)
cam=bpy.data.cameras.new("46 | 正交");cam.type='ORTHO';cam.clip_start=.1;cam.clip_end=160
ob=bpy.data.objects.new("46 | 46 秒环视",cam);rig.objects.link(ob);SC.camera=ob
keys=json.loads((D/'endo-tour.json').read_text(encoding='utf-8-sig'))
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
    cam.ortho_scale=max((hi-lo)[:2])*1.15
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
SC.frame_set(1)
def light(name,position,power,size,size2,color):
    L=bpy.data.lights.new(name,'AREA');L.use_shadow=False;L.energy=power;L.specular_factor=0.;L.shape='RECTANGLE';L.size=size;L.size_y=size2;L.color=color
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
            s.shading.type='MATERIAL'
            s.shading.use_scene_world=False;s.shading.use_scene_lights=False
            s.shading.studiolight_intensity=1.12
            s.shading.studiolight_background_alpha=0.
            s.shading.cavity_type='WORLD';s.shading.cavity_valley_factor=.48;s.shading.cavity_ridge_factor=.10
            s.shading.show_specular_highlight=False
            s.overlay.show_overlays=False
            s.region_3d.view_distance=31
cam.passepartout_alpha=.58

bpy.data.collections.remove(coll)
SC.name='46  •  A    远中 1-2-1'
SC.cycles.transparent_max_bounces=26
SC.frame_set(1)
alternate=SC.copy()
alternate.use_fake_user=True
alternate.name='46  •  B    远中 2-1'
alternate.collection.children.unlink(groups[0])
SC.collection.children.unlink(groups[1])
for s in [SC,alternate]:
    s.frame_set(1)
    assert len([o for o in s.objects if o.type=='MESH'])==2
notes=bpy.data.texts.new("46 · 根管系统说明")
notes.write("""右下第一恒磨牙  /  FDI 46   ·   外形与髓腔解剖示意
顶部场景菜单切换 A 与 B。近中根均为 2-1-2，远中根 A 为 1-2-1，B 为 2-1。
空格播放或暂停，数字键盘 0 切换环视相机。请使用材质预览，实体视图隐藏透明效果。
牙体材质中 Body opacity 数值节点有动画关键帧。帧 410 左右仅显示红色髓腔，帧 775 显示外形。
模型采用毫米单位，+X 远中、+Y 颊侧、+Z 咬合。红色为髓腔空间的教学铸型。
三处主根尖孔与内壁相通。模型没有使用个体扫描数据，不能用于诊疗或器械规划。""")
def planar(file,array,typ,delta=True):
    a=np.rint(array).astype(np.int32)
    if delta:a=np.diff(a,axis=0,prepend=0)
    file.write(np.ascontiguousarray(a.T,typ).tobytes())

with open(D/'endo.bin','wb') as out:
    for name in ['shell3','core3','core4']:
        X=dict(np.load(D/(name+'.npz')))
        co=X['v'];ix=X['f']
        if name.startswith('shell'):
            # Both casts use identical external anatomy. Do not layer the dark lining over the cast.
            ix=ix[~np.all(X['wall'][ix],axis=1)]
        keep=np.zeros(len(co),bool);keep[ix]=1
        ix=(np.cumsum(keep)-1)[ix]
        out.write(struct.pack('<II',int(keep.sum()),len(ix)))
        planar(out,co[keep]*2000,'<i2')
        planar(out,X['n'][keep]*32766,'<i2')
        planar(out,np.column_stack([X['rgb'],255*X['enamel'],255*X['occ'],255*np.clip(X['stain'],0,1)])[keep],'B')
        if out.tell()%4:out.write(bytes(4-out.tell()%4))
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
bpy.ops.wm.save_as_mainfile(filepath=str(D.parent/'FDI46-Endo.blend'),compress=True)
print('COMPLETE',SC.name,alternate.name,flush=True)
