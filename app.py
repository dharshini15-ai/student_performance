import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Student Performance Analysis",
    page_icon="🎓",
    layout="wide"
)

if "students" not in st.session_state:
    st.session_state.students = []

st.title("🎓 Student Performance Analysis System")
st.write("Manage student marks and analyse academic performance.")

st.divider()

st.sidebar.title("Navigation")
menu = st.sidebar.selectbox(
    "Choose an option",
    ["Dashboard", "Add Student", "View Students", "Performance Analysis"]
)

def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"

if menu == "Dashboard":

    st.header("📊 Dashboard")

    students = st.session_state.students

    total_students = len(students)

    if total_students > 0:
        average = sum(
            s["Percentage"] for s in students
        ) / total_students

        passed = sum(
            1 for s in students if s["Status"] == "Pass"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Students", total_students)
        col2.metric("Average Percentage", f"{average:.2f}%")
        col3.metric("Students Passed", passed)

        st.subheader("Recent Student Records")
        st.dataframe(pd.DataFrame(students), use_container_width=True)

    else:
        st.info("No student records available. Add a student first.")

elif menu == "Add Student":

    st.header("➕ Add Student Details")

    with st.form("student_form"):

        name = st.text_input("Student Name")
        roll = st.text_input("Roll Number")
        department = st.selectbox(
            "Department",
            ["Computer Science", "Information Technology",
             "Commerce", "Mathematics", "Other"]
        )

        st.subheader("Enter Subject Marks")

        col1, col2 = st.columns(2)

        with col1:
            tamil = st.number_input("Tamil", 0, 100, 0)
            english = st.number_input("English", 0, 100, 0)
            maths = st.number_input("Mathematics", 0, 100, 0)

        with col2:
            science = st.number_input("Science", 0, 100, 0)
            computer = st.number_input("Computer Science", 0, 100, 0)

        submitted = st.form_submit_button("Save Student")

        if submitted:

            if not name.strip() or not roll.strip():
                st.error("Please enter student name and roll number.")

            elif any(s["Roll Number"] == roll.strip()
                     for s in st.session_state.students):
                st.error("This roll number already exists.")

            else:
                total = (
                    tamil + english + maths +
                    science + computer
                )

                percentage = total / 5

                status = "Pass" if min(
                    tamil, english, maths, science, computer
                ) >= 35 else "Fail"

                grade = calculate_grade(percentage)

                student = {
                    "Name": name,
                    "Roll Number": roll,
                    "Department": department,
                    "Tamil": tamil,
                    "English": english,
                    "Mathematics": maths,
                    "Science": science,
                    "Computer": computer,
                    "Total": total,
                    "Percentage": round(percentage, 2),
                    "Grade": grade,
                    "Status": status
                }

                st.session_state.students.append(student)

                st.success("Student details saved successfully!")

elif menu == "View Students":

    st.header("👨‍🎓 Student")

    students = st.session_state.students

    if students:
        df = pd.DataFrame(students)

        st.dataframe(
            df,
            use_container_width=True
        )

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Student Records",
            csv,
            "student_records.csv",
            "text/csv"
        )

    else:
        st.warning("No student records found.")

elif menu == "Performance Analysis":

    st.header("📈 Student Performance Analysis")

    students = st.session_state.students

    if students:

        df = pd.DataFrame(students)

        st.subheader("Percentage Comparison")

        chart_data = df.set_index("Name")[["Percentage"]]

        st.bar_chart(chart_data)

        st.subheader("Grade Distribution")

        grade_count = df["Grade"].value_counts()

        st.bar_chart(grade_count)

        st.subheader("Top Performing Students")

        top_students = df.sort_values(
            by="Percentage",
            ascending=False
        )

        st.dataframe(
            top_students[["Name", "Roll Number",
                          "Percentage", "Grade"]],
            use_container_width=True
        )

        average = df["Percentage"].mean()

        st.success(
            f"Overall Class Average: {average:.2f}%"
        )

    else:
        st.info("Add student records to view performance analysis.")