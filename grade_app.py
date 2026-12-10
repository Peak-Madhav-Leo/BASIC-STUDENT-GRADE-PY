
import streamlit as st

st.title("Student Grade Manager")
st.write("Add students and manage their grades.")


def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Store students across Streamlit reruns
if "students" not in st.session_state:
    st.session_state.students = []


# Student entry form
st.subheader("Add a Student")


st.subheader("Add a Student")

with st.form("student_form", clear_on_submit=True):

    name = st.text_input("Student Name")

    mark = st.number_input(
        "Student Mark",
        min_value=0,
        max_value=100,
        step=1
    )

    submitted = st.form_submit_button("Add Student")

    if submitted:

        if not name.strip():
            st.error("Please enter a student name.")

        else:
            grade = get_grade(mark)

            student = {
                "name": name.strip(),
                "mark": mark,
                "grade": grade
            }

            st.session_state.students.append(student)

            st.success(f"{name} added successfully!")


st.divider()

st.subheader("Student Records")

if st.session_state.students:

    st.write(
        f"Total Students: {len(st.session_state.students)}"
    )

    st.table(st.session_state.students)

else:
    st.info("No students added yet. Add your first student above.")


# Class Statistics

st.divider()

st.subheader("Class Statistics")

if st.session_state.students:

    marks = [
        student["mark"]
        for student in st.session_state.students
    ]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    col1, col2, col3 = st.columns(3)

    col1.metric("Average", f"{average:.1f}")
    col2.metric("Highest", highest)
    col3.metric("Lowest", lowest)

else:
    st.info("Statistics will appear after adding students.")
