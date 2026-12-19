"""Reproducible portfolio demo; all sample data are synthetic."""
from pathlib import Path
import numpy as np
import pandas as pd
from common import save
ROOT=Path(__file__).resolve().parent
rng=np.random.default_rng(42)
TITLE='Business Insights – Enterprise Business Intelligence Dashboard'

n=520
df=pd.DataFrame({'sale_id':np.arange(n)+1,'month':rng.choice(['2026-01','2026-02','2026-03','2026-04','2026-05','2026-06'],n),'market':rng.choice(['India','EMEA','APAC','Americas'],n),'product':rng.choice(['Essential','Plus','Pro'],n),'segment':rng.choice(['Consumer','SMB','Enterprise'],n),'units':rng.integers(1,25,n)})
df['revenue']=(df.units*df['product'].map({'Essential':20,'Plus':40,'Pro':80})).astype(float)
df['cost']=(df.revenue*rng.uniform(.45,.82,n)).round(2)
df['profit']=(df.revenue-df.cost).round(2)
save(ROOT,TITLE,'Synthetic sales facts • regional performance and profitability',df,{'Revenue':f'{df.revenue.sum():,.0f}','Profit':f'{df.profit.sum():,.0f}','Margin':f'{df.profit.sum()/df.revenue.sum():.1%}','Orders':len(df)},[('Profit by market',df.groupby('market').profit.sum(),'bar','Demo currency'),('Monthly revenue',df.groupby('month').revenue.sum(),'line','Demo currency')],['SELECT market, SUM(revenue) AS revenue, SUM(profit) AS profit FROM records GROUP BY market','SELECT month, SUM(revenue) AS revenue FROM records GROUP BY month ORDER BY month'],['Revenue = SUM(records[revenue])','Profit = SUM(records[profit])','Margin = DIVIDE([Profit],[Revenue])'])

