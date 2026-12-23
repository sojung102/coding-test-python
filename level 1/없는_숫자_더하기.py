# 문제: 없는 숫자 더하기
# 난이도: Lv.1
# 풀이 날짜: 2026-12-23

def solution(numbers):
    answer = 0
    #numbers 배열 하나씩 확인
    for i in range(10):
        if i not in numbers:        #0~9 사이에 없는 숫자인지 검사
            answer += i             #없는 경우 누적합
    return answer


# 배운 내용
#- 접근법:
# numbers 에 있는 숫자를 검사해서 구하는 접근 x => numbers에 없는 숫자를 0~9까지의 숫자를 기준으로 검사하고 없는 숫자를 누적합으로 구하면 쉬움
#- not in 을 사용해서 리스트에 특정값이 존재하지 않은지 확인함

