"""Make a QR code (SVG + optional PNG) with reportlab's encoder, then decode it independently
(format bits, Reed-Solomon check, byte-mode data) to confirm it reads back as the input."""
import sys
from reportlab.graphics.barcode import qrencoder as q
URL,OUT,LABEL=sys.argv[1],sys.argv[2],sys.argv[3]
PNG=sys.argv[4] if len(sys.argv)>4 else None
c=q.QRCode(None,q.QRErrorCorrectLevel.M); c.addData(URL); c.make()
n=c.getModuleCount(); V=c.version
M=[[bool(c.modules[r][k]) for k in range(n)] for r in range(n)]
# Standard tables (ISO 18004) for level M, versions 1-10: (blocks as (count,data)), ecc per block
RS={1:([(1,16)],10),2:([(1,28)],16),3:([(1,44-18)],26-0),4:([(2,32)],18),5:([(2,43)],24),6:([(4,27)],16),
    7:([(4,31)],18),8:([(2,38),(2,39)],22),9:([(3,36),(2,37)],22),10:([(4,43),(1,44)],26)}
RS[3]=([(1,26)],18)
ALIGN={1:[],2:[6,18],3:[6,22],4:[6,26],5:[6,30],6:[6,34],7:[6,22,38],8:[6,24,42],9:[6,26,46],10:[6,28,50]}
REM={1:0,2:7,3:7,4:7,5:7,6:7,7:0,8:0,9:0,10:0}
F=[[False]*n for _ in range(n)]
def box(r0,c0,h,w):
    for r in range(r0,r0+h):
        for k in range(c0,c0+w):
            if 0<=r<n and 0<=k<n: F[r][k]=True
box(0,0,9,9);box(0,n-8,9,8);box(n-8,0,8,9)
for i in range(n): F[6][i]=F[i][6]=True
A=ALIGN[V]
for r in A:
    for k in A:
        if (r==6 and k==6) or (r==6 and k==A[-1]) or (r==A[-1] and k==6): continue
        box(r-2,k-2,5,5)
if V>=7: box(0,n-11,6,3);box(n-11,0,3,6)
MASKS=[lambda i,j:(i+j)%2==0,lambda i,j:i%2==0,lambda i,j:j%3==0,lambda i,j:(i+j)%3==0,
 lambda i,j:(i//2+j//3)%2==0,lambda i,j:(i*j)%2+(i*j)%3==0,lambda i,j:((i*j)%2+(i*j)%3)%2==0,lambda i,j:((i+j)%2+(i*j)%3)%2==0]
EXP=[0]*512;LOG=[0]*256;x=1
for i in range(255):
    EXP[i]=x;LOG[x]=i;x<<=1
    if x&256:x^=0x11d
for i in range(255,512):EXP[i]=EXP[i-255]
mul=lambda a,b:0 if a==0 or b==0 else EXP[LOG[a]+LOG[b]]
def syn_ok(cw,ne):
    for i in range(ne):
        s=0
        for v in cw: s=mul(s,EXP[i])^v
        if s: return False
    return True
def read(mk):
    bits=[];up=True;col=n-1
    while col>0:
        if col==6: col-=1
        for r in (range(n-1,-1,-1) if up else range(n)):
            for k in (col,col-1):
                if not F[r][k]: bits.append(int(M[r][k]^MASKS[mk](r,k)))
        up=not up;col-=2
    return bits
# format bits
fmtpos=[(0,8),(1,8),(2,8),(3,8),(4,8),(5,8),(7,8),(8,8),(8,7),(8,5),(8,4),(8,3),(8,2),(8,1),(8,0)]
got=int(''.join(str(int(M[r][k])) for r,k in fmtpos)[::-1],2)^0x5412
mk=(got>>10)&7; assert (got>>13)==0, 'not level M'
groups,ne=RS[V]; blocks=[]
for cnt,nd in groups: blocks+= [nd]*cnt
bits=read(mk); total=sum(nd+ne for nd in blocks)
assert len(bits)==total*8+REM[V], (len(bits),total)
cw=[int(''.join(map(str,bits[i:i+8])),2) for i in range(0,total*8,8)]
B=[[] for _ in blocks];p=0
for i in range(max(blocks)):
    for b,nd in enumerate(blocks):
        if i<nd: B[b].append(cw[p]);p+=1
for i in range(ne):
    for b in range(len(blocks)): B[b].append(cw[p]);p+=1
assert all(syn_ok(bl,ne) for bl in B),'error correction check failed'
data=[v for b,bl in enumerate(B) for v in bl[:blocks[b]]]
bs=''.join(f'{v:08b}' for v in data); assert bs[:4]=='0100'
cl=8 if V<10 else 16; cnt=int(bs[4:4+cl],2)
txt=bytes(int(bs[4+cl+8*i:12+cl+8*i],2) for i in range(cnt)).decode()
print(f'version {V}, mask {mk}, decodes to: {txt}', 'MATCH' if txt==URL else 'MISMATCH'); assert txt==URL
quiet=4;W=n+2*quiet
paths=''.join(f'M{k+quiet} {r+quiet}h1v1h-1z' for r in range(n) for k in range(n) if M[r][k])
open(OUT,'w').write(f'<svg class="qr" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {W}" shape-rendering="crispEdges" role="img" aria-label="{LABEL}"><rect width="{W}" height="{W}" fill="#fff"/><path fill="#0b1b2e" d="{paths}"/></svg>')
if PNG:
    from PIL import Image
    s=24; im=Image.new('RGB',(W*s,W*s),'white'); px=im.load()
    for r in range(n):
        for k in range(n):
            if M[r][k]:
                for y in range((r+quiet)*s,(r+quiet+1)*s):
                    for x in range((k+quiet)*s,(k+quiet+1)*s): px[x,y]=(11,27,46)
    im.save(PNG); print('png',im.size)
