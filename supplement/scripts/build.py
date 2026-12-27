from tables import *
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH as A,WD_TAB_ALIGNMENT as TA,WD_TAB_LEADER as TL
from docx.shared import Pt,Cm,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.style import WD_STYLE_TYPE
import json,zipfile,math
doc=Document()
s=doc.sections[0];s.page_width=Cm(21);s.page_height=Cm(29.7)
s.top_margin=s.bottom_margin=s.left_margin=s.right_margin=Cm(2.54)
s.header_distance=s.footer_distance=Cm(1.15)
s.different_first_page_header_footer=True
F='Times New Roman'
def font(r,size,b=False,it=False):
 r.font.name=F;r.font.size=Pt(size);r.font.bold=b;r.font.italic=it;r.font.color.rgb=RGBColor(0,0,0)
 return r
for key,sz in [('Normal',12),('Heading 1',17),('Heading 2',14),('Caption',10.5),('Figure title',11),('Table title',11)]:
 k=doc.styles[key] if key in doc.styles else doc.styles.add_style(key,WD_STYLE_TYPE.PARAGRAPH)
 font(k,sz,key.startswith('Heading'))
 k.paragraph_format.space_after=Pt(6);k.paragraph_format.space_before=Pt(0);k.paragraph_format.line_spacing=1.15
def xml(x,**kv):
 e=OxmlElement('w:'+x)
 for k,v in kv.items():e.set(qn('w:'+k),str(v))
 return e
def p(t='',sz=12,b=False,gap=6,center=False,style='Normal',pb=False,pre=0,it=False):
 a=doc.add_paragraph(style=style)
 a.paragraph_format.page_break_before=pb
 a.paragraph_format.space_before=Pt(pre);a.paragraph_format.space_after=Pt(gap)
 if center:a.alignment=A.CENTER
 if 0<len(t) and style=='Normal' and sz==12 and not center:
  a.paragraph_format.line_spacing=1.22
 for chunk in re.split('([⁻⁷⁶¹⁸]+)',t):
  if not chunk:continue
  sup=chunk[0] in '⁻⁷⁶¹⁸'
  run=font(a.add_run(chunk.translate(str.maketrans('⁻⁷⁶¹⁸','−7618')) if sup else chunk),sz,b,it)
  if sup:run.font.superscript=True
 return a
def field(a,ins,txt='1'):
 a.add_run()._r.append(xml('fldChar',fldCharType='begin'))
 x=xml('instrText');x.text=' '+ins+' ';a.add_run()._r.append(x)
 a.add_run()._r.append(xml('fldChar',fldCharType='separate'))
 font(a.add_run(txt),11)
 a.add_run()._r.append(xml('fldChar',fldCharType='end'))
def mark(a,k):
 a._p.insert(1,xml('bookmarkStart',id=k,name='Entry'+str(k)));a._p.append(xml('bookmarkEnd',id=k))
def block(a,lead,body):
 font(a.add_run(lead+'   '),12,True)
 font(a.add_run(body),12)
a=s.header.paragraphs[0]
font(a.add_run('Supplementary Material'),10,False,True)
a.paragraph_format.tab_stops.add_tab_stop(Cm(15.87),TA.RIGHT)
font(a.add_run('\tMongolian High tracks and Taipei temperature'),10)
a=s.footer.paragraphs[0];a.alignment=A.CENTER;field(a,'PAGE')
cover=['Associations of Wintertime Mongolian High Track Types','with Cooling and Cold Surge Events in Taipei','','Statistics with Meteorological Applications']
author=os.getenv('AUTHOR','Chun-Yu Chang');doc.core_properties.author=author
doc.core_properties.title='Supplementary Material'
p('Supplementary Material',26,True,24,True,pre=110)
p(' '.join(cover[:2]),20,True,48,True)
p(author,15,False,14,True);p(cover[3],14,False,48,True)
p('Taipei, Taiwan',12,False,5,True)
p('42 winters from 1979/80 to 2020/21',12,False,4,True)
raw=(out/'scripts/text.txt').read_text().strip().split('#')[1:]
raw+=['Appendix B. Additional statistical tables']
titles=[x.splitlines()[0] for x in raw]
pages=json.loads((work/'pages.json').read_text()) if (work/'pages.json').exists() else {}
def directory(label,cmd,entries):
 a=p(label,20,True,17,pb=True)
 a=p(gap=0);a.paragraph_format.line_spacing=Pt(1)
 a.add_run()._r.append(xml('fldChar',fldCharType='begin'))
 x=xml('instrText');x.text=' '+cmd+' ';a.add_run()._r.append(x);a.add_run()._r.append(xml('fldChar',fldCharType='separate'))
 for j,(key,t) in enumerate(entries):
  a=p(gap=2 if key>=100 else 8,pb=(label=='List of Figures' and j==30))
  a.paragraph_format.tab_stops.add_tab_stop(Cm(15.8),TA.RIGHT,TL.DOTS)
  font(a.add_run(t+'\t'+str(pages.get(str(key),1))),11 if key>=100 else 12)
 a.add_run()._r.append(xml('fldChar',fldCharType='end'))
directory('Table of Contents',r'TOC \o "1-1" \h \z',[(i,t) for i,t in enumerate(titles,1)])
directory('List of Figures',r'TOC \t "Figure title,1" \h',[(100+i,f'Figure S{i}.  {r[0]}') for i,r in records.items()])
directory('List of Tables',r'TOC \t "Table title,1" \h',[(200+i,f'Table S{i}.  {r[0]}') for i,r in enumerate(tables,1)])
def addtable(j):
 title,cap,cols,rows,note,weights=tables[j-1]
 a=p(f'Table S{j}.  {title}',11,True,3,style='Table title',pre=11);mark(a,200+j)
 p(cap,11,False,5)
 table=doc.add_table(rows=len(rows)+1,cols=len(cols));table.autofit=False
 for col,v in zip(table.columns,weights):col.width=Cm(15.87*v/sum(weights))
 for u,r in enumerate([cols]+rows):
  row=table.rows[u]
  row._tr.get_or_add_trPr().append(xml('cantSplit'))
  if u==0:row._tr.get_or_add_trPr().append(xml('tblHeader'))
  for v,x in enumerate(r):
   cell=row.cells[v];cell.width=Cm(15.87*weights[v]/sum(weights))
   a=cell.paragraphs[0];a.alignment=A.LEFT if v==0 else A.RIGHT
   a.paragraph_format.space_before=Pt(2.4);a.paragraph_format.space_after=Pt(2.4)
   font(a.add_run(x),10.5 if len(cols)<7 else 10,u==0)
   pr=cell._tc.get_or_add_tcPr()
   mar=xml('tcMar')
   for side in ['left','right']:mar.append(xml(side,w=44,type='dxa'))
   pr.append(mar);border=xml('tcBorders')
   if u==0:border.append(xml('top',val='single',sz=9,color='000000'))
   if u==0 or u==len(rows):border.append(xml('bottom',val='single',sz=5 if not u else 9,color='000000'))
   pr.append(border)
 p(note,10.5,gap=9,pre=5,it=True)
def addfigure(i):
 t,paths,q,cap,num,d,zq,read,stat,phys,lim=records[i]
 a=p(f'Figure S{i}.  {t}',15,True,5,style='Figure title',pb=True);mark(a,100+i)
 p(q,12,gap=12,it=True)
 w,h=Image.open(fig(i)).size
 a=p(center=True,gap=8)
 a.paragraph_format.line_spacing=1.0
 a.add_run().add_picture(str(fig(i)),width=Cm(min(15.9,(13.9 if i in [8,17] else 12.35)*w/h)))
 a=p(gap=12,style='Caption')
 font(a.add_run(f'Figure S{i}. '),10.5,True);font(a.add_run(cap),10.5)
 if guide[i-1][0]!='-':block(p(gap=8),'Method',guide[i-1][0])
 block(p(gap=9),'Result',num)
 block(p(),'Interpretation',d)
eq=0
for j,chunk in enumerate(raw,1):
 title,*lines=chunk.strip().splitlines()
 a=p(title,17,True,11,style='Heading 1',pb=True);mark(a,j)
 nextpage=False
 for line in lines:
  if line=='~':nextpage=True;continue
  if line.startswith('>'):p(line[1:],14,True,5,pb=nextpage,pre=6,style='Heading 2')
  elif line.startswith('='):
   eq+=1;a=p(gap=7,pre=2);a.paragraph_format.tab_stops.add_tab_stop(Cm(15.78),TA.RIGHT)
   font(a.add_run(line[1:]+'\t('+str(eq)+')'),11.5)
  else:p(line,pb=nextpage)
  nextpage=False
 for i in records:
  if section(i)==j:addfigure(i)
for k in range(1,19,2):
 if k!=1:p(['','','','Event rules','Tracking and matching','Mean cooling','Contrasts and counts','Probability comparisons','Winter frequencies','Annual models','Southward conditions'][k//2+2],15,True,pb=True)
 addtable(k);addtable(k+1)
with (out/'Rebuilt.docx').open('xb') as target:doc.save(target)
print('equations',eq)

