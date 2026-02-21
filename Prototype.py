import streamlit as st
import pandas as pd
import random

# -----------------------------
# Helper function to generate timetable
# -----------------------------
def generate_timetable(subjects, periods_per_subject, four_consec_subjects):
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
    periods_per_day = 9  # total periods including break

    # Time slots with fixed break
    times = [
        '9:10-10:00', '10:00-10:50', '11:00-11:50', '11:50-12:40',
        '12:40-1:40',  # Break
        '1:40-2:30', '2:30-3:15', '3:15-4:00', '4:00-4:45'
    ]

    break_idx = 4  # break index

    timetable = {day: [''] * periods_per_day for day in days}

    # Flatten normal subjects
    normal_subject_list = []
    for sub, count in periods_per_subject.items():
        normal_subject_list.extend([sub] * count)

    # Assign 4 consecutive subjects
    four_consec_subjects_copy = four_consec_subjects.copy()
    if four_consec_subjects_copy:
        assigned_days = random.sample(days, k=len(four_consec_subjects_copy))
        four_assignment = dict(zip(assigned_days, four_consec_subjects_copy))
    else:
        four_assignment = {}

    for day in days:
        day_schedule = [''] * periods_per_day
        day_schedule[break_idx] = 'Break'
        available_slots = [i for i in range(periods_per_day) if i != break_idx]
        random.shuffle(available_slots)

        # Assign 4 consecutive subject
        if day in four_assignment:
            four_sub = four_assignment[day]

            possible_starts = [
                i for i in range(periods_per_day - 3)
                if i + 3 < break_idx or i > break_idx
            ]

            if possible_starts:
                start_idx = random.choice(possible_starts)
                for i in range(4):
                    day_schedule[start_idx + i] = four_sub
                    if four_sub in normal_subject_list:
                        normal_subject_list.remove(four_sub)

        # Fill remaining slots
        for idx in available_slots:
            if day_schedule[idx] == '':
                if normal_subject_list:
                    sub = random.choice(normal_subject_list)
                    day_schedule[idx] = sub
                    normal_subject_list.remove(sub)
                else:
                    day_schedule[idx] = 'Library'

        timetable[day] = day_schedule

    return pd.DataFrame(timetable, index=times)


# -----------------------------
# Streamlit App
# -----------------------------
st.title("Intelligent Timetable Generator")
st.write("Created by **Yogesh**")

st.header("Step 1: Input Normal Subjects")
num_subjects = st.number_input(
    "Number of normal subjects:",
    min_value=1,
    step=1,
    key="num_normal_subjects"
)

subjects = []
periods = {}
validation_error = False

for i in range(num_subjects):
    sub_name = st.text_input(
        f"Name of normal subject {i + 1}",
        key=f"normal_sub_{i}"
    )

    if sub_name.strip() == "":
        st.warning(f"Please enter a name for normal subject {i + 1}")
        validation_error = True

    subjects.append(sub_name)

    periods[sub_name] = st.number_input(
        f"Periods per week for {sub_name if sub_name else f'Subject {i + 1}'}:",
        min_value=1,
        step=1,
        key=f"period_{i}"
    )

st.header("Step 2: Input 4-Consecutive Subjects")
num_four_consec = st.number_input(
    "Number of 4-consecutive-period subjects:",
    min_value=0,
    step=1,
    key="num_four_consec"
)

four_consec_subjects = []

for i in range(num_four_consec):
    sub_name = st.text_input(
        f"Name of 4-consecutive-period subject {i + 1}",
        key=f"four_sub_{i}"
    )

    if sub_name.strip() == "":
        st.warning(f"Please enter a name for 4-consecutive subject {i + 1}")
        validation_error = True
    else:
        four_consec_subjects.append(sub_name)

# Generate button
if st.button("Generate Timetable"):
    if validation_error:
        st.error("Please fill in all subject names before generating the timetable.")
    else:
        df = generate_timetable(subjects, periods, four_consec_subjects)

        st.header("Generated Timetable")
        st.dataframe(df)

        # Download CSV
        csv = df.to_csv().encode('utf-8')
        st.download_button(
            label="Download Timetable as CSV",
            data=csv,
            file_name='timetable.csv',
            mime='text/csv'
        )

st.write("Notes:")
st.write("- Each day has a fixed break from 12:40–1:40.")
st.write("- Each 4-consecutive subject appears only once per week and is fully before or after the break.")
st.write("- Any remaining empty slots are labeled as 'Library'.")
