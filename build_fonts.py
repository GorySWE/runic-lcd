import json, re, math, time, os
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.ttLib import TTFont

D=json.load(open('runic-lcd-segments.json'))
CH=D['chars']; LAT=D['latin_to_rune']
UPM=2048; K=4.8; ADV=round(260*K)
ASC,DESC=1700,350; CAP=round(300*K)
FAMILY='Runic LCD'; VERSION='1.000'
COPY='Copyright (c) 2026, Göran Lindqvist, with Reserved Font Name "Runic LCD".'
LIC='This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org'
STY={'Regular':(400,False,False),'Italic':(400,True,False),'Bold':(700,False,True),'Bold italic':(700,True,True)}
SNAME={'Regular':'Regular','Italic':'Italic','Bold':'Bold','Bold italic':'Bold Italic'}

def polys(d):
    return [[tuple(map(float,p.split())) for p in re.findall(r'-?[\d.]+ -?[\d.]+',d)]]
from shapely.geometry import Polygon as _P
def tofont(pts):
    # inset by 0.1 display units so integer rounding cannot narrow the 1.8 gaps
    g=_P(pts).buffer(-0.1,join_style=2)
    q=list(g.exterior.coords)[:-1]
    return [(round((x+10)*K),round((330-y)*K)) for x,y in q]
def area(p): return sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)))/2

# glyph order and cmap
names={}
def gname(cp):
    if cp==0x20: return 'space'
    if cp==0xD7: return 'multiply'
    return f'uni{cp:04X}'
glyph_cps=[0x20]+list(range(0x16A0,0x16F9))+[0xE000,0xE001,0xE002,0xFE32,0x2051,0xD7,0x205D,0x2E2A,0x2999]
order=['.notdef']+[gname(c) for c in glyph_cps]
cmap={c:gname(c) for c in glyph_cps}
cmap[0xA0]='space'; cmap[0x2588]='uniE000'
for k,v in LAT.items():
    tgt='uniE002' if v.startswith('U+E002') else gname(ord(v))
    for ch in {k,k.upper()}:
        if len(ch)==1: cmap[ord(ch)]=tgt
seglist={gname(c):(CH[chr(c)] if c!=0x20 else []) for c in glyph_cps}

def contours_for(style,ids):
    S=D['styles'][style]['segments']; out=[]
    for k in ids:
        for d in S[k]:
            for p in polys(d): out.append(tofont(p))
    return out
def notdef():
    o=[(100,0),(ADV-100,0),(ADV-100,CAP),(100,CAP)]; i=[(180,80),(180,CAP-80),(ADV-180,CAP-80),(ADV-180,80)]
    return [o,i]

def build(style,ttf):
    w,ital,bold=STY[style]; sub=SNAME[style]; ps='RunicLCD-'+sub.replace(' ','')
    fb=FontBuilder(UPM,isTTF=ttf); fb.setupGlyphOrder(order); fb.setupCharacterMap(cmap)
    shapes={'.notdef':notdef()}
    for g,ids in seglist.items(): shapes[g]=contours_for(style,ids)
    metrics={}
    if ttf:
        glyphs={}
        for g,cs in shapes.items():
            pen=TTGlyphPen(None)
            for c in cs:
                if g=='.notdef': c=c[::-1]
                elif area(c)>0: c=c[::-1]   # TrueType: outer contours clockwise
                pen.moveTo(c[0]); [pen.lineTo(p) for p in c[1:]]; pen.closePath()
            glyphs[g]=pen.glyph()
        fb.setupGlyf(glyphs)
        for g in order:
            gl=fb.font['glyf'][g]; gl.recalcBounds(fb.font['glyf'])
            metrics[g]=(ADV,getattr(gl,'xMin',0) if gl.numberOfContours else 0)
    else:
        cs_dict={}
        for g,cs in shapes.items():
            pen=T2CharStringPen(ADV,None)
            for c in cs:
                if g!='.notdef' and area(c)<0: c=c[::-1]   # CFF: outer contours counter-clockwise
                if g=='.notdef' and c is cs[1]: pass
                pen.moveTo(c[0]); [pen.lineTo(p) for p in c[1:]]; pen.closePath()
            cs_dict[g]=pen.getCharString()
        fb.setupCFF(ps,{'FullName':f'{FAMILY} {sub}','FamilyName':FAMILY,'Weight':'Bold' if bold else 'Regular','ItalicAngle':-8 if ital else 0,'isFixedPitch':True,'Copyright':COPY,'Notice':COPY},cs_dict,{})
        for g,cs in shapes.items():
            xs=[p[0] for c in cs for p in c]; metrics[g]=(ADV,min(xs) if xs else 0)
    fb.setupHorizontalMetrics(metrics)
    rise=1000; run=round(math.tan(math.radians(8))*rise) if ital else 0
    fb.setupHorizontalHeader(ascent=ASC,descent=-DESC,lineGap=0,caretSlopeRise=rise,caretSlopeRun=run)
    fb.setupNameTable({'copyright':COPY,'familyName':FAMILY,'styleName':sub,'uniqueFontIdentifier':f'{VERSION};NONE;{ps}',
        'fullName':f'{FAMILY} {sub}' if sub!='Regular' else f'{FAMILY} Regular','version':f'Version {VERSION}','psName':ps,
        'manufacturer':'Göran Lindqvist','designer':'Göran Lindqvist',
        'description':'A monospaced segment-display (LCD) typeface covering the Unicode Runic block, with Latin letters mapped to medieval Swedish runes.',
        'licenseDescription':LIC,'licenseInfoURL':'https://openfontlicense.org'})
    fs=(0x01 if ital else 0)|(0x20 if bold else 0)|(0x40 if not(ital or bold) else 0)|0x80
    fb.setupOS2(version=4,usWeightClass=w,usWidthClass=5,fsType=0,achVendID='NONE',fsSelection=fs,
        sTypoAscender=ASC,sTypoDescender=-DESC,sTypoLineGap=0,usWinAscent=ASC,usWinDescent=DESC,
        sxHeight=CAP,sCapHeight=CAP,xAvgCharWidth=ADV,usDefaultChar=0,usBreakChar=0x20,usMaxContext=0,
        panose={'bFamilyType':2,'bSerifStyle':0,'bWeight':8 if bold else 5,'bProportion':9,'bContrast':0,'bStrokeVariation':0,'bArmStyle':0,'bLetterForm':9 if ital else 2,'bMidline':0,'bXHeight':0})
    fb.setupPost(isFixedPitch=1,italicAngle=-8 if ital else 0,underlinePosition=-120,underlineThickness=round((9.5 if bold else 6.4)*K))
    fb.font['head'].macStyle=(1 if bold else 0)|(2 if ital else 0)
    fb.font['head'].fontRevision=float(VERSION)
    if ttf: fb.setupDummyDSIG() if False else None
    if ttf:
        from fontTools.ttLib import newTable
        gasp=newTable('gasp'); gasp.gaspRange={0xFFFF:15}; fb.font['gasp']=gasp
    f=fb.font
    f['OS/2'].recalcUnicodeRanges(f); f['OS/2'].recalcCodePageRanges(f) if hasattr(f['OS/2'],'recalcCodePageRanges') else None
    return f,ps

os.makedirs('build/ttf',exist_ok=True); os.makedirs('build/otf',exist_ok=True); os.makedirs('build/webfonts',exist_ok=True)
for st in STY:
    f,ps=build(st,True); f.save(f'build/ttf/{ps}.ttf')
    for fl in ('woff','woff2'):
        t=TTFont(f'build/ttf/{ps}.ttf'); t.flavor=fl; t.save(f'build/webfonts/{ps}.{fl}')
    f2,_=build(st,False); f2.save(f'build/otf/{ps}.otf')
    print('built',ps,len(order),'glyphs',len(cmap),'code points')
