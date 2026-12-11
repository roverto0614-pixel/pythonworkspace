# 숫자형 자료형
print(5) 
print(-10) 
print(3.14) 
print(1000)
print(5+3)
print(2*8)
print(3*(3+1))

# 문자형 자료형
print('풍선')
print("나비")
print("ㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋ")
print("ㅋ"*9)

# boolean 자료형
# 참 / 거짓
print(5 > 10)
print(5 < 10)
print(True)
print(False)
print(not True)
print(not False)
print(not (5 >10))

#변수 : 어떤값을 저장하는 공간
# 애완동물을 소개해주세요.
# 아래 내용처럼 주체의 이름을 하드코딩 시켜놓으면 나중에 변경사항이 생겼을때 일일이 다 바꿔줘야하는 문제가 발생함
print("우리집 강아지의 이름은 연탄이예요")
print("연탄이는 4살이며, 산책을 아주 좋아해요")
print("연탄이는 어른일까요? True")
# 변수는 이러한 문제를 해결이 가능함
# 변수를 사용해서 위의 문장을 변형해보자
animal = "강아지"
name = "연탄이"
age = 4
hobby = "산책"
is_adult = age >= 3
print("우리집 " + animal + "의 이름은 "+ name +"예요")
print(name + "는 "+ str(age) +"살이며, "+ hobby +"을 아주 좋아해요")
print(name + "는 어른일까요?" + str(is_adult))

## 깃허브테스트
print("깃허브테스트")