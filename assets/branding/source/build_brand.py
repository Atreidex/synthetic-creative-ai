"""Procedural vector brand system. Python 3 + numpy + matplotlib + cairosvg.
Set BRAND_DISPLAY_FONT and BRAND_MONO_FONT to local font paths if needed.
No font files are distributed. All wordmarks are outlined in exported SVGs.
"""
from pathlib import Path
import os, math
import numpy as np
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
from matplotlib.path import Path as MPath
import cairosvg

OUT=Path(__file__).parent/'assets'/'branding'; OUT.mkdir(parents=True,exist_ok=True)
BG='#101210'; INK='#F1F0E8'; GREEN='#C5FF42'; MUTED='#A2AAA0'; GRID='#252C25'; LIGHTGREEN='#416300'
DISPLAY=os.getenv('BRAND_DISPLAY_FONT','/usr/share/fonts/opentype/inter/InterDisplay-Black.otf')
MONO=os.getenv('BRAND_MONO_FONT','/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf')

def pathtext(s,x,y,size,color=INK,font=DISPLAY,width=None):
    p=TextPath((0,0),s,size=size,prop=FontProperties(fname=font),usetex=False)
    bb=p.get_extents(); sx=1 if width is None else width/bb.width
    d=[]
    for verts,code in p.iter_segments(curves=True,simplify=False):
        pts=verts.reshape(-1,2); nums=' '.join(f'{v:.2f}' for pt in pts for v in pt)
        d.append({MPath.MOVETO:'M',MPath.LINETO:'L',MPath.CURVE3:'Q',MPath.CURVE4:'C',MPath.CLOSEPOLY:'Z'}[code]+(' '+nums if code!=MPath.CLOSEPOLY else ''))
    return f'<path fill="{color}" transform="translate({x-bb.xmin*sx:.3f} {y:.3f}) scale({sx:.6f} -1)" d="{" ".join(d)}"/>'

def line(x1,y1,x2,y2,stroke=GRID,width=1,opacity=1):
    return f'<path d="M{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f}" stroke="{stroke}" stroke-width="{width}" opacity="{opacity}" fill="none"/>'

def rect(x,y,w,h,fill,stroke=None,sw=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"'+(f' stroke="{stroke}" stroke-width="{sw}"' if stroke else '')+'/>'

def svg(w,h,content,title,desc=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{title}</title><desc>{desc}</desc>{content}</svg>'

def mark(x=0,y=0,s=1,fg=GREEN,base=INK):
    # A slashed, modular S: two open brackets, interrupted by a diagonal.
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M18 12H67L55 26H32V43H18Z M82 88H33L45 74H68V57H82Z" fill="{base}"/><path d="M65 9H83L35 91H17Z" fill="{fg}"/></g>'

def mesh(cx,cy,diameter):
    # Trefoil tube, projected orthographically with depth-faded lattice strokes.
    nu,nv=180,22
    u=np.linspace(0,2*np.pi,nu,endpoint=False)
    v=np.linspace(0,2*np.pi,nv,endpoint=False)
    def curve(t):
        r=1.62+0.58*np.cos(3*t)
        return np.stack([r*np.cos(2*t),r*np.sin(2*t),0.65*np.sin(3*t)],axis=-1)
    c=curve(u); t=curve(u+.0001)-curve(u-.0001); t/=np.linalg.norm(t,axis=1)[:,None]
    n=np.cross(t,np.array([0,0,1.])); n/=np.linalg.norm(n,axis=1)[:,None]; b=np.cross(t,n)
    rad=.43+.085*np.cos(6*u+.5)
    P=c[:,None,:]+rad[:,None,None]*(np.cos(v)[None,:,None]*n[:,None,:]+np.sin(v)[None,:,None]*b[:,None,:])
    def rx(a):return np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]])
    def rz(a):return np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
    def ry(a):return np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]])
    P=P@(rz(.32)@ry(-.24)@rx(.73)).T
    xy=P[:,:,:2]; scale=diameter/max(np.ptp(xy[:,:,0]),np.ptp(xy[:,:,1])); xy=(xy-(xy.reshape(-1,2).min(0)+xy.reshape(-1,2).max(0))/2)*scale+np.array([cx,cy]); z=P[:,:,2]; zmin,zmax=z.min(),z.max()
    faces=[]
    for i in range(nu):
        for j in range(nv):
            idx=[(i,j),((i+1)%nu,j),((i+1)%nu,(j+1)%nv),(i,(j+1)%nv)]
            zz=np.mean([z[a] for a in idx]); pts=[xy[a] for a in idx]
            faces.append((zz,pts,i,j))
    parts=[]
    for zz,pts,i,j in sorted(faces,key=lambda x:x[0]):
        f=(zz-zmin)/(zmax-zmin); # filled quads occlude rear geometry
        rgb=(int(14+17*f),int(20+29*f),int(14+8*f)); fill='#%02x%02x%02x'%rgb
        stroke=GREEN if (i%6==0 or j%5==0) else '#6D9450'
        op=.2+.58*f if stroke==GREEN else .15+.25*f
        coords=' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)
        # draw face with opaque fill, then edge separately
        parts.append(f'<polygon points="{coords}" fill="{fill}" stroke="{stroke}" stroke-width="0.72" stroke-opacity="{op:.2f}" stroke-linejoin="round"/>')
    return ''.join(parts)

def composition(w,h,social=False):
    p=[rect(0,0,w,h,BG)]; m=64 if not social else 54
    # frame and precise registration marks
    p+=[rect(20,20,w-40,h-40,'none','#333B31'),line(m,92,w-m,92),line(m,h-70,w-m,h-70)]
    for x in [20,w-20]:
        for y in [20,h-20]:
            p.append(rect(x-3,y-3,6,6,GREEN))
    p.append(mark(m,38,.43)); p.append(pathtext('SYNTHETIC / CREATIVE AI',m+57,66,17,MUTED,MONO))
    p.append(pathtext('CURATED INDEX  /  OPEN SOURCE',w-m-324,66,15,MUTED,MONO,width=324))
    # type on left, mesh in right hand technical plate
    split=900 if not social else 745
    p.append(line(split,110,split,h-90,'#333B31'))
    x=m; tw=755 if not social else 638
    p.append(pathtext('SYNTHETIC',x,238 if not social else 245,118 if not social else 100,INK,width=tw-95))
    # distinctive slash remains independent of text
    y=238 if not social else 245; sx=x+tw-71
    p.append(f'<path d="M{sx+35} {y-87}h38l-53 88h-38Z" fill="{GREEN}"/>')
    p.append(pathtext('CREATIVE AI',x,350 if not social else 346,118 if not social else 100,INK,width=tw))
    p.append(pathtext('Where artificial intelligence meets',x,405 if not social else 401,23,INK,MONO))
    p.append(pathtext('creative engineering.',x,438 if not social else 434,23,INK,MONO))
    p.append(rect(x,469 if not social else 475,9,9,GREEN)); p.append(pathtext('CODE / WORLDS / SYSTEMS',x+22,478 if not social else 484,16,MUTED,MONO))
    # plotting area
    left=split+22; right=w-m; top=112; bottom=h-94; cx=(left+right)/2; cy=(top+bottom)/2+4; diam=min(right-left-32,bottom-top-24)
    for xx in np.linspace(left,right,12):p.append(line(xx,top,xx,bottom,GRID,0.65))
    for yy in np.linspace(top,bottom,9):p.append(line(left,yy,right,yy,GRID,0.65))
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{diam*.47}" fill="none" stroke="#4B5C43" stroke-width="1" stroke-dasharray="3 7"/>')
    p.append(line(cx,top,cx,bottom,'#4B5C43'));p.append(line(left,cy,right,cy,'#4B5C43'))
    p.append(mesh(cx,cy,diam*.98))
    p.append(rect(left+8,top+9,127,24,BG));p.append(pathtext('FIG. 01 / SCA',left+14,top+26,12,GREEN,MONO))
    p.append(rect(right-166,bottom-25,158,24,BG));p.append(pathtext('PROCEDURAL MESH',right-158,bottom-8,12,MUTED,MONO))
    p.append(pathtext('HUMAN CURATED  /  MODEL AGNOSTIC',m,h-43,15,MUTED,MONO))
    p.append(pathtext('ENGINEERING THE IMAGINED',w-m-260,h-43,15,GREEN,MONO,width=260))
    return svg(w,h,''.join(p),'Synthetic Creative AI','Procedural trefoil mesh and the project tagline.')

def save_svg(name,s): (OUT/name).write_text(s,encoding='utf8')
def save_png(name,s,w,h): cairosvg.svg2png(bytestring=s.encode(),write_to=str(OUT/name),output_width=w,output_height=h)

for name,w,h,social in [('banner',1600,600,False),('social-preview',1280,640,True)]:
    s=composition(w,h,social);save_svg(name+'.svg',s);save_png(name+'.png',s,w,h)
# Transparent wordmarks (type outlined)
def wordmark(dark):
    color=INK if dark else BG; accent=GREEN if dark else LIGHTGREEN
    p=[mark(4,5,1.03,accent,color),pathtext('SYNTHETIC /',126,48,43,color,width=290),pathtext('CREATIVE AI',126,90,43,color,width=290)]
    return svg(432,110,''.join(p),'Synthetic Creative AI wordmark')
save_svg('logo.svg',wordmark(True));save_svg('logo-light.svg',wordmark(False))
# Self-contained icon tile; keeps contrast across any surface.
s=svg(100,100,rect(0,0,100,100,BG)+mark(0,0,1),'Synthetic Creative AI mark','Two opposing brackets divided by a diagonal slash.');save_svg('mark.svg',s)
a=svg(512,512,rect(0,0,512,512,BG)+rect(20,20,472,472,'none','#333B31',2)+mark(80,80,3.52)+rect(20,20,7,7,GREEN)+rect(485,485,7,7,GREEN),'Synthetic Creative AI avatar');save_svg('avatar.svg',a);save_png('avatar.png',a,512,512)
# Minimal editorial divider, transparent and theme neutral.
p=[line(0,12,530,12,'#747C72'),line(670,12,1200,12,'#747C72'),rect(555,11,24,2,'#747C72'),rect(621,11,24,2,'#747C72'),f'<path d="M602 2h7l-11 20h-7Z" fill="{GREEN}"/>']
save_svg('section-divider.svg',svg(1200,24,''.join(p),'Section divider'))
