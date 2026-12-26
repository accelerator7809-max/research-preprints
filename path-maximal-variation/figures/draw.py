"""Build the vector figures used by the paper. Requires reportlab."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
ROOT = Path(__file__).resolve().parent
for name in ("Text", "Bold"):
    # Use ReportLab's packaged TrueType fonts for reproducible embedding.
    pdfmetrics.registerFont(TTFont(name, "Vera.ttf" if name == "Text" else "VeraBd.ttf"))

blue, teal, navy, muted, orange = ("#205383","#08776E","#15314A","#557084","#AE4E29")

def line(pdf, start, end, color, width=1):
    pdf.setStrokeColor(HexColor(color))
    pdf.setLineWidth(width)
    pdf.line(*start,*end)

def label(pdf,x,y,s,color=navy,font="Text",sz=9):
    pdf.setFillColor(HexColor(color))
    pdf.setFont(font,sz)
    pdf.drawCentredString(x,y,s)

def dot(pdf,x,y,color,r=2.8):
    pdf.setFillColor(HexColor(color))
    pdf.circle(x,y,r,fill=1,stroke=0)

def axis(pdf,positions,n,y=27):
    X=lambda a:15+400*a/n
    line(pdf,(X(0),y),(X(n),y),"#A2B4BF")
    for j in range(n+1):
        dot(pdf,X(j),y,muted,1.15)
    for i,s,color in positions:
        line(pdf,(X(i),y+1),(X(i),104),"#D5DFE3",0.6)
        dot(pdf,X(i),y,color)
        label(pdf,X(i),y-15,s,color,"Bold")
    return X

def bar(pdf,X,a,b,y,title,color):
    line(pdf,(X(a),y),(X(b),y),color,2)
    for i in (a,b):
        line(pdf,(X(i),y-3),(X(i),y+3),color,1.5)
    label(pdf,(X(a)+X(b))/2,y+5,title,color,"Bold",8.2)

def page(name,w=430,h=111):
    return Canvas(str(ROOT/(name+".pdf")),pagesize=(w,h),invariant=1)

pdf=page("overlap")
X=axis(pdf,[(9,"p",blue),(15,"v",orange),(19,"q",teal)],28)
bar(pdf,X,1,17,92,"left peak ball",blue)
bar(pdf,X,12,26,70,"right peak ball",teal)
bar(pdf,X,12,18,46,"inner ball",orange)
pdf.showPage()
pdf.save()

pdf=page("crossing")
X=axis(pdf,[(2,"A",navy),(8,"y",teal),(11,"p",orange),(13,"z",teal),(19,"B",navy)],22)
bar(pdf,X,1,21,92,"maximizing interval",orange)
bar(pdf,X,1,15,70,"ball centered at y",teal)
bar(pdf,X,5,21,46,"ball centered at z",blue)
pdf.showPage()
pdf.save()
