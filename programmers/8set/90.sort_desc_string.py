def solution(s):

    # 문자열 내림차순 배열
    s = ''.join(sorted(s, reverse=True))
    return s

a = solution("ZbcYdefg")
print(a)