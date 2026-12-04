def solution(seoul):

    # seoul 에서 'kim' 찾기, 원시적으로 for 문도 생각할 수 있음
    index = seoul.index('Kim')

    return f'김서방은 {index}에 있다'

a = solution(["Jane", "Kim"])
print(a)
