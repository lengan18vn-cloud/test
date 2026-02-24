import pandas as pd

# s = pd.Series([10, 20, 30, 40])
# print(s)

# #tạo series từ dictionary
# data = {'A': 100, 'B': 200, 'C': 300}
# s1 = pd.Series(data)
# print(s1)

# #dataframe
# data1 = {
#     'Name': ['Le', 'Thi', 'Man'],
#     'Age': [28, 22, 19],
#     'City': ['Ha Noi', 'Bac Ninh', 'HCM']
# }
# df=pd.DataFrame(data1)
# print (df)

# employee_df = pd.read_csv(r'C:\Users\LeNgan\Downloads\employees_sample.csv')
# print(employee_df )

data_excel_df = pd.read_excel(r'C:\Users\LeNgan\Downloads\ch3_data2_excel.xlsx')
print(data_excel_df)

#thuộc tính quan tron của dataframe
#kích thước
print(data_excel_df.shape)

#danh sách tên cột
print(data_excel_df.columns)

#index các hàng
print(data_excel_df.index)

#thông tin  chung
print(data_excel_df.info())

# #thống kê chung
# print(data_excel_df.derscibe())

#truy xuất dữ lieju trong dataframe
print(data_excel_df['sport'])

#truy xuất nhiều cột
print(data_excel_df[['Year', 'Medal']])


