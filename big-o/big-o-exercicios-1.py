# 1 -> O(1)
# Acessa duas posições fixas, não importa o tamanho do array.
def f1(arr):
    return arr[0] + arr[-1]


# 2 -> O(n)
# Um loop simples percorrendo todos os elementos uma vez.
def f2(arr):
    total = 0
    for x in arr:
        total += x
    return total


# 3 -> O(n^2)
# Loop dentro de loop, ambos sobre o MESMO array de tamanho n.
def f3(arr):
    for i in range(len(arr)):
        for j in range(len(arr)):
            print(arr[i], arr[j])


# 4 -> O(n)
# Dois loops SEPARADOS (não aninhados). Seria O(2n), mas constante cai: O(n).
def f4(arr):
    total = 0
    for x in arr:          # primeiro loop
        total += x
    for x in arr:          # segundo loop
        print(x)
    return total


# 5 -> O(log n)
# n é dividido por 2 a cada passo até chegar em 1.
def f5(n):
    while n > 1:
        n = n // 2


# 6 -> O(n)
# Loop externo é n, interno é CONSTANTE (100). O(100n) = O(n).
# Atenção: é n * 100 (multiplicação), não n + 100.
def f6(arr):
    for i in range(len(arr)):
        for j in range(100):
            print(arr[i], j)


# 7 -> Temporal: O(n) | Espacial: O(n)
# 'copy' cresce junto com o input -> espaço NÃO é O(1).
# (Compare com 'maior elemento', que guarda 1 variável só = O(1).)
def f7(arr):
    copy = []
    for x in arr:
        copy.append(x * 2)
    return copy


# 8 -> O(n * m)
# Loop aninhado, mas sobre DUAS coleções de tamanhos diferentes (n e m).
def f8(users, posts):
    for u in users:
        for p in posts:
            if p["user_id"] == u["id"]:
                print(u["name"], p["title"])


# 9 -> O(2^n)
# Cada chamada gera 2 filhas, profundidade n -> 2*2*2... = 2^n.
# (Fibonacci recursivo ingênuo. n! seria se a ramificação diminuísse a cada nível.)
def f9(n):
    if n <= 1:
        return 1
    return f9(n - 1) + f9(n - 1)


# 10 -> O(n log n)
# sort nativo do Python (Timsort) é O(n log n); o loop depois é O(n), dominado.
def f10(arr):
    arr.sort()
    for x in arr:
        print(x)