def solution(a, b):

    # 합 변수 초기화
    sum = 0

    # list 초기화
    list = [a, b]
    list.sort()
    
    # 수 오름차순 배열
    start, end = list

    # start ~ end 순회
    for i in range(start,end+1):
        sum += i

    return sum

a = solution(5, -3)
print(a)
