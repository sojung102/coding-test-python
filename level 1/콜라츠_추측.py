# 문제: 콜라츠 추측
# 난이도: Lv.1
# 풀이 날짜: 2026-12-29

def solution(num):
    count = 0
    while num != 1:
        if count == 500:
            return -1
        else: 
            if num % 2 == 0:    #짝수인 경우
                num = num // 2
                count += 1
            else:               #홀수인 경우
                num = (num * 3 ) + 1
                count += 1
    return count


# 배운 내용
#- while문의 반복 조건과 종료 조건 구분하기
#- 반복문 종료 후 최종 결과값 반환하기