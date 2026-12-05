import pandas as pd;

# part 1: first stage 

df = pd.read_csv("retail_cleaned.csv")

df.columns= df.columns.str.lower()
df.columns=df.columns.str.replace(' ', '_')



df['invoicedate'] = pd.to_datetime(df['invoicedate'], format='mixed', dayfirst=True)

print(df.info())


#  part 2 :second stage   Recency , frequency and monetary

# 1. Filter valid rows and make a copy
rfm_data = df[(df['customer_id'].notna()) & (df['quantity'] > 0)].copy()

# 2. Pre-calculate line total (vectorized = instant)
rfm_data['total_price'] = rfm_data['price']* rfm_data['quantity']

#Snapshot date
snapshot_date = pd.to_datetime('2011-12-10')

# calculating , recency , monetory and frequency

rfm = rfm_data.groupby('customer_id').agg(
    recency= ('invoicedate', lambda x : (snapshot_date - x.max())),
    frequency = ('invoice', 'nunique') ,
    monetary = ('total_price','sum'),
).reset_index()

# 5. Quick check
print(rfm.head())

# score customer and assign business segments

rfm['r_score'] = pd.qcut(rfm['recency'], 5, labels=[5,4,3,2,1,]).astype(int)

rfm['f_score'] = pd.qcut(rfm['frequency'].rank(method= 'first'),5,labels=[1,2,3,4,5]).astype(int)
rfm['m_score'] = pd.qcut(rfm['monetary'],5,labels=[1,2,3,4,5]).astype(int)


def segment_customer(row):
    if row['r_score'] >=4 and row['f_score'] >= 4 and row['m_score'] >=4:
        return 'Champions'

    elif row['r_score'] >=3 and row['f_score'] >= 3 :
        return 'Loyal'
    
    elif row['r_score'] <=2 and row['f_score'] >=3:
        return 'At Risk' 

    elif row['r_score'] >=4 and row['f_score'] <=2:
        return 'New'

    elif row['r_score'] ==3 and row['f_score'] <=2:
        return 'Needs Attention'

    else:
        return 'lost'


rfm['segment'] = rfm.apply(segment_customer, axis=1)
rfm['is_churned'] = rfm['recency'].dt.days > 90


# time for merge rfm results
df = df[(df['customer_id'].notna()) & (df['quantity'] > 0)].copy()
df['invoice_month'] = df['invoicedate'].dt.to_period('M').dt.to_timestamp()
df['revenue'] = df['quantity']*df['price']

# Check your exact column names:
print(rfm.columns)


df_final = df.merge(
    rfm[['customer_id', 'recency', 'frequency', 'monetary', 'r_score', 'f_score', 'm_score', 'segment', 'is_churned']],
    on='customer_id', 
    how='left'
)

df_final.to_csv('EcommerceDashboardData.csv', index=False)


