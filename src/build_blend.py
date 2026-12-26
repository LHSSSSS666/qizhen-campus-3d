"""在 Blender 后台组装场景，嵌入贴图并保存到 build 目录。"""
import os,sys,bpy,numpy as np,math
from pathlib import Path
from mathutils import Vector
base=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,base)
from views import *
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.name='南宫启臻中学 | 审慎'
sc.render.engine='CYCLES'
sc.cycles.samples=12
sc.cycles.use_denoising=True
sc.render.fps=24
sc.render.resolution_x=1920
sc.render.resolution_y=1080
sc.render.resolution_percentage=100
sc.frame_start=1
sc.frame_end=round((end-10)*24)
sc.world=bpy.data.worlds.new('傍晚天光')
sc.world.use_nodes=True
world=sc.world.node_tree
sky=world.nodes.new('ShaderNodeTexSky')
sky.sun_elevation=.32
sky.sun_rotation=3.62
world.links.new(sky.outputs[0],world.nodes.get('Background').inputs['Color'])
world.nodes.get('Background').inputs['Strength'].default_value=.035
BUILD = Path(base).parent / 'build'
with np.load(BUILD / 'geometry.npz', allow_pickle=False) as data:
    groups = {key: data[key] for key in data.files if key != '_lights'}
    lights = data['_lights'].tolist()
img=bpy.data.images.load(str(BUILD / 'atlas.png'))
img.pack()
img.filepath='//启臻_标识与树冠.png'
def linear(c):return np.where(c>.04045,((c+.055)/1.055)**2.4,c/12.92)
mats=[]
for k,name in enumerate(['石材与墙面','红砖','玻璃','广场地砖','绿地','沥青','金属','暖光','池水','铭牌','树叶','校名与车票','周边','旗帜','锦鲤']):
    mat=bpy.data.materials.new(name)
    mats.append(mat)
    mat.use_nodes=True
    mat.diffuse_color=(*({1:(.57,.14,.08),2:(.18,.25,.34),4:(.14,.27,.09),10:(.14,.28,.06)}.get(k,(.66,.59,.51))),1.)
    nodes=mat.node_tree.nodes
    link=mat.node_tree.links.new
    shader=nodes.get('Principled BSDF')
    shader.location=(260,200)
    nodes.get('Material Output').location=(600,200)
    attr=nodes.new('ShaderNodeVertexColor')
    attr.layer_name='颜色'
    attr.location=(-550,260)
    col=attr.outputs['Color']
    shader.inputs['Roughness'].default_value=.23 if k in (2,6,8) else .77
    if k in (2,6,8):shader.inputs['Metallic'].default_value=.4
    if k in (9,10,11,13):
        tex=nodes.new('ShaderNodeTexImage')
        tex.image=img
        tex.location=(-590,-10)
        mix=nodes.new('ShaderNodeMixRGB')
        mix.location=(-130,210)
        mix.blend_type='MULTIPLY'
        mix.inputs[0].default_value=1.
        link(tex.outputs[0],mix.inputs[1])
        link(col,mix.inputs[2])
        col=mix.outputs[0]
        link(tex.outputs['Alpha'],shader.inputs['Alpha'])
    link(col,shader.inputs['Base Color'])
    if k in (7,11,10,13):
        link(col,shader.inputs['Emission Color'])
        shader.inputs['Emission Strength'].default_value={7:2.8,11:.55,13:.34,10:.18}[k]
    if k==1:
        geo=nodes.new('ShaderNodeNewGeometry')
        geo.location=(-960,-220)
        sep=nodes.new('ShaderNodeSeparateXYZ')
        sep.location=(-780,-250)
        comb=nodes.new('ShaderNodeCombineXYZ')
        comb.location=(-548,-240)
        link(geo.outputs['Position'],sep.inputs[0])
        add=nodes.new('ShaderNodeMath')
        add.operation='ADD'
        add.location=(-585,-460)
        link(sep.outputs[0],add.inputs[0])
        link(sep.outputs[1],add.inputs[1])
        link(add.outputs[0],comb.inputs[0])
        link(sep.outputs[2],comb.inputs[1])
        tex=nodes.new('ShaderNodeTexBrick')
        tex.location=(-345,-220)
        tex.inputs['Scale'].default_value=1.6
        tex.inputs['Mortar Size'].default_value=.009
        link(comb.outputs[0],tex.inputs['Vector'])
        bump=nodes.new('ShaderNodeBump')
        bump.location=(30,-195)
        bump.inputs['Strength'].default_value=.32
        bump.inputs['Distance'].default_value=.021
        link(tex.outputs['Fac'],bump.inputs['Height'])
        link(bump.outputs[0],shader.inputs['Normal'])
def collection(s):
    g=bpy.data.collections.new(s)
    sc.collection.children.link(g)
    return g
structures=collection('校园建筑')
outdoors=collection('校园场地和绿化')
surround=collection('校外示意')
rig=collection('拍摄与光照')
for name,arr in groups.items():
    me=bpy.data.meshes.new(name)
    obj=bpy.data.objects.new(name,me)
    target=surround if name.startswith('周边') else outdoors if name.startswith(('路灯','校园','绿化','西操场','广场')) else structures
    target.objects.link(obj)
    pos=arr[:,:,:3].reshape(-1,3)
    kinds=arr[:,0,9].astype(int)
    coords,idx=np.unique(pos,axis=0,return_inverse=True)
    idx=idx.reshape(-1,4)
    tris=idx[:,2]==idx[:,3]
    faces=[list(v[:3]) if tri else list(v) for v,tri in zip(idx.tolist(),tris)]
    me.from_pydata(coords.tolist(),[],faces)
    if len(me.polygons)!=len(kinds):raise ValueError(name)
    for mat in mats:me.materials.append(mat)
    me.polygons.foreach_set('material_index',kinds.astype('i'))
    keep=np.ones((len(arr),4),bool)
    keep[:,3]=~tris
    colors=linear(arr[:,:,6:9][keep])
    colors=np.column_stack((colors,np.ones(len(colors)))).astype('f')
    layer=me.color_attributes.new(name='颜色',type='FLOAT_COLOR',domain='CORNER')
    layer.data.foreach_set('color',colors.reshape(-1))
    uv=arr[:,:,10:12][keep].copy()
    uv[:,1]=1-uv[:,1]
    layer=me.uv_layers.new(name='UV')
    layer.data.foreach_set('uv',uv.reshape(-1))
    me.update()
    obj['建模依据']='航拍、校园实拍与卫星图估算'
sun=bpy.data.lights.new('夕阳','SUN')
sun.energy=1.95
sun.angle=.10
sun.color=(1,.79,.6)
obj=bpy.data.objects.new('夕阳',sun)
rig.objects.link(obj)
obj.location=(-190,-80,160)
obj.rotation_euler=Vector((1,.58,-.72)).to_track_quat('-Z','Y').to_euler()
cam=bpy.data.cameras.new('校园漫游')
cam.sensor_fit='VERTICAL'
cam.sensor_height=24
cam.clip_end=2500
obj=bpy.data.objects.new('校园漫游',cam)
rig.objects.link(obj)
sc.camera=obj
for i in range(sc.frame_end):
    t=i/24+10
    eye,aim,fov=camera(t)
    obj.location=eye
    obj.rotation_euler=(Vector(aim)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
    cam.lens=12/math.tan(math.radians(fov/2))
    obj.keyframe_insert('location',frame=i+1)
    obj.keyframe_insert('rotation_euler',frame=i+1)
    cam.keyframe_insert('lens',frame=i+1)
for shot,label in zip(shots,['全校鸟瞰','广场中轴','南门铁栅栏','钟塔校门','G2024 高考车票','鱼池锦鲤','诚意楼','东侧楼群','林荫道','北侧楼群','闻香厅','蓝顶餐厅','乒乓球区','操场看台','跑道','晚霞','回到启臻']):
    sc.timeline_markers.new(label,frame=1+int((shot[0]-10)*24))
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        space=area.spaces.active
        space.clip_end=3500
        space.overlay.show_overlays=False
        space.shading.color_type='VERTEX'
        space.shading.type='MATERIAL'
        space.shading.light='STUDIO'
        space.region_3d.view_distance=310
        space.region_3d.view_location=(-50,122,6)
        space.region_3d.view_perspective='CAMERA'
sc.frame_set(150)
sc['影片作者']='审慎'
sc['说明']='按校园影像估测的外景模型，非测绘。相机从成片第 10 秒开始，片头、天空、灯光和后期以成片为准。'
sc.render.image_settings.file_format='PNG'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(BUILD / '南宫启臻中学-校园模型-2024版.blend'), compress=True)
