import pandas as pd
import numpy as np

# #groupby
# df = pd.DataFrame({
#     "Category": ["A", "A", "B", "B", "C"],
#     "Value": [10, 20, 15, 30, 25]
# })
# df_group = df.groupby("Category")["Value"].sum()
# print (df_group )

# data = {
#     'store': ['A', 'A', 'B', 'B', 'C'],
#     'product': ['x', 'y', 'x', 'y', 'x'],
#     'sales': [100, 150, 200, 50, 300]
# }
# sales = pd.DataFrame(data)
# print(sales.groupby('store')['sales'].sum())

# df2 = pd.DataFrame({
#     'key1': ['a', 'a', 'b', 'b', 'a'],
#     'key2': ['one', 'two', 'one', 'two','one'],
#     'data1':np.random.randn(5),
#     'data1':np.random.randn(5)
# })
# print(df2)
# #group by 1 giá trị
# print(df2['data1'].groupby(df2['key1']).mean())
# #groupby 2 giá trị
# print(df2['data1'].groupby([df2['key1'],df2['key2']]).mean())

# #agg
# df3 = pd.DataFrame({
#     "Category": ["A", "A", "B", "B", "C"],
#     "Value": [10, 20, 15, 30, 25]
# })
# df3_group = df3.groupby("Category")["Value"].agg(["sum","mean","count"])
# print(df3_group)

# CSV_TIPS_PATH = r'C:\Users\LeNgan\Downloads\tips.csv'
# tips = pd.read_csv(CSV_TIPS_PATH)
# print(tips)

# print(group_tips.agg({
#     'tip_percent':['mean','std'],
#     'size': ['meddian','count']
# }))

#apply-split và apply-combine
df4 = pd.DataFrame({
    'dept' : ['A', 'A', 'A', 'B', 'B', 'C'],
    'value' : [10,20,30,5,15,100]
})

result = df4.groupby ('dept') ['value'].sum()
print (result)