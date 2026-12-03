def solution(n):

    # 결과 초기화
    answer = ''

    # 반복되는 문자
    # chracter_list = ['수', '박']

    # n 만큼 반복
    for i in range(n):
        if i % 2 == 0:
            answer += '수'
        else:
            answer += '박'

    return answer

a = solution(1)
print(a)