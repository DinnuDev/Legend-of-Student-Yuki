import json,struct,io,sys
from PIL import Image,ImageOps,ImageEnhance
def load(f):
    b=open(f,'rb').read();l=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+l]);o=20+l
    bl=struct.unpack('<I',b[o:o+4])[0];binc=b[o+8:o+8+bl];return j,binc
def save(f,j,views):
    out=bytearray();
    for i,bv in enumerate(j['bufferViews']):
        while len(out)%4:out+=b'\0'
        bv['byteOffset']=len(out);bv['byteLength']=len(views[i]);out+=views[i]
    while len(out)%4:out+=b'\0'
    j['buffers'][0]['byteLength']=len(out)
    js=json.dumps(j,separators=(',',':')).encode()
    while len(js)%4:js+=b' '
    total=12+8+len(js)+8+len(out)
    with open(f,'wb') as fo:
        fo.write(struct.pack('<III',0x46546C67,2,total));fo.write(struct.pack('<II',len(js),0x4E4F534A));fo.write(js);fo.write(struct.pack('<II',len(out),0x004E4942));fo.write(out)
def silver(I,lift=.62,tint=(1,1,1.03)):
    g=ImageOps.grayscale(I.convert('RGB'));g=ImageOps.autocontrast(g,cutoff=1)
    px=g.point(lambda v:int(255*(lift+(1-lift)*v/255)))
    r=px.point(lambda v:min(255,int(v*tint[0])));gg=px.point(lambda v:min(255,int(v*tint[1])));b=px.point(lambda v:min(255,int(v*tint[2])))
    return Image.merge('RGB',(r,gg,b))
def process(src,dst,rules):
    j,binc=load(src)
    views=[binc[bv.get('byteOffset',0):bv.get('byteOffset',0)+bv['byteLength']] for bv in j['bufferViews']]
    for i,im in enumerate(j['images']):
        bvi=im['bufferView'];I=Image.open(io.BytesIO(views[bvi]));I.load()
        name=im.get('name','');act=rules(name,I)
        if act is None:continue
        I2,fmt,size=act
        if size and max(I2.size)>size:I2.thumbnail((size,size),Image.LANCZOS)
        buf=io.BytesIO()
        if fmt=='jpg':I2.convert('RGB').save(buf,'JPEG',quality=86);im['mimeType']='image/jpeg'
        else:I2.save(buf,'PNG',optimize=True);im['mimeType']='image/png'
        views[bvi]=buf.getvalue()
    save(dst,j,views)
def girl(n,I):
    if n=='Thumbnail':return (Image.new('RGBA',(8,8)),'png',None)
    if n in('Hair_00','HairBack_00'):return (silver(I,.6),'jpg',1024)
    if n=='Hair_00_spe':return (I,'jpg',512)
    if n=='EyeIris_00':
        g=ImageOps.grayscale(I.convert('RGB'));g=ImageOps.autocontrast(g)
        c=ImageOps.colorize(g,black=(40,34,40),mid=(150,148,160),white=(255,226,160));return (c,'jpg',1024)
    if n.endswith('_nml'):return (I,'jpg',1024)
    if n=='Body_00':return (I,'jpg',1024)
    return (I,'jpg',1024) if I.mode=='RGB' else None
def master(n,I):
    if n=='thumbnail':return (Image.new('RGBA',(8,8)),'png',None)
    if n in('robo_arm','backpack','nm_backpack_normals','mat_oneside_spec'):return (Image.new('RGB',(4,4),(40,40,40)),'png',None)
    if n=='hair':return (silver(I,.66,(1,1,1)),'jpg',512)
    if n=='wear':
        g=ImageOps.grayscale(I.convert('RGB'));c=ImageOps.colorize(g,black=(8,6,7),mid=(34,28,30),white=(88,80,82));return (c,'jpg',1024)
    if n.startswith('nm_'):return (I,'jpg',1024)
    return (I,'jpg',1024) if I.mode=='RGB' else None
if __name__=="__main__":process(sys.argv[1],sys.argv[2],girl if sys.argv[3]=="girl" else master)
