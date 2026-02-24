import numpy as np
# print 



# # broadcasting
# c = np.array([1, 2, 3])
# print( c + 10)

# A = np.array([[1, 2, 3],
#               [4, 5, 6]])
# B = np.array([10, 20, 30])
# print (A+B)

# tạo mảng toàn số 0 
# print(np.zeros(10, dtype=int))
# print(np.zeros(10, dtype=float))

# # tạo mảng toàn số 1
# arr_ones = np.ones((4, 5), dtype=float)
# print(arr_ones)

# # tạo mảng ngẫu nhiên
# arr_radom = np.random.normal(0,1, (4,4))
# print(arr_radom)

# arr_random2 = np.random.random((3,3))
# print(arr_random2)

# # tạo mảng toàn giá trị cho trước
# arr_full = np.full((4,3),7)
# print(arr_full)

# # tạo mảng ma trận đơn vị (đường chéo là số 1)
# arr_eyes = np.eye(4)
# print(arr_eyes)

# # tạo bảng chuỗi cách đều
# arr_arange = np.arange(0, 10, 2)
# print(arr_arange)

# # tạo mảng chia dều khoảng giá trị
# arr_linspace = np.linspace(0, 1, 5)
# print(arr_linspace)

# #thuộc tính của mảng
# X = np.array([[1,2,3], [4,5,6]])
# print("số chiều X:", X.ndim)
# print("kich thước X:", X.shape)
# print("số phần tử X:", X.size)
# print("kiểu dữ liệu X:", X.dtype)
# print("số byte của mỗi phần thử X:", X.itemsize)   #1 byte=8bit


# tạo màng random số nguyên
# Y = np.random.randint(10, size= (3,4,5))
# print (Y)

# truy cập các phần tử 
# x1 = np.random.randint(10, size=(3,4,5))
# print(x1)
# print("x1[1]=", x1[1])
# print("x1[1,1]=", x1[1,1])
# print("x1[2,3,4]=", x1[2,3,4])

# #index & slicing
# z = np.array([10, 20, 30, 40])
# print(z[0])
# print(z[-1])
# print(z[1:3])

# z2 = np.array([[1, 2, 3], [4, 5, 6]])
# print(z2)
# print(z2[0, 1])
# print(z2[:, 1])   # : lấy tất cả các hàng
# print(z2[1, :])   # : lấy tất cả các cột

# # kết hợp mảng
# t1 = np.array([1, 2])
# t2 = np.array([3, 4])
# t12 = np.concatenate([t1, t2])
# print(t12)

# #2D
# t12_axis0 = np.concatenate([t1, t2], axis=0)
# print(t12_axis0)

# # các phép toán số học 
# y1 = np.array([1,2,3])
# y2 = np.array([4,5,6])
# print("y1+y2=", np.add(y1, y2))   # cách 1 dùng hàm add
# print("y1+y2=", y1 + y2 )   # cách 2 cộng bình thường
# print("y1-y2=", np.subtract(y1, y2))   # cách 1 dùng hàm add
# print("y1-y2=", y1 - y2 )   # cách 2 cộng bình thường
# print("y1*y2=", np.multiply(y1, y2))   # cách 1 dùng hàm add
# print("y1*y2=", y1 * y2 )   # cách 2 cộng bình thường
# print("y1/y2=", np.divide(y1, y2))   # cách 1 dùng hàm add
# print("y1/y2=", y1 / y2 )   # cách 2 cộng bình thường
# print("y1^2=",np.power(y1,2))
# print("y2^2=",np.power(y2,2))

# # các hàm thống kê
# d = np.array ([1,2,3,4,5])
# print("sum=", np.sum(d))    # tính tổng
# print("mean=", np.mean(d))   # trung bình
# print("std = ",np.std(d))    # độ lệch chuẩn
# print("var =", np.var(d))    # phương sai
# print("min", np.min(d))      # giá trị nhỏ nhất
# print("max", np.max(d))      # giá trị lớn nhất 

# sắp xếp bảng
# e = np.array([5,2,9,1])
# print("tăng dần đều:", np.sort(e))
# print("giảm dần đều:", np.sort(e)[::-1])

#logic
# f = np.array([1,2,3,4,5])
# print(f>3)
# print(f ==2)    #true false

#BTVN:
# bài 1.1:
exercise_1 = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
exercise_1[exercise_1 % 2 == 1] = -1

print(exercise_1)
  
#bài 2.2 Chuyển đổi mảng 1-D thành mảng 2-D có 3 hàng
exercise_2 = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8])
print(exercise_2.reshape(3,3))
