def solution(arr):

    # 결과 초기화
    result = [arr[0]]

    # 최근 숫자
    recent_num = arr[0]

    # 순회하면서 숫자가 다르면 통합
    for index in range(1, len(arr)):
        if recent_num != arr[index]:
            recent_num = arr[index]
            result.append(arr[index])

    return result

a = solution([1, 1, 3, 3, 0, 1, 1])