# range (start, stop, step)
a = range(1,10,1)
sum_chẵn = 0
sum_lẻ = 0
for i in range (1, 101, 1):
    if(i%2 == 0):
        sum_chẵn = sum_chẵn +i
    else:
        sum_lẻ = sum_lẻ + i

print ("Tổng chẵn là :", sum_chẵn)
print ("Tổng chẵn là :", sum_lẻ)
