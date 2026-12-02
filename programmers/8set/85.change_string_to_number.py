def solution(s):

    # 부호 변수(양수로 놓기)
    sign = 1

    # 부호 판단하여 곱할 수 정하기
    if s[0] == '-':
        sign = -1
        s = s[1:]
    elif s[0] == '+':
        s = s[1:]

    # 숫자 리턴
    return sign * int(s)

a = solution('-1234')

        

