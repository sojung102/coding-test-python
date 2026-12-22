# 문제: 두 정수 사이의 합
# 난이도: Lv.1
# 풀이 날짜: 2026-12-21

def solution(a, b):
    answer = 0
    for i in range(min(a,b), max(a,b)+1, 1):
        answer += i
    return answer


# 배운 내용
#- range에 min(), max() 값으로 'a와 b의 대소관계는 정해져있지 않습니다.' 조건 해결
