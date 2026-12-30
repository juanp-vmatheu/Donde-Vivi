"""Genera los dibujos del sitio (img/tienda.svg, img/estante-*.svg, img/croquis.svg).
Uso: pip install fonttools brotli && python3 herramientas/dibujos.py
Las marcas de los empaques son las que Juan Pablo confirmó que venden. Van con la letra de la página, no con su logo."""
from pathlib import Path
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
IMG = Path(__file__).resolve().parent.parent / "img"
N,N2,A,A2,R,R2,V,V2,K,W,G,G2 = "#f5a20a","#d98a00","#fbd106","#dcb400","#d6221a","#a81610","#99cc33","#76a61c","#111","#fff","#efefef","#dcdcdc"
CAFE,CAFE2,VID,VID2,AMB = "#6b3513","#4d240b","#2f6b2f","#214f22","#c9660a"

def r(x,y,w,h,f,rx=0): return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{f}"'+(f' rx="{rx:g}"' if rx else '')+'/>'
def p(d,f): return f'<path d="{d}" fill="{f}"/>'
def l(d,c,w,x=""): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{x}/>'
def c(x,y,q,f): return f'<circle cx="{x:g}" cy="{y:g}" r="{q:g}" fill="{f}"/>'

# Cada artículo se apoya en y=0 y crece hacia arriba. Devuelve (ancho, svg).
def lata(c1,c2,h=74,w=54):
    return w, r(0,-h,w,h,c1,5)+r(w*.72,-h+4,w*.28,h-8,c2)+r(0,-h*.7,w,h*.4,W)+c(w/2,-h/2,h*.12,c1)+r(-1,-h-3,w+2,8,G2,3)+r(-1,-6,w+2,7,G2,3)
def saco(c1,c2,w=84,h=112):
    return w, p(f"M4 0Q-4 {-h*.5:g} 6 {-h+14}L2 {-h}H{w-2}L{w-6} {-h+14}Q{w+4} {-h*.5:g} {w-4} 0Z",W)+p(f"M{w*.74:g} 0Q{w*.84:g} {-h*.5:g} {w*.74:g} {-h}H{w-2}L{w-6} {-h+14}Q{w+4} {-h*.5:g} {w-4} 0Z",G2)+p(f"M1 {-h*.66:g}H{w-1}V{-h*.22:g}H1Z",c1)+p(f"M{w*.77:g} {-h*.66:g}H{w-1}V{-h*.22:g}H{w*.77:g}Z",c2)+l(f"M8 {-h+12}H{w-8}",c1,4)
def espiga(c1,c2):
    w,s=saco(c1,c2); return w, s+l("M36-32V-66",W,4)+"".join(l(f"M36{-38-i*10}l-9-7M36{-38-i*10}l9-7",W,5) for i in range(3))
def bolsa(c1,c2,w=78,h=100):
    z="".join(f"L{w*i/8:g} {-h-(5 if i%2 else 0)}" for i in range(9)); b="".join(f"L{w-w*i/8:g} {5 if i%2 else 0}" for i in range(9))
    return w, '<g transform="translate(0 -5)">'+p(f"M0 {-h}{z}L{w-5} {-h+16}Q{w+5} {-h/2:g} {w-5} -12L{w} 0{b}L5 -12Q-5 {-h/2:g} 5 {-h+16}Z",c1)+p(f"M{w*.72:g} {-h+16}H{w-5}Q{w+5} {-h/2:g} {w-5} -12H{w*.72:g}Q{w*.85:g} {-h/2:g} {w*.72:g} {-h+16}Z",c2)+f'<ellipse cx="{w*.46:g}" cy="{-h*.5:g}" rx="{w*.34:g}" ry="{h*.2:g}" fill="{W}"/>'+l(f"M{w*.28:g} {-h*.47:g}q{w*.18:g} {-h*.13:g} {w*.36:g} 0",N,7)+'</g>'
def frasco(c1,c2,tapa,h=78,w=58):
    return w, r(0,-h+12,w,h-12,G,10)+r(4,-h+26,w-8,h-30,c1,7)+r(w*.72,-h+26,w*.28-4,h-30,c2,5)+r(4,-h,w-8,16,tapa,4)+r(8,-h*.5,w-22,h*.26,W,3)
def botella(c1,c2,et,h=136,w=42):
    k=w*.17
    return w, p(f"M0-4Q0 0 4 0H{w-4}Q{w} 0 {w}-4V{-h*.54:g}Q{w} {-h*.66:g} {w/2+k:g} {-h*.74:g}V{-h}H{w/2-k:g}V{-h*.74:g}Q0 {-h*.66:g} 0 {-h*.54:g}Z",c1)+p(f"M{w*.72:g} 0H{w-4}Q{w} 0 {w}-4V{-h*.54:g}Q{w} {-h*.62:g} {w*.72:g} {-h*.68:g}Z",c2)+r(0,-h*.48,w,h*.28,W)+r(0,-h*.42,w,h*.16,et)+r(w/2-k-2,-h-5,2*k+4,12,et,2)
def ron(h=128,w=58):
    return w, r(0,-h*.7,w,h*.7,AMB,7)+r(w*.74,-h*.7+5,w*.26,h*.7-10,"#a34f05")+r(w/2-9,-h*.86,18,h*.2,AMB)+r(w/2-12,-h,24,20,K,3)+r(7,-h*.55,w-14,h*.38,A)+r(13,-h*.46,w-26,6,R)+r(13,-h*.36,w-26,6,K)
def aceite(h=122,w=52):
    return w, p(f"M0-5Q0 0 5 0H{w-5}Q{w} 0 {w}-5V{-h*.6:g}Q{w} {-h*.76:g} {w*.66:g} {-h*.84:g}V{-h*.9:g}H{w*.34:g}V{-h*.84:g}Q0 {-h*.76:g} 0 {-h*.6:g}Z",A)+p(f"M{w*.74:g} 0H{w-5}Q{w} 0 {w}-5V{-h*.6:g}Q{w} {-h*.7:g} {w*.74:g} {-h*.78:g}Z",A2)+r(w*.28,-h,w*.44,15,V2,3)+r(5,-h*.5,w-10,h*.3,V)+c(w/2,-h*.35,8,W)
def caja(c1,c2,w=66,h=98):
    return w, r(0,-h,w,h,c1)+r(w*.8,-h,w*.2,h,c2)+r(8,-h+12,w*.8-16,20,W)+c(w*.4,-h*.36,w*.23,W)+c(w*.4,-h*.36,w*.12,c2)
def huevos(w=104):
    return w, "".join(p(f"M{8+i*24}-30q0-30 11-30t11 30Z",["#f3d9b8","#fff","#f3d9b8","#e9c79c"][i]) for i in range(4))+p(f"M0-34H{w}L{w-8} 0H8Z",G2)+"".join(p(f"M{14+i*24}-34h12l-6 22Z","#c4c4c4") for i in range(4))
def cupcake(c1=R,c2=R2):
    return 62, p("M8-38H54L47 0H15Z",c1)+"".join(p(f"M{17+i*10}-38h5l{(1.5-i)*1.2:g} 38h-4Z",c2) for i in range(4))+p("M4-38Q0-54 14-56Q14-70 28-70Q31-82 37-82Q38-72 48-68Q52-60 48-56Q62-54 58-38Z","#fff3d6")+l("M14-48l5-4M30-60l5 3M42-48l6-2M27-46l5 2",N,4)+c(35,-84,7,A)
def batidor():
    return r(18,-62,11,62,K,5)+l("M23-62Q-8-108 23-134Q54-108 23-62Q8-108 23-134Q38-108 23-62","#e8e8e8",4)
def utensilios():
    return 84, f'<g transform="translate(6 -44) rotate(-8 23 0) scale(.72)">{batidor()}</g><g transform="translate(56 -44) rotate(10)">'+r(0,-44,9,44,"#c98a4b",4)+'<ellipse cx="4.5" cy="-54" rx="12" ry="17" fill="#c98a4b"/></g>'+r(4,-62,76,62,V,8)+r(62,-62,18,62,V2,8)+r(4,-44,76,12,W)
def manga():
    return 58, p("M4-104H54L36-22H22Z",G)+p("M42-104H54L36-22H31Z",G2)+p("M22-22H36L31 0H27Z","#8a8a8a")+p("M8-86H50L39-34H19Z",N)+r(0,-110,58,12,V2,5)
def chispas(tapa=R):
    s="".join(l(f"M{10+(i*13)%28}{-12-(i*17)%46}l{4 if i%2 else -3} 5",[R,V2,N,K][i%4],4) for i in range(10))
    return 46, r(0,-66,46,66,G,7)+s+r(38,-60,8,54,G2)+r(3,-84,40,22,tapa,5)
def rodillo():
    return 150, r(0,-23,150,10,V2,5)+r(24,-36,102,36,"#d99a5b",7)+r(24,-13,102,13,"#bb7d40",6)
def paletas():
    q=[(16,-92,V2),(48,-112,A),(80,-92,V)]
    s="".join(l(f"M{48+(x-48)*.45:g}-46L{x} {y+16}",G2,5)+c(x,y,16,f)+l(f"M{x-7} {y}a7 7 0 1 1 7 7",W,4) for x,y,f in q)
    return 96, s+r(14,-56,68,56,K,9)+r(14,-38,68,18,N)
def dulcero():
    b="".join(c(17+(i%3)*18+(9 if i//3%2 else 0),-14-(i//3)*17,8,[N,A,V,"#fff","#e0523f"][(i*2+i//3)%5]) for i in range(12))
    return 86, r(0,-86,86,86,"#dfe7ea",14)+b+r(8,-100,70,16,K,6)+c(43,-105,7,K)
def barra(f,f2):
    return 96, r(0,-32,96,32,f,3)+r(0,-32,12,32,f2)+r(84,-32,12,32,f2)+r(24,-22,48,12,W,3)
def apilar(*it):
    w=max(q for (q,_),_ in it);y=0;s=""
    for (q,g),h in it: s+=f'<g transform="translate({(w-q)/2:g} {-y})">{g}</g>';y+=h
    return w,s
# Las letras van como trazos, porque una imagen SVG no puede usar la fuente de la página.
RUBIK = instantiateVariableFont(TTFont(IMG.parent/"fuentes"/"rubik.woff2"),{"wght":800})
GLIFOS, MAPA = RUBIK.getGlyphSet(), RUBIK.getBestCmap()
def letras(s,x,y,ancho,alto,f):
    """Texto centrado en x, con base en y, reducido si no cabe en ancho."""
    n=[MAPA[ord(k)] for k in s]; total=sum(GLIFOS[g].width for g in n); e=min(alto,ancho/total*RUBIK["head"].unitsPerEm)/RUBIK["head"].unitsPerEm
    pluma=SVGPathPen(GLIFOS,ntos=lambda v:f"{v:.1f}".rstrip("0").rstrip(".")); px=x-total*e/2
    for g in n: GLIFOS[g].draw(TransformPen(pluma,(e,0,0,-e,px,y))); px+=GLIFOS[g].width*e
    return p(pluma.getCommands(),f)
def rotulos(textos,x,y,ancho,alto,f=K):
    """Uno o dos renglones centrados alrededor de y."""
    d=alto*.92; y0=y+alto*.34-d*(len(textos)-1)/2
    return "".join(letras(t,x,y0+i*d,ancho,alto,f) for i,t in enumerate(textos))
def grano(textos,c1,c2,granos,w=100,h=124):
    """Bolsa con ventana por donde se ven los granos, en filas que no se tocan."""
    q="".join(f'<ellipse cx="{15.5+(i%5)*14+(5 if i//5%2 else 0)}" cy="{-13-(i//5)*11}" rx="5.4" ry="3.8" fill="{granos[i%len(granos)]}"/>' for i in range(15))
    return w, p(f"M4 0Q-3 {-h/2} 5 {-h+13}L1 {-h}H{w-1}L{w-5} {-h+13}Q{w+3} {-h/2} {w-4} 0Z",c1)+p(f"M{w-12} 0Q{w-6} {-h/2} {w-12} {-h}H{w-1}L{w-5} {-h+13}Q{w+3} {-h/2} {w-4} 0Z",c2)+r(8,-44,w-24,38,W,6)+q+rotulos(textos,46,-78,72,24)
def cafe(textos,w=90,h=122):
    return w, r(0,-h+14,w,h-14,CAFE,4)+r(w-10,-h+14,10,h-14,CAFE2)+p(f"M0 {-h+16}L8 {-h}H{w-8}L{w} {-h+16}Z",CAFE2)+r(0,-94,w,52,A)+rotulos(textos,w/2,-68,w-14,23)+f'<ellipse cx="{w/2}" cy="-21" rx="10" ry="13" fill="#c98a4b" transform="rotate(25 {w/2} -21)"/>'+l(f"M{w/2+4} -31Q{w/2-6} -21 {w/2-4} -11",CAFE2,3)
def leche(texto,w=70,h=124):
    return w, r(0,-h+30,w,h-30,W)+r(w-15,-h+30,15,h-30,G2)+p(f"M0 {-h+31}L12 {-h+8}H{w-12}L{w} {-h+31}Z",G)+r(10,-h,w-20,10,V2)+p(f"M0 0V-44Q{w*.25:g}-56 {w*.5:g}-44T{w}-44V0Z",V)+letras(texto,w*.45,-60,w*.78,25,K)
def churros(texto,c1,c2,tajadas=False,w=100,h=112):
    _,base=bolsa(c1,c2,w,h); base=base[:base.index("<ellipse")]
    fig="".join(f'<ellipse cx="{x}" cy="-23" rx="9" ry="5.5" fill="{A}" transform="rotate(-20 {x} -23)"/>' if tajadas else p(f"M{x-9} -15l9-16l9 16Z",A) for x in (24,48,72))
    return w, base+r(1,-80,w-2,36,W)+letras(texto,w/2,-54,w-18,26,K)+fig+'</g>'
def semitas(texto,w=112):
    """Pan redondo con cubierta de azúcar marcada en cuadros, en una bandeja."""
    def semita(x,y): return p(f"M{x-24} {y}Q{x-27} {y-17} {x-20} {y-20}H{x+20}Q{x+27} {y-17} {x+24} {y}Z","#c47a2c")+p(f"M{x-23} {y-13}Q{x-22} {y-34} {x} {y-34}T{x+23} {y-13}Q{x+12} {y-9} {x} {y-13}T{x-23} {y-13}Z","#ffe9b8")+l(f"M{x-12} {y-28}L{x+4} {y-15}M{x} {y-31}L{x+15} {y-18}M{x+12} {y-28}L{x-4} {y-15}M{x} {y-31}L{x-15} {y-18}","#d99a3f",2)
    return w, semita(29,-36)+semita(83,-36)+semita(56,-71)+p(f"M0 -35H{w}L{w-6} 0H6Z","#8a5a2b")+r(0,-37,w,6,"#a9713a",2)+letras(texto,w/2,-9,w-28,22,W)
def vino(c1,c2,capa,texto="Vino",h=134,w=44):
    return w, p(f"M0-4Q0 0 4 0H{w-4}Q{w} 0 {w}-4V-80Q{w}-92 {w/2+8}-98V{-h}H{w/2-8}V-98Q0-92 0-80Z",c1)+p(f"M{w-11} 0H{w-4}Q{w} 0 {w}-4V-80Q{w}-88 {w-11}-93Z",c2)+r(w/2-9,-h-2,18,30,capa,2)+r(0,-70,w,40,"#fff3d6")+letras(texto,w/2,-45,w*.86,20,K)
def copa(vinoc,w=50):
    return w, r(8,-5,34,5,G2,2)+r(22.5,-44,5,42,G2)+p("M6-92H44Q50-44 25-42Q0-44 6-92Z",G)+p("M5-72H45Q45-46 25-46Q5-46 5-72Z",vinoc)
def cerveza(texto):
    s="".join(f'<g transform="translate({i*38} 0)">{botella(CAFE,CAFE2,A,118,36)[1]}</g>' for i in range(3)); return 114, s+r(-4,-54,122,54,A,3)+r(-4,-54,122,8,A2)+letras(texto,57,-19,108,28,K)
def plata(textos,h=128,w=62):
    return w, r(0,-h*.72,w,h*.72,"#e3eef0",7)+r(w-9,-h*.72+4,9,h*.72-8,"#c5d6d9",4)+r(w/2-8,-h*.86,16,h*.18,"#e3eef0")+r(w/2-10,-h,20,19,"#8f9ba0",3)+r(0,-76,w,52,K)+rotulos(textos,w/2,-50,w-12,20,W)
def refresco(c1,c2,tapa,w=44,h=124):
    """Botella de refresco, sin marca."""
    et=letras("Refresco",0,0,50,20,K)
    return w, p(f"M4 0Q0 0 0-5V-26Q4-31 0-36V-78Q0-94 {w/2-8}-104V{-h+10}H{w/2+8}V-104Q{w}-94 {w}-78V-36Q{w-4}-31 {w}-26V-5Q{w} 0 {w-4} 0Z",c1)+p(f"M{w-9} 0H{w-4}Q{w} 0 {w}-5V-26Q{w-4}-31 {w}-36V-78Q{w}-88 {w-9}-95Z",c2)+r(w/2-10,-h,20,12,tapa,3)+r(0,-90,w,58,W)+f'<g transform="translate({w/2+6} -61) rotate(-90)">{et}</g>'
def domo(relleno,ancho,alto,w0):
    """Domo transparente sobre su base."""
    return ancho, p(f"M6-10V{-alto+26}Q6 {-alto} 32 {-alto}H{ancho-32}Q{ancho-6} {-alto} {ancho-6} {-alto+26}V-10Z","#e9c9c4")+f'<g transform="translate({(ancho-w0)/2} -12)">{relleno}</g>'+r(0,-11,ancho,11,K,4)+r(ancho/2-9,-alto-8,18,9,K,3)+l(f"M15-24V{-alto+30}Q15 {-alto+12} 28 {-alto+9}",W,4)
def pastel():
    return r(0,-46,76,46,"#fff3d6",5)+r(0,-26,76,8,N)+p("M0-40Q0-52 12-52H64Q76-52 76-40V-36Q70-28 64-36Q57-28 50-36Q44-28 38-36Q31-28 25-36Q19-28 12-36Q6-28 0-36Z",V)+c(38,-58,6,A)
def molde_redondo(w=100):
    return w, r(4,-26,w-8,26,G2,4)+r(w-20,-26,16,26,"#b9b9b9",4)+r(0,-31,w,8,"#f2f2f2",4)
def molde_corazon(w=78):
    return w, p("M39 0C10-22 0-38 0-52C0-68 12-78 24-78C32-78 37-73 39-68C41-73 46-78 54-78C66-78 78-68 78-52C78-38 68-22 39 0Z","#c4c4c4")+p("M39-11C17-28 9-40 9-52C9-62 16-69 24-69C32-69 37-62 39-55C41-62 46-69 54-69C62-69 69-62 69-52C69-40 61-28 39-11Z",G)
def fila(items,x0,y,gap):
    s="";x=x0
    for w,g in items: s+=f'<g transform="translate({x:g} {y:g})">{g}</g>';x+=w+gap
    return s,x-gap
def justo(items,x0,x1,y):
    gap=(x1-x0-sum(i[0] for i in items))/(len(items)-1); assert gap>3,gap; return fila(items,x0,y,gap)[0]
def svg(n,w,h,b): (IMG/n).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}">{b}</svg>\n',encoding="utf-8")

def estante(n,items,gap=14,alto=150):
    b,x=fila(items,6,alto,gap); svg(f"estante-{n}.svg",x+6,alto,b)

ARROZ=grano(["Arroz","Progreso"],V,V2,["#e8d3a2","#dcc48c"])
FRIJOL=grano(["Frijoles","Naturas"],A,A2,["#8c2f1c","#6e2213"])
CAFE_B=cafe(["Café","Medalla"])
LECHE=leche("Sula")
ZAMBOS=churros("Zambos",V,V2,True)
DORITOS=churros("Doritos",N,N2)
SEMITAS=semitas("Semitas")
CERVEZA=cerveza("Salva Vida")
PLATA=plata(["Ron","Plata"])
TINTO=vino("#4a1020","#330812",A)
BLANCO=vino("#b9c96a","#9aab4c",N)
COLA=refresco("#3a1a10","#26100a",A); NARANJA=refresco(N,N2,V2); LIMA=refresco(V,V2,A)
DOMO=domo(pastel(),112,92,76)
DOMO_CUPCAKE=domo(cupcake(V,V2)[1],86,116,62)

estante("abarroteria",[ARROZ,FRIJOL,CAFE_B,LECHE,aceite(),huevos()],18)
estante("reposteria",[DOMO,apilar((molde_redondo(),32),(molde_redondo(84),32),(molde_redondo(68),32)),molde_corazon(),DOMO_CUPCAKE,utensilios(),chispas(N),manga()],16)
estante("golosinas",[ZAMBOS,DORITOS,SEMITAS,COLA,NARANJA,dulcero()],14)
estante("bebidas",[CERVEZA,TINTO,copa("#8a1c34"),BLANCO,PLATA,ron(),lata(A,A2,82,46)],16)

# Fachada: el toldo del logo sobre los estantes
def toldo(x0,x1,y0,ya,yb,sang,n=13):
    s="";a=(x1-x0)/n;t0=x0+sang;ta=(x1-x0-2*sang)/n
    for i in range(n):
        f,f2=(("#f7b02d",N) if i%2==0 else ("#fff","#e6e6e6"))
        s+=p(f"M{t0+i*ta:g} {y0}H{t0+(i+1)*ta:g}L{x0+(i+1)*a:g} {ya}H{x0+i*a:g}Z",f)+p(f"M{x0+i*a:g} {ya}H{x0+(i+1)*a:g}V{yb-a*.42:g}Q{x0+(i+1)*a:g} {yb} {x0+(i+.5)*a:g} {yb}T{x0+i*a:g} {yb-a*.42:g}Z",f2)
    return s+r(t0-8,y0-14,x1-x0-2*sang+16,15,K,7)
BX,BX1=46,834
b=r(BX,120,BX1-BX,640,R)+r(BX,120,BX1-BX,152,R2)
f1=[ARROZ,CAFE_B,FRIJOL,LECHE,aceite(),NARANJA,LIMA,dulcero()]
f2=[ZAMBOS,DORITOS,DOMO,utensilios(),molde_corazon(),chispas(V),manga()]
f3=[CERVEZA,TINTO,BLANCO,PLATA,ron(),paletas(),SEMITAS]
for y,f in ((408,f1),(576,f2),(742,f3)):
    b+=justo(f,BX+34,BX1-34,y)+r(BX,y,BX1-BX,18,W)+(r(BX,y+18,BX1-BX,8,R2) if y<700 else "")
b+=r(BX-14,120,16,640,K)+r(BX1-2,120,16,640,K)+toldo(4,876,20,170,236,110)
svg("tienda.svg",880,760,b)

# Croquis de la ubicación, trazado sobre la vista de Google Maps con el norte arriba. Los locales van
# más grandes que en la realidad. El texto usa la fuente de la página: copiar el resultado dentro de
# <figure> en index.html.
def t(x,y,s,sz=30,f=K,w=600,giro=7): return f'<text transform="translate({x:g} {y:g}) rotate({giro})" font-size="{sz}" font-weight="{w}" fill="{f}" text-anchor="middle">{s}</text>'
CX,CY=822,441                                      # cruce de Alutech
def q(e,n): return CX+e+.2*n, CY+.124*e-n          # este y norte, medidos desde el cruce
def lote(e0,e1,n0,n1,f): return p("M"+"L".join(f"{x:.0f} {y:.0f}" for x,y in (q(e0,n0),q(e1,n0),q(e1,n1),q(e0,n1)))+"Z",f)
def calle(e0,n0,e1,n1,w): return '<path d="M{:.0f} {:.0f}L{:.0f} {:.0f}" stroke="{}" stroke-width="{}"/>'.format(*q(e0,n0),*q(e1,n1),W,w)
def rotulo(e0,e1,n0,n1,lineas,**k):
    x,y=q((e0+e1)/2,(n0+n1)/2); sz=k.get("sz",30); alto=sz*1.08
    return "".join(t(x-(i-(len(lineas)-1)/2)*4,y+sz*.35+(i-(len(lineas)-1)/2)*alto,li,**k) for i,li in enumerate(lineas))
b=r(350,70,800,530,"#fbc45c")
b+=lote(-600,-313,-400,-22,V)+calle(-600,0,400,0,46)+calle(0,-300,0,420,46)+calle(-600,285,400,285,46)+calle(-290,-300,-290,420,46)+calle(272,-300,272,420,40)
b+="".join(c(x,y,z,V2) for x,y,z in ((385,436,17),(462,450,13),(372,588,20)))
b+=t(417,515,"Parque")+t(413,548,"central")
for caja_,lineas in (((-196,-25,-108,-25),["Alutech"]),((-196,-25,54,146),["Mi Tienda","Natural"]),((-196,-25,168,258),["La Casa de","la Abuela"]),((25,248,152,232),["Clínica Dental","Los Valles"])):
    b+=lote(*caja_,W)+rotulo(*caja_,lineas)
b+=lote(25,248,54,146,K)+rotulo(70,248,54,146,["Donde Vivi"],sz=31,f=A,w=800)
# Ruta en carro: la vuelta por La Casa de la Abuela, porque por Alutech es contravía
ruta=[q(-290,30),q(-290,285),q(0,285),q(0,134)]
b+=l("M"+"L".join(f"{x:.0f} {y:.0f}" for x,y in ruta),R,9)
# Ruta a pie: directo por la esquina de Alutech
pie=[q(-250,0),q(0,0),q(0,58)]
b+=l("M"+"L".join(f"{x:.0f} {y:.0f}" for x,y in pie),K,9,' stroke-dasharray="1 17"')
def flecha(e,n,giro,color=R): x,y=q(e,n); return f'<path transform="translate({x:.0f} {y:.0f}) rotate({giro})" d="M-13-15L15 0L-13 15Z" fill="{color}" stroke="{W}" stroke-width="5" paint-order="stroke"/>'
b+=flecha(-290,150,-79)+flecha(-145,285,7)+flecha(-3,120,101)+flecha(0,70,-79,K)
x,y=q(58,72); b+=f'<g transform="translate({x:.0f} {y:.0f}) scale(.27)">'+p("M0 0C-27-64-88-104-88-172a88 88 0 1 1 176 0C88-104 27-64 0 0Z",R)+c(0,-172,46,W)+'</g>'
(IMG/"croquis.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="350 70 800 530">{b}</svg>\n',encoding="utf-8")
