# SPDX-License-Identifier: CERN-OHL-W-2.0
"""Generate the unpowered, actual-size paper fit model. All coordinates in mm."""
from math import cos, sin, tau, pi
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import letter

W,H = (v/mm for v in letter)
ink,orange,cream = "#171C22","#EF9144","#F7F5EF"
muted,light,white,red = "#455560","#DDE3E4","#FFFFFF","#BC302C"
width,height,depth = 70,158,34
dial = 34
x0,y0 = (W-width)/2,62
controls = {"knob":(35,69), "stop":(18,108), "direction":(51,108),
            "claim":(20,139), "keep":(50,139)}
c=Canvas(str(Path(__file__).with_name("handheld.pdf")),pagesize=letter,invariant=1)
c.setTitle("RailRuntime / T1 handheld / paper fit trial A")
c.setAuthor("RailRuntime contributors")

def box(x,y,w,h,fill=None,stroke=None,r=0):
    if fill: c.setFillColor(HexColor(fill))
    if stroke: c.setStrokeColor(HexColor(stroke))
    c.setLineWidth(.24)
    c.roundRect(x,H-y-h,w,h,r,stroke=int(bool(stroke)),fill=int(bool(fill)))

def dot(x,y,r,fill,stroke=None):
    c.setFillColor(HexColor(fill))
    if stroke: c.setStrokeColor(HexColor(stroke))
    c.setLineWidth(.24)
    c.circle(x,H-y,r,stroke=int(bool(stroke)),fill=1)

def line(x,y,a,b,color=ink,weight=.25,fold=False):
    c.setStrokeColor(HexColor(color))
    c.setLineWidth(weight)
    c.setDash([2,1.3] if fold else [])
    c.line(x,H-y,a,H-b)
    c.setDash([])

def label(x,y,s,size=3,color=ink,font="Helvetica",align="left"):
    c.setFillColor(HexColor(color))
    c.setFont(font,size)
    {"left":c.drawString,"mid":c.drawCentredString,"right":c.drawRightString}[align](x,H-y,s)

def center(x,y,s,size=3,color=ink,font="Helvetica-Bold"):
    label(x,y,s,size,color,font,"mid")

def header(n,title):
    c.scale(mm,mm)
    box(13,11,3,9,orange)
    label(19,15,"RailRuntime",4.6,ink,"Helvetica-Bold")
    label(19,20,"T1    /    HANDHELD    /    A",2.7,muted,"Courier-Bold")
    label(W-13,18,title,5,ink,"Helvetica-Bold","right")
    line(13,24,W-13,24,ink,.4)
    line(13,260,W-13,260,muted)
    label(13,266,"PAPER FIT ONLY    /    NO ELECTRONICS    /    CERN-OHL-W-2.0",2.5,muted,"Courier-Bold")
    label(W-13,266,f"{n}   /   3",3,ink,"Courier-Bold","right")

def scale_bar(x,y):
    for i in range(5):
        box(x+10*i,y,10,2.5,ink if i%2==0 else white,ink)
    label(x,y+7,"0",2.6)
    label(x+50,y+7,"50 mm",2.6,ink,"Helvetica","right")

def shell():
    # Four separate sides fold back. The corners are taped, with no overlap.
    x,y=x0,y0
    box(x,y,width,height,cream)
    for a,b,w,h in [(x-depth,y,depth,height),(x+width,y,depth,height),
                    (x,y-depth,width,depth),(x,y+height,width,depth)]:
        box(a,b,w,h,light)
    outline=[(0,-depth),(width,-depth),(width,0),(width+depth,0),
             (width+depth,height),(width,height),(width,height+depth),
             (0,height+depth),(0,height),(-depth,height),(-depth,0),(0,0),(0,-depth)]
    for (a,b),(u,v) in zip(outline,outline[1:]):
        line(x+a,y+b,x+u,y+v)
    for xx in (x,x+width): line(xx,y,xx,y+height,muted,fold=True)
    for yy in (y,y+height): line(x,yy,x+width,yy,muted,fold=True)
    center(W/2,43,"TOP",3,muted)
    center(W/2,48,"Fold away from you",2.7,muted,"Helvetica")
    center(W/2,235,"USB CABLE",3,muted)
    center(W/2,240,"Tape a loose cord here",2.7,muted,"Helvetica")
    line(W/2,243,W/2,251,muted,.6)
    for xx in [x-depth/2,x+width+depth/2]:
        for yy in range(115,191,5):
            line(xx-7,yy,xx+7,yy-4,"#B6C2C6",.65)
    panel(x,y)
    scale_bar(13,34)
    label(13,49,"Print at 100%.",3.4,ink,"Helvetica-Bold")
    label(13,54,"Check all pages.",3,muted)
    line(152,35,163,35)
    label(166,36,"Cut perimeter",3.1)
    line(152,43,163,43,muted,fold=True)
    label(166,44,"Fold back",3.1)
    label(152,53,"Leave controls intact.",3,muted)
    label(13,233,"Finished body",3.4,ink,"Helvetica-Bold")
    label(13,239,"70 x 158 x 34 mm",3.1)
    label(152,233,"Tape the corners.",3.4,ink,"Helvetica-Bold")
    label(152,239,"Back and dial on page 2.",3.1)

def screen(x,y,ack="ACK   +250",direction="SELECT   FWD",status="ACCEPTED"):
    box(x,y,46,26,ink,r=3)
    box(x+7,y+5,32,16,"#253C42",r=1)
    for i,text in enumerate((ack,direction,status)):
        center(x+23,y+9.5+i*4.55,text,3.8 if i==0 else 2.8,
               "#F4FBEF" if i==0 else "#BCF4DE","Courier-Bold")

def panel(x,y,alternate=False):
    def pos(name):
        a,b=controls[name]
        if alternate and name in ("stop","direction"): a=width-a
        return x+a,y+b
    box(x+2,y+2,66,9,ink)
    box(x+2,y+2,3,9,orange)
    label(x+8,y+8,"RailRuntime",4,white,"Helvetica-Bold")
    label(x+64,y+8,"T1",3.6,orange,"Courier-Bold","right")
    screen(x+12,y+14)
    center(x+35,y+46,"DEMAND",3.2)
    a,b=pos("knob")
    for i in range(25):
        angle=(150+i*10)*pi/180
        rad=22 if i%4==0 else 20.6
        line(a+19*cos(angle),b+19*sin(angle),a+rad*cos(angle),b+rad*sin(angle),muted,.55)
    dot(a,b,17,cream,ink)
    dot(a,b,15,ink)
    dot(a,b,11.5,"#38424B")
    center(a,b+1,"DIAL",3,white)
    center(a-21,b+10,"-",6)
    center(a+21,b+10,"+",5)
    line(x+5,y+93,x+65,y+93,"#BEC7C7")
    a,b=pos("stop")
    dot(a,b,12,ink)
    dot(a,b,10,red,white)
    center(a,b+1.3,"STOP",4,white)
    a,b=pos("direction")
    box(a-12,b-9,24,18,ink,r=3)
    box(a-9,b-6,18,5,orange,r=1)
    center(a,b-2,"FWD",3.2)
    center(a,b+5.5,"REV",3.2,white)
    center(a,b+14,"DIRECTION",2.6)
    for key in ("claim","keep"):
        a,b=pos(key)
        box(a-11,b-7,22,14,ink,r=2)
        center(a,b+1.2,key.upper(),3.6,white)
    center(x+35,y+153,"SESSION",2.6,muted)
def back():
    x,y=16,48
    scale_bar(16,32)
    label(100,35,"Build the mock-up",5,ink,"Helvetica-Bold")
    box(x,y,width,height,cream,ink)
    center(x+35,y+10,"TOP",3.2,muted)
    for i,s in enumerate(("RailRuntime","T1    /    FIT MODEL A","70 x 158 x 34 mm")):
        center(x+35,y+73+i*7,s,5 if i==0 else 3.2,ink if i==0 else muted)
    center(x+35,y+149,"USB",3.3,muted)
    for i,lines in enumerate([
        ("Cut out the back and tape it to the folded sides.","Tape the printed faces outward."),
        ("Cut the strip and the two round caps below.","Roll the strip and tape the tab inside the seam."),
        ("Tape a cap to each end. Attach the dial over", "the dial circle with removable tape."),
        ("Add a loose cord at the bottom. Try both hands", "and repeat the checks without looking down.")]):
        yy=48+i*16
        dot(104,yy-1,3.6,ink)
        center(104,yy,str(i+1),3,white)
        for j,s in enumerate(lines): label(111,yy+5*j,s,3.45)
    label(100,120,"Grip check",5,ink,"Helvetica-Bold")
    for i,s in enumerate(["Read the display while turning the dial.","Find Stop without touching direction.","Tell Claim and Keep apart by position.","Check cable pull and edge pressure."]):
        yy=131+i*8
        box(101,yy-3,3.3,3.3,None,muted)
        label(108,yy,s,3.6)
    label(100,168,"Changes to try",3.7,ink,"Helvetica-Bold")
    for yy in (179,191,203): line(100,yy,199,yy,"#B3BFC3")
    line(13,212,W-13,212,muted)
    label(16,222,"Dial  /  34 mm diameter, 14 mm high",3.8,ink,"Helvetica-Bold")
    w=pi*dial
    box(16,230,w+7,14,light,ink)
    for i in range(32):
        xx=16+(i+.5)*w/32
        line(xx,232,xx,242,muted,.55)
    line(16+w,230,16+w,244,ink,fold=True)
    center(16+w+3.5,238,"TAB",2.1)
    for xx in (151,188):
        dot(xx,237,17,ink)
        dot(xx,237,14,"#38424B")
        dot(xx,237,11,ink)
        line(xx-4,237,xx+4,237,orange,1)
    label(16,252,"Paper controls model reach only. No drilling dimensions.",3.1,muted)

def alternate():
    x,y=16,48
    scale_bar(16,32)
    box(x,y,width,height,cream,ink)
    panel(x,y,True)
    label(99,36,"Try Stop on the right",5,ink,"Helvetica-Bold")
    for i,s in enumerate(("Lift the dial. Tape this face over the first one.",
                          "Reattach the dial. Try reaching Stop with each",
                          "thumb without changing your grip.")):
        label(99,45+i*5,s,3.5)
    label(99,69,"Display overlays",4.2,ink,"Helvetica-Bold")
    label(99,76,"Cut around each black frame. Cover the screen.",3.4)
    cases=[("ACK   +250","SELECT   REV","UNCERTAIN","Reversing","Zero requested.","Reply pending."),
           ("ACK   ----","SELECT   FWD","STALE","Link stale","No current reply.","Motion unknown."),
           ("ACK   ----","CHECK INPUT","INPUT FAULT","Input fault","A request cannot","prove a stop.")]
    for i,(ack,direction,status,title,l1,l2) in enumerate(cases):
        top=85+i*39
        screen(99,top,ack,direction,status)
        label(150,top+7,title,3.65,ink,"Helvetica-Bold")
        label(150,top+14,l1,3.3)
        label(150,top+19,l2,3.3)
    line(13,212,W-13,212,muted)
    label(16,222,"Reach notes",4,ink,"Helvetica-Bold")
    for i,s in enumerate(("Stop on left","Stop on right")):
        yy=234+i*14
        label(16,yy,s,3.4,ink,"Helvetica-Bold")
        line(46,yy,200,yy,muted)
    label(16,256,"Record the hand used, any grip shift and any unintended touches.",3.2,muted)

header(1,"Fold the shell")
shell()
c.showPage()
header(2,"Back and dial")
back()
c.showPage()
header(3,"Compare the controls")
alternate()
c.showPage()
c.save()
