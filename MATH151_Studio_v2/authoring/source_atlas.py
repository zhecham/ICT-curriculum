"""Index all uploaded PDF pages, not a mathematical proof audit. Run with PyMuPDF."""
from pathlib import Path
import fitz, json, csv, re, hashlib
P=Path(__file__).resolve().parents[1]
# (source ID, filename, internal chapter, (start,end, topic, lesson IDs))
SOURCES=[
('O','Math151courseoutlineYOKFORMAT2026-2027 FALL_copy.pdf','Official course outline',[(1,1,'Catalogue and 12 outcomes',list(range(1,61))),(2,2,'Assessment and grade criteria',[59,60]),(3,3,'Weeks 1–5 schedule',list(range(10,22))),(4,4,'Weeks 6–14 schedule',list(range(22,55))),(5,5,'Week 15 and exam period',[54,55,56,59,60])]),
('L','CHAPTER 2 (1).pdf','Chapter 1 — Limits and continuity',[(1,7,'1.1 Numerical and graphical limits',[10]),(8,17,'1.2 Limit laws, radicals, factoring and conjugates',[11]),(18,25,'1.2 Squeeze, three special limits and piecewise examples',[12,14]),(26,33,'1.3 Continuity, one-sided limits, endpoint and composite continuity',[14]),(34,39,'1.3 Intermediate Value Theorem',[15]),(40,48,'1.4 Infinite limits, vertical and horizontal asymptotes',[13]),(49,63,'1.4 End behavior, rational and exponential limits',[13,27,30]),(64,88,'1.5 Past examination questions (1–16), with solutions',[57,60])]),
('D','DIFFERENTIATION.pdf','Chapter 2 — Differentiation',[(1,4,'2.1 Tangent slope, limit definition and notation',[16]),(5,8,'2.1–2.2 Differentiability, constants and power rule',[17]),(9,10,'2.2 Sum/difference, sine, cosine and exponential derivatives',[17,20,21]),(11,15,'2.3 Product and quotient rules',[18]),(16,18,'2.3 Six trigonometric derivatives',[20]),(19,19,'2.3 Higher derivatives',[18]),(20,25,'2.4 Chain and general power rules',[19]),(26,26,'2.4 Chain rule with transcendental functions',[19,20,21]),(27,29,'2.4 Logarithmic and other exponential bases',[21]),(30,42,'2.5 Implicit and second implicit derivatives; tangent lines',[22,24]),(43,49,'2.5 Logarithmic differentiation',[22]),(50,52,'2.6 Inverse functions and derivative of an inverse',[7,23]),(53,59,'2.6 Inverse trigonometric derivatives',[23]),(60,69,'2.7 Rolle and Mean Value Theorems',[25])]),
('A','APPLICATION OF DIFFERENTIATION.pdf','Chapter 3 — Applications of differentiation',[(1,16,'3.1 Linearization, differentials, absolute/relative error',[26]),(17,29,'3.2 Indeterminate quotients 0/0 and ∞/∞',[27]),(30,33,'3.2 Products 0·∞',[27]),(34,50,'3.2 Powers 1^∞, 0^0, ∞^0',[27]),(51,56,'3.2 Differences ∞−∞',[27]),(57,71,'3.3 Local/absolute extrema and critical numbers',[28]),(72,86,'3.4 Increasing/decreasing; first derivative test',[29]),(87,102,'3.5 Concavity, inflection, second derivative test',[30]),(103,156,'3.6 Complete curve sketching examples',[30,57])]),
('I','CHAPTER 4 (2).pdf','Chapter 4 — Integration',[(1,4,'4.1 Antiderivative and basic integration formulas',[31,32]),(5,12,'4.1 Indefinite integration and initial values',[31,32]),(13,14,'4.2 Riemann sums, signed area and integral properties',[33,35]),(15,24,'4.3 Evaluation theorem, absolute values and signed areas',[34,35]),(25,27,'4.3 Integral Mean Value Theorem and average value',[35]),(28,31,'4.3 Accumulation theorem and variable limits',[34]),(32,38,'4.4 Indefinite u-substitution',[36]),(39,42,'4.4 Definite change of variables',[37]),(43,48,'4.5 Log rule, area, long division and substitution',[37,40,45])]),
('G','CHAPTER 5 (3).pdf','Chapter 5 — Area between curves',[(1,8,'5.1 Vertical strips, crossing graphs and multiple curves',[38]),(9,12,'5.1 Horizontal strips and integration with respect to y',[39]),(13,16,'5.2 Selected area examples',[38,39]),(17,20,'5.2 Further selected area examples',[38,39,58])]),
('T','CHAPTER 6 (2).pdf','Chapter 6 — Integration technique',[(1,3,'6.1 Formula review, algebra and inverse forms',[40]),(4,16,'6.2 Integration by parts, repeated and definite parts',[41,42]),(17,24,'6.3 Trig identities and powers of sine/cosine and tangent/secant',[43]),(25,29,'6.4 Selected trigonometric integrals',[43]),(30,42,'6.5 Trigonometric substitution, triangles and bounds',[44]),(43,45,'6.6 Proper rational functions; distinct linear factors',[45]),(46,50,'6.6 Repeated linear and irreducible quadratic factors',[46]),(51,54,'6.7 Selected rational integrals, division and decomposition',[45,46]),(55,57,'6.8 Infinite intervals and endpoint singularities',[47,48]),(58,65,'6.8 Interior singularity and special p-type improper integrals',[47,48])]),
('S','CHAPTER 7 (3).pdf','Chapter 8 — Infinite series',[(1,5,'8.1 Sequences and limits, continuous extension',[49]),(6,8,'8.1 Monotonicity and bounds',[50]),(9,14,'8.1 Sequence worked examples',[49,50]),(15,15,'8.2 Partial sums and telescoping',[51]),(16,20,'8.2 Geometric series, linearity and nth-term divergence test',[51,52]),(21,21,'8.3 p-series',[52]),(22,29,'8.3 Limit comparison and examples',[53]),(30,33,'8.4 Alternating series and convergence',[54]),(34,35,'Absolute/conditional convergence and ratio test',[54,55]),(36,40,'Ratio test and factorial/exponential cases',[55,56]),(41,43,'Root test',[55,56]),(44,54,'Mixed series examples, ratio and root test',[55,56,60])])]

def short_headings(text):
    ls=[l.strip() for l in text.splitlines() if l.strip()]; result=[]
    for i,l in enumerate(ls):
        if re.match(r'^(?:EXAMPLE|Example|THEOREM|Theorem|DEFINITION|Definition|GUIDELINES|Guidelines|Question\s+\d+|Case\s+\d+|Type\s+\d+|Test for|Properties of|Basic Integration|Summary of Results)',l):
            if re.match(r'^(?:EXAMPLE|Example|THEOREM|Theorem|DEFINITION|Definition)\s*[:.]?\s*$',l): l+=' — '+(ls[i+1] if i+1<len(ls) else '')
            result.append(l[:140])
    return result[:12]

def main():
    pages=[]; docs=[]
    for sid,filename,title,ranges in SOURCES:
        path=P/'sources'/filename
        doc=fitz.open(path)
        docs.append(dict(id=sid,filename=filename,title=title,pages=len(doc),sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
        for n,p in enumerate(doc,1):
            r=[(t,ids) for a,b,t,ids in ranges if a<=n<=b]; assert len(r)==1,(filename,n,r)
            text=p.get_text(); heads=short_headings(text)
            pages.append(dict(source=sid,filename=filename,page=n,topic=r[0][0],lessons=r[0][1],headings=heads,text_chars=len(text.strip()),image_count=len(p.get_images()),status='Text indexed; section mapped; individual solution/diagram proof audit not certified'))
        doc.close()
    assert sum(d['pages'] for d in docs)==len(pages)==505
    assert all(p['text_chars']>0 for p in pages),[p for p in pages if p['text_chars']==0]
    (P/'authoring'/'source_atlas.json').write_text(json.dumps(dict(documents=docs,pages=pages),ensure_ascii=False,indent=2),encoding='utf-8')
    with (P/'SOURCE_PAGE_ATLAS.csv').open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f);w.writerow(['Source','PDF filename','PDF page','Section / concept','Lesson IDs','Detected heading labels','Text characters','Embedded image objects','Verification status'])
        for p in pages:w.writerow([p['source'],p['filename'],p['page'],p['topic'],', '.join(map(str,p['lessons'])),'; '.join(p['headings']),p['text_chars'],p['image_count'],p['status']])
    md=['# Source atlas — all 505 PDF pages','', 'The page numbers below are **PDF page numbers**, not textbook section numbers in the university outline. All original PDFs are included in `sources/`. All pages were programmatically opened and text-extracted, and every page is assigned to one or more modules. This is a coverage index, not a certification that every printed derivation or diagram has been independently proved. The instructor outline takes priority.','']
    for sid,filename,title,ranges in SOURCES:
        md+=['## '+title,'',f'File: `{filename}`','','| PDF pages | Section/topic | Lesson IDs |','|---|---|---|']
        md += [f'| {a}–{b} | {t} | '+(', '.join(map(str,ids)) if len(ids)<15 else f'{min(ids)}–{max(ids)}')+' |' for a,b,t,ids in ranges]
        md+=['']
    (P/'SOURCE_ATLAS.md').write_text('\n'.join(md),encoding='utf-8')
    print(f'Indexed {len(pages)} pages; {len(docs)} PDFs; {sum(p["text_chars"] for p in pages):,} extracted characters; {sum(len(p["headings"]) for p in pages)} detected heading labels')
if __name__=='__main__':main()
