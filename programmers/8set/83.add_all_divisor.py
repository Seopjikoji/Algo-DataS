def solution(n):

    # result, 정답 모두 다 더했을 때 결과 변수 초기화
    result = 0

    # 제곱근까지만 이하까지만 순회
    for i in range(1, int(n ** (1/2)) + 1):
        if n % i == 0:
            result += i
            if i != n // i:
                result += n // i

    return result

a = solution(12)
print(a)