def product(M, N):
    result = [[0, 0], [0, 0]]
    for i in range(2):
        for j in range(2):
            for k in range(2):
                result[i][j] += M[i][k] * N[k][j]
    return result

def powermatrix(X, n):
    result = [[1, 0], [0, 1]] 
    for i in range(n):
        result = product(result, X)
    return result

A = [[0, 0], [0, 0]]
B = [[0, 0], [0, 0]]

for i in range(2):
    for j in range(2):
        A[i][j] = int(input(f"Nhap A[{i+1}][{j+1}] : "))

for i in range(2):
    for j in range(2):
        B[i][j] = int(input(f"Nhap B[{i+1}][{j+1}] : ")) 

n = int(input("Nhap n: "))

print(f"Nhan 2 Ma Tran A va B: {product(A, B)}")
print(f"Tinh An voi n = {n}: {powermatrix(A, n)}")
print(f"Tinh Bn voi n = {n}: {powermatrix(B, n)}")