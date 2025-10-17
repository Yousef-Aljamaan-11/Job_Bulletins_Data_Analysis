import os
import re
import pandas as pd

folder_path = r"C:\Users\youal\OneDrive\Desktop\Data Analysis Task\cityofla\Job Bulletins"
all_files = [f for f in os.listdir(folder_path) if f.endswith(".txt")]


def extract_education_years(text):
    match = re.search(r"(\d+)\s+year", text, re.IGNORECASE)
    return match.group(1) + " years" if match else None

def extract_school_type(text):
    match = re.search(r"(High School|College|University|Bachelor|Master|PhD)", text, re.IGNORECASE)
    return match.group(1) if match else None

def extract_education_major(text):
    match = re.search(r"major in\s+([A-Za-z\s]+)", text, re.IGNORECASE)
    return match.group(1).strip() if match else None

def extract_experience_length(text):
    match = re.search(r"(\d+)\s+years?.{0,15}experience", text, re.IGNORECASE)
    return match.group(1) + " years" if match else None

def extract_full_time_part_time(text):
    if re.search(r"full[- ]?time", text, re.IGNORECASE):
        return "Full Time"
    elif re.search(r"part[- ]?time", text, re.IGNORECASE):
        return "Part Time"
    elif re.search(r"both full and part", text, re.IGNORECASE):
        return "Both"
    return None

def extract_exp_job_class_title(text):
    match = re.search(r"experience as\s+([A-Za-z\s]+)", text, re.IGNORECASE)
    return match.group(1).strip() if match else None

def extract_exam_type(text):
    match = re.search(r"(Open Competitive|Promotional|Seniority Credit)", text, re.IGNORECASE)
    return match.group(1) if match else None

def extract_entry_salary(text):
    match = re.search(r"\$[\d,]+(?:\s*-\s*\$[\d,]+)?", text)
    return match.group(0) if match else None

def extract_requirement_set_text(text):
    # ناخذ فقرة كاملة بعد كلمة Requirements
    match = re.search(r"Requirements[\s:]*([\s\S]+?)(?:DUTIES|NOTES|SELECTION)", text, re.IGNORECASE)
    return match.group(1).strip() if match else None


def extract_value(text, keyword):
    for line in text.split('\n'):
        if keyword in line:
            return line.split(keyword)[-1].strip()
    return None

def extract_duties(text):
    duties = ""
    lines = text.split('\n')
    capture = False
    for line in lines:
        if "DUTIES" in line:
            capture = True
            continue
        if any(k in line for k in ["Education", "Requirements", "Qualifications", "EXPERIENCE"]):
            capture = False
        if capture:
            duties += line.strip() + " "
    return duties.strip() if duties else None

def extract_course_count(text):
    lines = text.split('\n')
    count = sum(1 for line in lines if "Course" in line or "Training" in line)
    return count if count > 0 else None

def extract_course_subject(text):
    subjects = []
    lines = text.split('\n')
    for line in lines:
        if "Course" in line or "Training" in line:
            subjects.append(line.strip())
    return "; ".join(subjects) if subjects else None

def extract_course_length(text):
    lines = text.split('\n')
    for line in lines:
        if "Course" in line or "Training" in line:
            if "year" in line.lower():
                return line.lower().split("year")[0].strip() + " year"
            if "month" in line.lower():
                return line.lower().split("month")[0].strip() + " month"
    return None

def extract_drivers_license(text):
    return "Yes" if re.search(r"driver.{0,10}license", text, re.IGNORECASE) else "No"



processed_data = []

for file in all_files:
    file_path = os.path.join(folder_path, file)
    with open(file_path, "r", encoding="utf-8", errors='ignore') as f:
        text = f.read()

    processed_data.append({
        "FILE_NAME": file,
        "JOB_CLASS_TITLE": text.split('\n')[0],
        "JOB_CLASS_NO": extract_value(text, "Class Code:"),
        "JOB_DUTIES": extract_duties(text),
        "EDUCATION_YEARS": extract_education_years(text),
        "SCHOOL_TYPE": extract_school_type(text),
        "EDUCATION_MAJOR": extract_education_major(text),
        "EXPERIENCE_LENGTH": extract_experience_length(text),
        "FULL_TIME_PART_TIME": extract_full_time_part_time(text),
        "EXP_JOB_CLASS_TITLE": extract_exp_job_class_title(text),
        "COURSE_COUNT": extract_course_count(text),
        "COURSE_LENGTH": extract_course_length(text),
        "COURSE_SUBJECT": extract_course_subject(text),
        "DRIVERS_LICENSE_REQ": extract_drivers_license(text),
        "EXAM_TYPE": extract_exam_type(text),
        "ENTRY_SALARY": extract_entry_salary(text),
        "OPEN_DATE": extract_value(text, "Open Date:"),
        "REQUIREMENT_SET_TEXT": extract_requirement_set_text(text)
    })


df_final = pd.DataFrame(processed_data)
csv_path_final = os.path.join(folder_path, "jobs_with_regex_columns.csv")
df_final.to_csv(csv_path_final, index=False, encoding='utf-8-sig')

print(f"تم حفظ CSV النهائي مع Regex للأعمدة الفاضية في: {csv_path_final}")
print(df_final.head(10))
print(df_final.isnull().sum())
