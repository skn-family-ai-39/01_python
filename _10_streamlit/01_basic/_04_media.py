import streamlit as st
from pathlib import Path

st.title("Media")

st.header("Image")

# 서버의 이미지 
# - 실행 위치와 상관없이 앱 파일 옆의 cat.jpg 찾기
st.image(Path(__file__).parent / "cat.jpg", caption="냥냥냥냥냥")

# 웹 이미지
if st.checkbox("외부 URL 이미지 표시"):
    st.image("https://search.pstatic.net/common/?src=http%3A%2F%2Fblogfiles.naver.net%2FMjAyNjExMDVfMTIg%2FMDAxNzkzODc2MzExNzU1.mqW2xpOT1x6kKaGDkZ2gL5iZhVkbKHx028u_Y2goEsog.g38-ps4-KqOGsmdt-f1ilcMkYFUSDlAN6LiOUs7lEJkg.GIF%2F20261105_191538%25281%2529.gif&type=sc960_832_gif")