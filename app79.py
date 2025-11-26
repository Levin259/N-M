def first_function(N, M):
    return N*M
def second_function(N, M):
    result=0
    for i in range(N):
        result+=M
    return result
num1=int(input("Number N: "))
num2=int(input("Number M: "))

result1=first_function(num1, num2)
print("result is", result1)

result2=second_function(num1, num2)
print("result is", result2)
