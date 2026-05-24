import time
n = int(input("Digite um número inteiro: "))

while n > 0:
    print(n, end=" ", flush=True)  
    time.sleep(1)               
    n -= 1
    
print("Python é legal!!")