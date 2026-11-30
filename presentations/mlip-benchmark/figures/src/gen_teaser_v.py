pre=open('preamble.tex').read()
def frag(n,pos,c,t): return r"\frag{%s}{%s}{%s}{%s}"%(n,pos,c,t)
b=r"""\begin{tikzpicture}
\node[font=\bfseries, text=ink] at (1.5,6.5) {known molecules};
"""+frag("a1","0.6,5.6","teal",r"\ring")+frag("b1","2.4,5.6","blue",r"\ce{C=O}")+r"\bond{a1}{b1}"+frag("b2","0.6,4.3","blue",r"\ce{C=O}")+frag("c2","2.4,4.3","plum",r"\ce{NH2}")+r"\bond{b2}{c2}"+r"""
\draw[->, inksoft, line width=1.8pt] (1.5,3.6) -- (1.5,3.15);
\node[font=\bfseries, text=ink] at (1.5,2.85) {known parts};
"""+frag("a","0.15,2.0","teal",r"\ring")+frag("b","1.5,2.0","blue",r"\ce{C=O}")+frag("c","2.85,2.0","plum",r"\ce{NH2}")+r"""
\draw[->, inksoft, line width=1.8pt] (1.5,1.3) -- (1.5,0.85);
\node[font=\bfseries, text=amber] at (1.5,0.6) {a new molecule};
"""+frag("a3","0.0,-0.75","teal",r"\ring")+frag("c3","1.5,-0.75","plum",r"\ce{NH2}")+frag("b3","3.0,-0.75","blue",r"\ce{C=O}")+r"\bond{a3}{c3}\bond{c3}{b3}"+r"""
\node[draw=amber, line width=1.8pt, dashed, rounded corners=9pt, fit=(a3)(b3), inner sep=8pt] (nb) {};
\node[circle, fill=amber, text=white, font=\Large\bfseries, minimum size=0.95cm] at ($(nb.east)+(0.45,0)$) {?};
\end{tikzpicture}"""
open('overview_teaser_v.tex','w').write(pre+"\n\\begin{document}\n"+b+"\n\\end{document}\n")
