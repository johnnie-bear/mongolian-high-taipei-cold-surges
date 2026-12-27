from pathlib import Path
import re,csv,shutil,os
from PIL import Image
from collections import Counter
out=Path('supplement')
work=out/'scripts'
def csvpath(k):
 if k.startswith('@'):return Path('data/processed')/(k[1:]+'.csv')
 return Path('results')/(('stage' if k[0].isdigit() else '')+k+'.csv')
def data(k):
 with csvpath(k).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def section(i):return next(k for k,end in enumerate([1,2,11,17,26,34,42,53,60],1) if i<=end)
def method(i):
 if i in [14,13,26,12]:return 'Time alignment'
 if i in [36,38,42]:return 'Pearson chi-square'
 if i in [46,50,51,52,53]:return 'Correlation and regression'
 if i in [49,55,56,58,60]:return 'Window contrasts'
 if i in [54,57]:return 'Period composites'
 if i==59:return 'Logistic regression'
 if i==29:return 'Welch contrasts'
 if i in [39,48]:return 'Wilson intervals'
 return ['','Track classification','Percentiles','Event screening','Calendar matching','Temperature composites','Cooling contrasts','Probability contrasts','Winter means'][section(i)]
def base(i):
 if i==1:return ''
 if i<=11:return 'Taipei, 1979/80–2020/21 reference winters. '
 if i>=54 or i==49:return 'Taipei, 115 Southward highs, 1979–2001 (blue, 48) and 2002–2020 (orange, 67). ' if i not in [57,58] else 'Taipei, 115 Southward highs over 1979/80–2020/21. '
 if i>=43:return 'Taipei, 42 winters, 1979–2001 (23) and 2002–2020 (19) by start year. '
 if i in [12,17,24]:return 'Taipei, 1979/80–2020/21. '
 if i==16:return 'Taipei, 1979/80–2020/21. Red, blue, gold and green identify Southward, Eastward, Stationary and Omission. '
 if i in (21,22,30,37,38,40):return 'Taipei, 1979/80–2020/21. Group order is Southward (115), Eastward (27), Stationary (83) and Omission (44). '
 return 'Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). '
records={}
for i,line in enumerate((out/'scripts/plates.txt').read_text().splitlines(),1):
 title,keys,q,cap,num,discussion,zq,read,stat,phys,lim=line.split('|')
 paths=[csvpath(k) for k in keys.split()]
 for f in paths:assert f.exists(),f
 records[i]=(title,paths,q,base(i)+cap,num,discussion,zq,read,stat,phys,lim)
assert len(records)==60
def fig(i):return out/'figures'/f'S{i:02}.png'
guide=[s.split('|') for s in (out/'scripts/guide.txt').read_text().splitlines()]
assert len(guide)==60
