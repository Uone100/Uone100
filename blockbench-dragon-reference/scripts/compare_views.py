"""Place equal-height crops of the design and model on a common ground line."""
import argparse
from PIL import Image, ImageDraw
def box(arg):return tuple(map(int,arg.split(',')))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('reference');p.add_argument('capture');p.add_argument('output')
    for k in ('reference','capture'):p.add_argument('--'+k+'-box',type=box)
    a=p.parse_args();views=[]
    for f,b in [(a.reference,a.reference_box),(a.capture,a.capture_box)]:
        with Image.open(f) as source:
            if b and not (len(b)==4 and 0<=b[0]<b[2]<=source.width and 0<=b[1]<b[3]<=source.height):
                p.error('crop must be inside image')
            im=source.crop(b) if b else source.copy()
            views.append(im.resize((round(im.width*440/im.height),440),Image.Resampling.NEAREST).convert('RGB'))
    out=Image.new('RGB',(sum(i.width for i in views)+36,494),'#22242a')
    d=ImageDraw.Draw(out);x=12
    for name,img in zip(('REFERENCE','MODEL'),views):
        out.paste(img,(x,32));d.text((x,9),name,fill='white')
        d.line((x,472,x+img.width-1,472),fill='#e7b47d');x+=img.width+12
    out.save(a.output)
