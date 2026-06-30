n = int(input())
alpha = 65 
for i in range(n):
    left = " " * (n-i-1)
    hspaces = " " * (2*i-1)
    if i == 0:
        each = left + chr(alpha)
        alpha = alpha + 1 
    else:
        each = left + chr(alpha) + hspaces + chr(alpha)
        alpha = alpha + 1 
    print(each)
alpha -= 2
for i in range(1,n):
    left = " " * i 
    hspaces = " " * (2 * (n-i-1)-1)
    if i == n-1:
        each = left + chr(alpha)
    else:
        each = left + chr(alpha) + hspaces + chr(alpha)
        alpha -= 1 
    print(each)
