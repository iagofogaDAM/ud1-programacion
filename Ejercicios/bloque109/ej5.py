t1 = 21.3
t2 = 22.5
t3 = 19.0
t4 = 18.9
t5 = 15.0
def calcular_media():
    a = [t1,t2,t3,t4,t5] 
    b = len(a)
    total = 0
    for numero in a:
        total = numero + total
    media = 0
    media = total / b
    return media
    
print(f"{'T1':<5}{t1}{'ºC'}")
print(f"{'T2':<5}{t2}{'ºC'}")
print(f"{'T3':<5}{t3}{'ºC'}")
print(f"{'T4':<5}{t4}{'ºC'}")
print(f"{'T5':<5}{t5}{'ºC'}")
print(f"{'media':<5}{calcular_media():f2.2}{'ºC'}")
