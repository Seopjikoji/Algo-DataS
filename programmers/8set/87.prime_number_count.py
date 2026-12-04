def solution(n):

    prime_count = 0

    # 에라토스테너스의 채 방식으로 코드 변경

    # 소수인지 아니지 판단하는 리스트 만들기
    prime_check_list = [True] * (n+1)
    prime_check_list[0] = prime_check_list[1] = False
    
    # 순회하면서 배수 지우기
    for murtiple in range(2, int(n ** 1/2)+1):
        for index in range(murtiple * murtiple, n+1, murtiple):
            if prime_check_list[index]: 
                prime_check_list[index] = False

    prime_count = sum(prime_check_list)

    return prime_count


    # 수 순회
    # for i in range(1, n+1):
    #     divisor_list = []
    #     for j in range(1, int((i+1) ** (1/2)) + 1):
    #         if i % j == 0:
    #             divisor_list.append(j)
    #             if j != i//j:
    #                 divisor_list.append(i//j)

    #         if len(divisor_list) == 3:
    #             break
            
    #     if len(divisor_list) == 2:
    #         prime_count += 1

    # 수 순회
    # for i in range(1, n+1):
    #     divisor_list = []
    #     for j in range(1, i+1):
    #         if i % j == 0:
    #             divisor_list.append(j)

    #         if len(divisor_list) == 3:
    #             break
            
    #     if len(divisor_list) == 2:
    #         prime_count += 1

    # return prime_count

    

a = solution(10)
print(a)