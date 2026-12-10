def solution(arr, divisor):

    # 정답 초기화
    result = []

    # arr 순회
    for num in arr:
        if num % divisor == 0:
            result.append(num)

    # 오름차순 배열
    result.sort()

    # 나누어 떨어지는 수가 없는지 체크
    if len(result) == 0:
        result.append(-1)


    return result

a = solution([3,2,6], 10)
print(a)