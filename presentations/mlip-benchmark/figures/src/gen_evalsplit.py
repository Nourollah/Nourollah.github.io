pre=open('preamble.tex').read()
o=[r"\begin{tikzpicture}"]
W=5.6
def panel(k,title,col,sub,dashed=False):
    x=k*(W+0.5)
    st="dashed, " if dashed else ""
    o.append(r"\draw[%s, %sline width=1.4pt, fill=%s!6, rounded corners=8pt] (%.2f,0) rectangle (%.2f,6.0);"%(col,st,col,x,x+W))
    o.append(r"\node[font=\bfseries, text=%s] at (%.2f,5.55) {%s};"%(col,x+W/2,title))
    o.append(r"\node[font=\small, text=inksoft, align=center, text width=%.1fcm] at (%.2f,0.55) {%s};"%(W-0.4,x+W/2,sub))
    return x
# panel 1 random split: trajectory frames
x=panel(0,"random split","teal","test frames are near-copies\\\\of training frames")
import math
for i in range(22):
    fx=x+0.4+i*0.22; fy=2.6+0.5*math.sin(i*0.7)
    test=(i%4==2)
    o.append(r"\fill[%s] (%.2f,%.2f) circle (0.11);"%("amber" if test else "teal",fx,fy))
o.append(r"\draw[inksoft!50, line width=0.8pt] plot[smooth] coordinates {%s};"%" ".join("(%.2f,%.2f)"%(x+0.4+i*0.22,2.6+0.5*math.sin(i*0.7)) for i in range(22)))
o.append(r"\node[font=\small, text=inksoft] at (%.2f,4.3) {one MD trajectory};"%(x+W/2))
o.append(r"\fill[teal] (%.2f,1.55) circle (0.11); \node[font=\small, text=teal, anchor=west] at (%.2f,1.55) {train}; \fill[amber] (%.2f,1.55) circle (0.11); \node[font=\small, text=amber, anchor=west] at (%.2f,1.55) {test};"%(x+1.3,x+1.45,x+3.1,x+3.25))
# panel 2 condition shift
x=panel(1,"shift in conditions","blue","same molecule,\\\\new temperature or geometry")
o.append(r"\node[font=\small\bfseries, text=teal] at (%.2f,3.7) {train: 300 K};"%(x+1.45))
o.append(r"\node[font=\small\bfseries, text=amber] at (%.2f,3.7) {test: 600 K};"%(x+4.15))
for cx,amp,col in ((x+1.45,0.35,"teal"),(x+4.15,0.8,"amber")):
    o.append(r"\draw[%s, line width=1.5pt] plot[smooth, domain=-1:1, samples=40] ({%.2f+\x},{2.4+%.2f*sin(\x*900)*exp(-0.3*\x*\x)});"%(col,cx,amp))
o.append(r"\draw[->, inksoft, line width=1.5pt] (%.2f,2.4) -- (%.2f,2.4);"%(x+2.55,x+3.05))
# panel 3 composition shift (GMD) - the missing one
x=panel(2,"shift in composition","amber","every part seen,\\\\only the whole is new",True)
o.append(r"\frag{p1}{%.2f,4.45}{teal}{\ring}\frag{p2}{%.2f,4.45}{blue}{\ce{C=O}}\bond{p1}{p2}"%(x+1.0,x+2.4))
o.append(r"\frag{q1}{%.2f,3.25}{blue}{\ce{C=O}}\frag{q2}{%.2f,3.25}{plum}{\ce{NH2}}\bond{q1}{q2}"%(x+1.0,x+2.4))
o.append(r"\frag{r1}{%.2f,1.85}{teal}{\ring}\frag{r2}{%.2f,1.85}{plum}{\ce{NH2}}\bond{r1}{r2}"%(x+1.0,x+2.4))
o.append(r"\node[font=\small\bfseries, text=teal, anchor=west] at (%.2f,3.85) {train};"%(x+3.3))
o.append(r"\node[font=\small\bfseries, text=amber, anchor=west] at (%.2f,1.85) {test};"%(x+3.3))
o.append(r"\end{tikzpicture}")
open('eval_splits.tex','w').write(pre+"\n\\begin{document}\n"+"\n".join(o)+"\n\\end{document}\n")
