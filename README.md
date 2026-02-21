# ITS-prototype

#  Intelligent Timetable Generator

A simple and lightweight timetable generator built with **Streamlit**. Enter your subjects and periods, and get a randomized weekly timetable instantly.

> Created by **Yogesh**

---

##  Features

- Input any number of normal subjects with custom periods per week
- Support for **4-consecutive-period subjects** (e.g., lab sessions)
- Fixed break slot at **12:40 – 1:40** every day
- Empty slots are automatically filled with **Library**
- Download the generated timetable as a **CSV file**

---

##  Tech Stack

- [Streamlit](https://streamlit.io/) — Web UI
- [Pandas](https://pandas.pydata.org/) — Timetable data handling
- [Random](https://docs.python.org/3/library/random.html) — Randomized scheduling

---

## 📖 How to Use

### Step 1 — Normal Subjects
- Enter the number of normal subjects
- For each subject, provide the **name** and **number of periods per week**

### Step 2 — 4-Consecutive Subjects
- Enter the number of lab/4-consecutive subjects
- Provide the name for each — these will be scheduled as **4 back-to-back periods** on a single day

### Step 3 — Generate
- Click **Generate Timetable**
- View the timetable on screen
- Click **Download Timetable as CSV** to save it

---

## 🕐 Timetable Structure

| Period | Time |
|--------|------|
| 1 | 9:10 – 10:00 |
| 2 | 10:00 – 10:50 |
| 3 | 11:00 – 11:50 |
| 4 | 11:50 – 12:40 |
| **Break** | **12:40 – 1:40** |
| 5 | 1:40 – 2:30 |
| 6 | 2:30 – 3:15 |
| 7 | 3:15 – 4:00 |
| 8 | 4:00 – 4:45 |

- **Days:** Monday to Friday
- **Total periods per day:** 8 (excluding break)

---

##  Notes

- Each 4-consecutive subject appears **only once per week**
- 4-consecutive periods are placed fully **before or after the break** (never split across it)
- Any unfilled slots are labeled as **Library**
- All subject names must be filled before generating

---

##  License

This project is open for educational and personal use.

---
