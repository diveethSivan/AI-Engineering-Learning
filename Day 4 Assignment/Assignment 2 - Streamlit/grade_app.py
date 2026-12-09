import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="🎓",
    layout="wide"
)

st.markdown("""
<style>
    .stApp {
        background-color: #1C1F23;
    }

    [data-testid="stHeader"] {
        background-color: #1C1F23;
    }

    [data-testid="stForm"] {
        background-color: #292D32;
        border: 1px solid #42464D;
        border-radius: 12px;
        padding: 20px;
    }

    /* Add Student Button */
    .stFormSubmitButton button {
        background-color: #B87333;
        color: #171717;
        border-radius: 8px;
        border: none;
        font-weight: 600;
    }

    .stFormSubmitButton button:hover {
        background-color: #D8B08C;
        color: #171717;
    }

    /* Common Metric Styling */
    [data-testid="stMetric"] {
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #42464D;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
    }

    /* Average Card */
    .st-key-average_card [data-testid="stMetric"] {
        background-color: #352B23;
        border-left: 5px solid #B87333;
    }

    /* Highest Card */
    .st-key-highest_card [data-testid="stMetric"] {
        background-color: #23352C;
        border-left: 5px solid #86D9A5;
    }

    /* Lowest Card */
    .st-key-lowest_card [data-testid="stMetric"] {
        background-color: #38302B;
        border-left: 5px solid #E5AE82;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="
    background-color: #292D32;
    padding: 25px;
    border-radius: 12px;
    margin-bottom: 25px;
    border-bottom: 4px solid #B87333;
">
<h1 style="color: #FFFFFF; margin: 0;">
🎓 Student Grade Manager
</h1>
<p style="color: #D8B08C; margin: 0; font-size: 16px;">
Student Performance & Academic Dashboard
</p>
</div>
""", unsafe_allow_html=True)

def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "E"
    
def grade_color(grade):
    colors = {
        "A": "background-color: #203E30; color: #86EFAC;",
        "B": "background-color: #253B50; color: #93C5FD;",
        "C": "background-color: #42391F; color: #FDE68A;",
        "D": "background-color: #4A3020; color: #FDBA74;",
        "E": "background-color: #482629; color: #FCA5A5;"
    }

    return colors.get(grade, "") + "font-weight: bold;"

with st.form("add_student",clear_on_submit=True):
    name = st.text_input("Student Name",placeholder="Enter student name")
    mark = st.number_input("Mark", min_value=0, max_value=100,value=None,placeholder="Enter a mark between 0 and 100")
    submitted = st.form_submit_button("Add Student")


if "students" not in st.session_state:
    st.session_state.students = []

if submitted:
    
    if not name.strip():
        st.error("Invalid name. Please enter a valid name.")
    elif mark is None:
        st.error("Invalid mark. Please enter a valid number.")
    else:
        student = {
            "Name": name,
            "Mark": mark,
            "Grade": get_grade(mark)
        }
        st.session_state.students.append(student)
        st.success(f"Student {name} added successfully with mark {mark} and grade {get_grade(mark)}.")


if st.session_state.students:
    df = pd.DataFrame(st.session_state.students)
    styled_df = df.style.map(grade_color, subset=["Grade"])

    st.dataframe(
    styled_df,
    hide_index=True,
    width="stretch",
    column_config={
        "Name": st.column_config.TextColumn(
            "Student Name",
            alignment="left"
        ),
        "Mark": st.column_config.NumberColumn(
            "Mark",
            alignment="center"
        ),
        "Grade": st.column_config.TextColumn(
            "Grade",
            alignment="center"
        )
    }
)

    marks = [student["Mark"] for student in st.session_state.students]
    average_mark = sum(marks) / len(marks)
    highest_mark = max(marks)
    lowest_mark = min(marks)

    st.subheader("Class Statistics")

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(key="average_card"):
            st.metric("Average", f"{average_mark:.2f}")

    with col2:
        with st.container(key="highest_card"):
            st.metric("Highest", highest_mark)

    with col3:
        with st.container(key="lowest_card"):
            st.metric("Lowest", lowest_mark)