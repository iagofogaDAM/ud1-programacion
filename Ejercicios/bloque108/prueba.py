def es_primo(n):
    for i in range(2,n):
        if n % i == 0:
            if i != n:
                break
        else:
            return True
n = int(input("dame"))
n = n + 1
while es_primo(n) == False:
    n = n + 1
print(n)
