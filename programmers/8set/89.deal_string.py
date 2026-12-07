def solution(s):

    # 정답
    answer = False

    # 길이가 4 혹은 6인지 판단, 숫자인지 판단
    if (len(s) == 4 or len(s) == 6) and s.isdigit():
        answer = True

    return answer

a = solution('1234')
print(a)