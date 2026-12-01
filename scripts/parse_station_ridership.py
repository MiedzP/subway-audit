import openpyxl, re, pandas as pd
wb=openpyxl.load_workbook('/mnt/user-data/uploads/b7dc6941-2025_Subway_Tables.xlsx',read_only=True,data_only=True)
B={'Bx','M','B','Q'}
def load(name):
    out=[]
    for r in wb[name].iter_rows(values_only=True):
        r=list(r)
        idx=next((i for i,c in enumerate(r) if c in B),None)
        if idx is None or not isinstance(r[0],str): continue
        nums=[c for c in r[idx+1:] if isinstance(c,(int,float))]
        if len(nums)<8: continue
        out.append([r[0].strip(),r[idx]]+nums[:8])
    return pd.DataFrame(out,columns=['station','boro','y2019','y2020','y2021','y2022','y2023','y2024','y2025','chg'])
d=load('Avg Weekday'); w=load('Avg Wkend')
print(len(d),len(w)); print(d.head(3)); print(d.boro.value_counts())
d['lines']=d.station.str.extract(r'\(([^)]*)\)\s*$')[0]
d['rec']=d.y2025/d.y2019
d['g']=d.y2025/d.y2024-1
m=d.merge(w[['station','y2025']].rename(columns={'y2025':'wkend'}),on='station',how='left')
m['wk_ratio']=m.wkend/m.y2025
m.to_csv('/tmp/work/stations.csv',index=False)
print('total wkday 2025',d.y2025.sum(),'2019',d.y2019.sum(), d.y2025.sum()/d.y2019.sum())
print(d.groupby('boro')[['y2019','y2025']].sum().assign(rec=lambda x:x.y2025/x.y2019))
print('\nTop growth (>=5k riders):'); print(m[m.y2025>=5000].nlargest(12,'g')[['station','y2025','g','rec']])
print('\nLowest recovery (>=3k):'); print(m[m.y2025>=3000].nsmallest(10,'rec')[['station','y2025','rec']])
print('\nHighest recovery vs 2019 (>=3k):'); print(m[m.y2025>=3000].nlargest(15,'rec')[['station','boro','y2025','rec','g']])
print('\nTop 15 by volume:'); print(m.nlargest(15,'y2025')[['station','y2025','g']])
print('\nWeekend>weekday:'); print(m[m.y2025>=3000].nlargest(10,'wk_ratio')[['station','y2025','wkend','wk_ratio']])
