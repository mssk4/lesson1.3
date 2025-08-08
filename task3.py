K = int(input())
N = int(input())
summ = 0
i = K
while i <= N:
    if i % 2 != 0:
        summ += i
    i += 1
print(summ)
#768182441