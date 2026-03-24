def k_move(i, j, m, n):
    moves = [
        (2, 1), (2, -1), (-2, 1), (-2, -1),
        (1, 2), (1, -2), (-1, 2), (-1, -2)
    ]
    res = []
    
    for di, dj in moves:
        ni, nj = i + di, j + dj
        
     
        if 0 <= ni < n and 0 <= nj < m:
            res.append((ni, nj))
    
    return res


def smallest(A):
    n = len(A)       
    m = len(A[0])    
    
    Sum = None
    Pair = None
    
    for i in range(n):
        for j in range(m):
            moves = k_move(i, j, m, n)
            
            for ni, nj in moves:
                s = A[i][j] + A[ni][nj]
                
                if Sum is None or s < Sum:
                    Sum = s
                    Pair = ((i, j), (ni, nj))
    
    return Pair, Sum


A = [
    [1,1],
    [2,2],
]


i = int(input("Nhap Vi Tri i: "))
j = int(input("Nhap Vi Tri j: "))
m = int(input("Nhap Chieu Ngang Cua Ban Co: "))
n = int(input("Nhap Chieu Doc Cua Ban Co: "))

print(f"Cac vi tri quan ma tu ({i},{j}) la: {k_move(i, j, m, n)}")

pair, value = smallest(A)
print("Vi Tri Nho Nhat :", pair)
print("Tong:", value)