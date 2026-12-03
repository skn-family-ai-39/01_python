# [튜터의 따뜻한 응원 한마디 🌱]
# 처음이어도 괜찮아요! 차근차근 코드를 채워 멋진 결과물을 확인해 봐요.
# 1) 첫째 줄에서 이름을 읽어 보세요.
name = input()
# 2) 둘째 줄에서 문구를 읽어 보세요.
phrase = input()
pyosik = '#' * len(phrase)
# 3) 안내문, 글자 수, 표식을 담을 결과를 완성해 보세요.
# TODO: 입력한 문자열을 이용해 출력할 내용을 만드세요.
result = f'''안내: {name} / {phrase} 
글자 수: {len(phrase)}
표식: {pyosik}'''
# 4) 완성한 결과를 출력해 보세요.
print(result)
