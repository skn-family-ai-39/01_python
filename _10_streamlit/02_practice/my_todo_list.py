# my_todo_list.py

# streamlit, 파일 입출력 등을 이용해서
# Todo list 바이브 코딩 해보기

# - 입력된 내용(할 일 목록)을 파일에 저장
# - 서버를 킬 때 "할 일 목록"이 저장된 파일을 다시 읽어옴



import streamlit as st
import json
import base64
import random

from pathlib import Path
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from uuid import uuid4


# ==========================================
# 1. 기본 설정
# ==========================================

st.set_page_config(
    page_title="My Winter Planner",
    page_icon="❄️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

BASE_DIR = Path(__file__).parent

TODO_FILE = BASE_DIR / "todos.json"
ROUTINE_FILE = BASE_DIR / "routines.json"

today = datetime.now(ZoneInfo("Asia/Seoul")).date()
tomorrow = today + timedelta(days=1)

TODAY = str(today)
TOMORROW = str(tomorrow)

weekdays = ["월", "화", "수", "목", "금", "토", "일"]


# ==========================================
# 2. 크레파스 크리스마스 배경
# ==========================================

def create_winter_background():

    random.seed(39)

    snow = ""

    # 배경 전체에 눈송이 생성
    for _ in range(100):

        x = random.randint(0, 1600)
        y = random.randint(0, 1000)
        r = random.uniform(1, 3.5)
        opacity = random.uniform(0.2, 0.8)

        snow += (
            f'<circle cx="{x}" cy="{y}" '
            f'r="{r}" fill="white" '
            f'opacity="{opacity}"/>'
        )

    tree = """
        <g fill="none"
           stroke="white"
           stroke-width="4"
           stroke-linecap="round"
           stroke-linejoin="round"
           filter="url(#crayon)">

            <path d="
                M150 45
                L95 125 L120 120
                L60 210 L95 200
                L20 310
                Q150 295 280 310
                L205 200 L240 210
                L180 120 L205 125 Z
            "/>

            <path d="M135 310 V355 H165 V310"/>

            <path d="M95 125 Q150 155 205 125"/>
            <path d="M60 210 Q150 255 240 210"/>
            <path d="M25 300 Q150 345 275 300"/>

            <path d="
                M150 0 L157 17 L176 17
                L161 29 L167 47 L150 36
                L133 47 L139 29 L124 17
                L143 17 Z
            "/>

            <path d="M0 370 Q75 350 150 370 T300 370"/>

            <circle cx="150" cy="95" r="6"/>
            <circle cx="120" cy="180" r="6"/>
            <circle cx="180" cy="180" r="6"/>
            <circle cx="85" cy="265" r="6"/>
            <circle cx="150" cy="275" r="6"/>
            <circle cx="215" cy="265" r="6"/>

        </g>
    """

    svg = f"""
    <svg xmlns="http://www.w3.org/2000/svg"
         viewBox="0 0 1600 1000">

        <defs>
            <filter id="crayon">
                <feTurbulence
                    type="fractalNoise"
                    baseFrequency="0.12"
                    numOctaves="3"
                    result="noise"/>
                <feDisplacementMap
                    in="SourceGraphic"
                    in2="noise"
                    scale="4"/>
            </filter>
        </defs>

        {snow}

        <g transform="translate(20, 700) scale(0.7)"
           opacity="0.85">
            {tree}
        </g>

        <g transform="translate(1340, 640) scale(0.8)"
           opacity="0.9">
            {tree}
        </g>

        <g transform="translate(80, 600) scale(0.35)"
           opacity="0.5">
            {tree}
        </g>

        <g transform="translate(1260, 800) scale(0.4)"
           opacity="0.5">
            {tree}
        </g>

    </svg>
    """

    return base64.b64encode(
        svg.encode("utf-8")
    ).decode("utf-8")


background = create_winter_background()


# ==========================================
# 3. CSS 디자인
# ==========================================

st.markdown(
    f"""
    <style>

    /* 전체 배경 */

    .stApp {{
        background-color: #DCEEF8;

        background-image:
            url("data:image/svg+xml;base64,{background}"),
            linear-gradient(
                135deg,
                #EAF6FC 0%,
                #DCEEF8 50%,
                #C5DFF2 100%
            );

        background-size: 100% 100%, cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}

    [data-testid="stHeader"] {{
        background: transparent;
    }}

    /* 화면 너비 및 여백 */

    .block-container {{
        max-width: 1180px;
        padding-top: 2.8rem;
        padding-bottom: 2rem;
    }}

    /* 글자 색상 */

    .stApp,
    h1, h2, h3, p, label {{
        color: #294B63;
    }}

    /* 작성자 */

    .author {{
        position: fixed;
        top: 58px;
        right: 30px;
        z-index: 999;
        color: #52758D;
        font-size: 13px;
        font-weight: 600;
    }}

    /* 메인 제목 */

    .main-title {{
        text-align: center;
        font-size: 42px;
        font-weight: 800;
        letter-spacing: -1.5px;
        color: #294B63;
        margin-bottom: 4px;
    }}

    .subtitle {{
        text-align: center;
        font-size: 14px;
        color: #52758D;
        margin-bottom: 8px;
    }}

    .today-date {{
        text-align: center;
        font-size: 15px;
        color: #52758D;
        margin-bottom: 24px;
    }}

    /* 반투명 흰색 카드 */

    div[data-testid="stVerticalBlockBorderWrapper"],
    div[data-testid="stVerticalBlock"][style*="border"],
    div[data-testid="stLayoutWrapper"] > div[style*="border"],
    div.st-key-progress_panel,
    div.st-key-routine_panel,
    div.st-key-todo_panel {{
        background-color: rgba(255,255,255,0.85);
        border: 1px solid rgba(255,255,255,0.9);
        border-radius: 20px;
        box-shadow: 0 5px 20px rgba(50,90,120,0.05);
    }}

    /* 통계 카드 */

    [data-testid="stMetric"] {{
        background: #F0F7FC;
        padding: 12px 18px;
        border-radius: 14px;
        text-align: center;
    }}

    [data-testid="stMetricValue"] {{
        color: #294B63;
        font-size: 30px;
    }}

    /* 제목 크기 */

    h2 {{
        font-size: 24px !important;
    }}

    h3 {{
        font-size: 20px !important;
    }}

    /* 입력창 */

    .stTextInput input {{
        background-color: #F8FCFF;
        color: #294B63;
        border-radius: 10px;
    }}

    /* 버튼 */

    .stButton > button,
    .stFormSubmitButton > button {{
        background-color: #F5FAFF;
        color: #294B63;
        border: 1px solid #C3DCEB;
        border-radius: 10px;
        font-size: 13px;
        transition: all 0.2s;
    }}

    .stButton > button:hover,
    .stFormSubmitButton > button:hover {{
        background-color: #D5EAF8;
        border-color: #8CB6D3;
        color: #294B63;
    }}

    /* 체크박스 */

    [data-testid="stCheckbox"] {{
        padding: 3px 0;
    }}

    /* 진행률 */

    [data-testid="stProgress"] div[role="progressbar"] > div {{
        background-color: #8CB6D3 !important;
    }}

    /* 설정 영역 */

    [data-testid="stExpander"] {{
        background-color: rgba(245,250,255,0.7);
        border-radius: 12px;
    }}

    /* 구분선 */

    hr {{
        margin-top: 12px !important;
        margin-bottom: 12px !important;
        border-color: #D8E8F2;
    }}

    /* 하단 */

    .footer {{
        text-align: center;
        color: #52758D;
        font-size: 12px;
        padding: 30px 0 10px 0;
        letter-spacing: 0.5px;
    }}

    /* 모바일 화면 */

    @media (max-width: 768px) {{

        .main-title {{
            font-size: 30px;
        }}

        .author {{
            position: static;
            text-align: right;
            margin-bottom: 12px;
        }}

        .block-container {{
            padding-top: 2rem;
            padding-left: 1rem;
            padding-right: 1rem;
        }}

    }}

    </style>
    """,
    unsafe_allow_html=True
)


# ==========================================
# 4. 파일 입출력
# ==========================================

def load_data(file_path):

    try:

        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        if not isinstance(data, list):
            raise ValueError("잘못된 데이터 형식")

        return data

    except FileNotFoundError:
        return []

    except (OSError, json.JSONDecodeError, ValueError):
        st.error(f"{file_path.name} 파일을 읽지 못했습니다.")
        st.stop()


def save_data(file_path, data):

    try:

        temp_file = file_path.with_suffix(".tmp")

        with open(temp_file, "w", encoding="utf-8") as f:

            json.dump(
                data,
                f,
                ensure_ascii=False,
                indent=4
            )

        temp_file.replace(file_path)

    except OSError:
        st.error("파일 저장에 실패했습니다.")
        st.stop()


# ==========================================
# 5. 데이터 불러오기
# ==========================================

todos = load_data(TODO_FILE)
routines = load_data(ROUTINE_FILE)


# 기존 데이터와 호환

todo_changed = False
routine_changed = False

for todo in todos:

    defaults = {
        "id": uuid4().hex,
        "date": TODAY,
        "done": False
    }

    for key, value in defaults.items():

        if key not in todo:
            todo[key] = value
            todo_changed = True


for routine in routines:

    defaults = {
        "id": uuid4().hex,
        "completed_date": None
    }

    for key, value in defaults.items():

        if key not in routine:
            routine[key] = value
            routine_changed = True


if todo_changed:
    save_data(TODO_FILE, todos)

if routine_changed:
    save_data(ROUTINE_FILE, routines)


# ==========================================
# 6. 상단 제목
# ==========================================

st.markdown(
    '<div class="author">SKN 39기 조영남</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="main-title">❄ My Winter Planner</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    '오늘의 작은 실천, 내일의 성장.'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    f"""
    <div class="today-date">
        {today.year}년 {today.month}월 {today.day}일
        {weekdays[today.weekday()]}요일
    </div>
    """,
    unsafe_allow_html=True
)


# ==========================================
# 7. 오늘의 진행 상황
# ==========================================

def show_progress():

    today_todos = [
        todo for todo in todos
        if todo["date"] == TODAY
    ]

    routine_completed = sum(
        routine["completed_date"] == TODAY
        for routine in routines
    )

    todo_completed = sum(
        todo["done"]
        for todo in today_todos
    )

    total = len(routines) + len(today_todos)

    completed = routine_completed + todo_completed

    progress = completed / total if total else 0

    with st.container(
        border=True,
        key="progress_panel"
    ):

        st.subheader("Today's Progress")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("전체 할 일", total)
        col2.metric("진행 중", total - completed)
        col3.metric("완료", completed)
        col4.metric("달성률", f"{progress:.0%}")

        st.progress(progress)

        if total and completed == total:

            st.success("오늘의 모든 할 일을 완료했습니다!")

        elif total:

            st.caption(
                f"오늘의 목표까지 "
                f"{total - completed}개 남았습니다."
            )

        else:

            st.caption("오늘의 할 일을 등록해 보세요.")


# ==========================================
# 8. Daily Routine
# ==========================================

def show_routines():

    with st.container(
        border=True,
        key="routine_panel"
    ):

        st.subheader("Daily Routine")
        st.caption("매일 반복하는 나와의 약속")

        completed_count = sum(
            routine["completed_date"] == TODAY
            for routine in routines
        )

        st.caption(
            f"오늘의 루틴: "
            f"{completed_count} / {len(routines)}"
        )

        st.progress(
            completed_count / len(routines)
            if routines else 0
        )

        st.divider()

        if not routines:

            st.info("등록된 루틴이 없습니다.")

        for routine in routines:

            routine_id = routine["id"]

            is_completed = (
                routine["completed_date"] == TODAY
            )

            checked = st.checkbox(
                routine["task"],
                value=is_completed,
                key=f"routine_{routine_id}_{TODAY}"
            )

            if checked != is_completed:

                routine["completed_date"] = (
                    TODAY if checked else None
                )

                save_data(ROUTINE_FILE, routines)
                st.rerun()

        st.divider()

        # 루틴 설정

        with st.expander("⚙ 매일 해야 하는 일 설정"):

            with st.form(
                "routine_add_form",
                clear_on_submit=True
            ):

                new_routine = st.text_input(
                    "새로운 루틴",
                    placeholder="예: 아침 수영하기"
                )

                submitted = st.form_submit_button(
                    "+ 루틴 추가",
                    use_container_width=True
                )

                if submitted:

                    if new_routine.strip():

                        routines.append({
                            "id": uuid4().hex,
                            "task": new_routine.strip(),
                            "completed_date": None
                        })

                        save_data(ROUTINE_FILE, routines)
                        st.rerun()

                    else:

                        st.warning("루틴을 입력해주세요.")

            for routine in routines:

                routine_id = routine["id"]

                st.divider()

                st.text(routine["task"])

                col1, col2 = st.columns(2)

                if col1.button(
                    "수정",
                    key=f"routine_edit_{routine_id}",
                    use_container_width=True
                ):

                    st.session_state["editing_routine"] = (
                        routine_id
                    )

                if col2.button(
                    "삭제",
                    key=f"routine_delete_{routine_id}",
                    use_container_width=True
                ):

                    routines.remove(routine)

                    save_data(ROUTINE_FILE, routines)
                    st.rerun()

                if st.session_state.get(
                    "editing_routine"
                ) == routine_id:

                    with st.form(
                        f"routine_edit_form_{routine_id}"
                    ):

                        edited = st.text_input(
                            "루틴 수정",
                            value=routine["task"]
                        )

                        save_col, cancel_col = st.columns(2)

                        save = save_col.form_submit_button(
                            "저장"
                        )

                        cancel = cancel_col.form_submit_button(
                            "취소"
                        )

                        if save:

                            if edited.strip():

                                routine["task"] = edited.strip()

                                save_data(
                                    ROUTINE_FILE,
                                    routines
                                )

                                st.session_state[
                                    "editing_routine"
                                ] = None

                                st.rerun()

                            else:

                                st.warning("내용을 입력해주세요.")

                        if cancel:

                            st.session_state[
                                "editing_routine"
                            ] = None

                            st.rerun()

        st.caption(
            "❄ 날짜가 바뀌면 완료 상태가 초기화됩니다."
        )


# ==========================================
# 9. 일반 할 일 추가
# ==========================================

def add_todo():

    with st.form(
        "todo_add_form",
        clear_on_submit=True
    ):

        new_task = st.text_input(
            "새로운 할 일",
            placeholder="무엇을 해야 하나요?"
        )

        date_col, button_col = st.columns([2, 1])

        task_date = date_col.date_input(
            "수행 예정일",
            value=today
        )

        button_col.write("")

        submitted = button_col.form_submit_button(
            "+ 추가",
            use_container_width=True
        )

        if submitted:

            if new_task.strip():

                todos.append({
                    "id": uuid4().hex,
                    "task": new_task.strip(),
                    "done": False,
                    "date": str(task_date)
                })

                save_data(TODO_FILE, todos)
                st.rerun()

            else:

                st.warning("할 일을 입력해주세요.")


# ==========================================
# 10. 검색 및 필터링
# ==========================================

def filter_todos():

    date_filter = st.radio(
        "조회 날짜",
        ["오늘", "내일", "전체", "지난 일정"],
        horizontal=True,
        label_visibility="collapsed"
    )

    keyword = st.text_input(
        "검색",
        placeholder="할 일을 검색하세요.",
        label_visibility="collapsed"
    )

    status_filter = st.radio(
        "완료 상태",
        ["전체", "진행 중", "완료"],
        horizontal=True,
        label_visibility="collapsed"
    )

    result = []

    for todo in todos:

        # 날짜별 필터

        if date_filter == "오늘":

            if todo["date"] != TODAY:
                continue

        elif date_filter == "내일":

            if todo["date"] != TOMORROW:
                continue

        elif date_filter == "지난 일정":

            if todo["date"] >= TODAY:
                continue

        # 검색

        if keyword.strip().lower() not in todo["task"].lower():
            continue

        # 완료 여부

        if status_filter == "진행 중" and todo["done"]:
            continue

        if status_filter == "완료" and not todo["done"]:
            continue

        result.append(todo)

    # 날짜순, 미완료 우선 정렬

    result.sort(
        key=lambda todo: (
            todo["date"],
            todo["done"]
        )
    )

    return result


# ==========================================
# 11. 할 일 수정
# ==========================================

def edit_todo(todo):

    todo_id = todo["id"]

    with st.form(f"edit_form_{todo_id}"):

        edited_task = st.text_input(
            "할 일 수정",
            value=todo["task"]
        )

        edited_date = st.date_input(
            "예정일 수정",
            value=datetime.fromisoformat(
                todo["date"]
            ).date()
        )

        col1, col2 = st.columns(2)

        save = col1.form_submit_button(
            "저장",
            use_container_width=True
        )

        cancel = col2.form_submit_button(
            "취소",
            use_container_width=True
        )

        if save:

            if edited_task.strip():

                todo["task"] = edited_task.strip()
                todo["date"] = str(edited_date)

                save_data(TODO_FILE, todos)

                st.session_state["editing_todo"] = None

                st.rerun()

            else:

                st.warning("내용을 입력해주세요.")

        if cancel:

            st.session_state["editing_todo"] = None
            st.rerun()


# ==========================================
# 12. 개별 할 일 출력
# ==========================================

def show_todo_item(todo):

    todo_id = todo["id"]

    with st.container(border=True):

        checked = st.checkbox(
            todo["task"],
            value=todo["done"],
            key=f"todo_check_{todo_id}"
        )

        if checked != todo["done"]:

            todo["done"] = checked

            save_data(TODO_FILE, todos)
            st.rerun()

        # 날짜 표시

        if todo["date"] == TODAY:
            date_label = "오늘"

        elif todo["date"] == TOMORROW:
            date_label = "내일"

        elif todo["date"] < TODAY:
            date_label = "지난 일정"

        else:
            date_label = "예정"

        st.caption(
            f"{todo['date']} · {date_label}"
        )

        col1, col2, col3 = st.columns([2, 1, 1])

        # 내일로 미루기

        if col1.button(
            "내일로 →",
            key=f"delay_{todo_id}",
            use_container_width=True,
            disabled=(
                todo["done"]
                or todo["date"] >= TOMORROW
            )
        ):

            todo["date"] = TOMORROW

            save_data(TODO_FILE, todos)
            st.rerun()

        # 수정

        if col2.button(
            "수정",
            key=f"edit_{todo_id}",
            use_container_width=True
        ):

            st.session_state["editing_todo"] = todo_id

        # 삭제

        if col3.button(
            "삭제",
            key=f"delete_{todo_id}",
            use_container_width=True
        ):

            todos.remove(todo)

            save_data(TODO_FILE, todos)
            st.rerun()

        # 수정 화면

        if st.session_state.get(
            "editing_todo"
        ) == todo_id:

            edit_todo(todo)


# ==========================================
# 13. To-do List 영역
# ==========================================

def show_todos():

    with st.container(
        border=True,
        key="todo_panel"
    ):

        st.subheader("To-do List")
        st.caption("오늘의 목표를 하나씩 이루어 가세요.")

        add_todo()

        st.divider()

        filtered = filter_todos()

        st.caption(f"할 일 {len(filtered)}개")

        if not filtered:

            st.info("조건에 해당하는 할 일이 없습니다.")

        for todo in filtered:

            show_todo_item(todo)


# ==========================================
# 14. 최종 화면 배치
# ==========================================

# 상단 진행률

show_progress()

st.write("")

# 좌우 2단 레이아웃

left, right = st.columns(
    [1, 1.5],
    gap="large"
)

# 왼쪽: 매일 해야 하는 일

with left:

    show_routines()

# 오른쪽: 일반 할 일

with right:

    show_todos()


# ==========================================
# 15. 새로고침 및 하단
# ==========================================

st.write("")

col1, col2, col3 = st.columns([2, 1, 2])

with col2:

    if st.button(
        "새로고침",
        use_container_width=True
    ):

        st.rerun()

st.markdown(
    """
    <div class="footer">
        ❄ Merry Christmas · Keep Growing ❄
        <br><br>
        My Winter Planner
        <br>
        Designed by SKN 39기 조영남
    </div>
    """,
    unsafe_allow_html=True
)

