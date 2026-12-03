def solution(n):

    prime_count = 0

    # 수 순회
    for i in range(1, n+1):
        divisor_list = []
        for j in range(1, int((i+1) ** (1/2)) + 1):
            if i % j == 0:
                divisor_list.append(j)
                if j != i//j:
                    divisor_list.append(i//j)

            if len(divisor_list) == 3:
                break
            
        if len(divisor_list) == 2:
            prime_count += 1


    return prime_count

a = solution(5)
print(a)