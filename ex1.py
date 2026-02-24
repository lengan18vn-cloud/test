# Bài 1 — Kiểu dữ liệu & Toán tử: Bộ chuyển đổi đơn vị + tính BMI
# • Nhập cân nặng (kg) và chiều cao (m) từ người dùng.
# weight = 45
# hight = 1.6
# print(weight)
# print(hight)

# height = float(input("nhập chiều cao height ="))
# weight = float(input("nhập cân nặng weight ="))
# BMI = weight/(height*2)
# print("BMI là {:.2f}".format(BMI))

# if BMI < 18.5:
#     print("gầy")
# elif BMI >= 18.5 and BMI < 24.9:
#     print("Bình thường")
# elif BMI >= 24.9 and BMI < 29.9:
#     print("Thừa cân")
# else:
#     print("béo phì")

# • Kiểm tra input hợp lệ (số dương) — dùng try/except.
# Bài 1.1: Nhập vào 3 số bất kỳ, kiểm tra sem có phải là 3 canh của tam giac không, nếu có tính chu vi diện tích 
# S=sqrt(p*(p-a)*(p-b)*(p-c))
import math

a = float(input("Nhập a = "))
b = float(input("Nhập b = "))
c = float(input("Nhập c = "))

if(a > 0 and b > 0 and c > 0 and a + b > c and b + c > a and  c + a > b):
    if(a == b and b == c):
        print("Là tam giác đều")
    elif(a == b or b == c or c == a):
        print("Là tam giác cân")
    elif((a**2 + b**2 == c**2) or (a**2 + c**2 == b**2) or (b**2 + c**2 == a**2)):
        print("Là tam giác vuông")

    p = (a + b + c)/2
    s = math.sqrt(p*(p-a)*(p-b)*(p-c))
    print("Chu vi là :", 2*p)
    print("Diện tích là :", s)
else:
    print("Không phải là 3 cạnh của tam giác")
#bài 1.3: Nhập tháng và năm bất kỳ. Kiểm tra mùa
# Bài 2 — Chuỗi: Làm sạch văn bản và thống kê từ
# • Viết hàm nhận một đoạn văn (string).
import string
str = "Việt Nam sáng trong bao lời ca. À ơi ới a ru hời. Đây nắng tre xanh mưa chân trời. Rừng sâu, biển rộng, núi cao. Thời gian khắc ghi từ ngàn xưa. Việt Nam vẫn luôn huy hoàng. Bao chiến công anh hùng. Muôn đời nhớ ơn. Mãi luôn rền vang. Lời Nam quốc sơn hà định phận. Đông như nguyệt sáng soi. Mực in dấu quân dân nhà Trần.Lời hịch còn vang sấm truyền. Trời xanh như áng thiên thư bình Ngô. Danh nhân họa nước non. Ngàn thu vững tuyên ngôn độc lập. Thịnh vượng Việt Nam sáng ngời. Đời đời ngàn muôn ấm no"
print(type(str))
# • Loại bỏ dấu câu, chuyển về chữ thường, tách từ, đếm tần suất từng từ và
# in top 5 từ xuất hiện nhiều nhất.
# str_no_punct = str.translate(str.maketrans('', '', string.punctuation))
# str = str.upper()
# str = str.lower()
# words = str.split()
# str_counts = Counter(words)
# • Sử dụng str methods (.lower(), .replace() hoặc str.translate) và
# collections.Counter