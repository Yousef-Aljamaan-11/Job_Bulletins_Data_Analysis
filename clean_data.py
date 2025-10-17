import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import re

def read_files_from_folder(path):
    data_list = []
    files = [f for f in os.listdir(path) if f.endswith('.txt')]
    for file_name in files:
        try:
            full_path = os.path.join(path, file_name)
            with open(full_path, 'r', encoding='utf-8', errors='ignore') as f:
                text_content = f.read()
            job_info = get_job_info(file_name, text_content)
            data_list.append(job_info)
        except:
            pass
    return data_list

def get_job_info(file_name, text):
    return {
        'FILE_NAME': file_name,
        'JOB_CLASS_TITLE': get_title(file_name),
        'JOB_CLASS_NO': get_number(text),
        'JOB_DUTIES': get_duties(text),
        'EDUCATION_YEARS': get_education(text),
        'SCHOOL_TYPE': get_school(text),
        'EDUCATION_MAJOR': get_major(text),
        'EXPERIENCE_LENGTH': get_experience(text),
        'FULL_TIME_PART_TIME': get_work_type(text),
        'EXP_JOB_CLASS_TITLE': get_exp_title(text),
        'COURSE_COUNT': get_course_num(text),
        'COURSE_LENGTH': get_course_duration(text),
        'COURSE_SUBJECT': get_course_topic(text),
        'DRIVERS_LICENSE_REQ': get_license(text),
        'EXAM_TYPE': get_exam(text),
        'ENTRY_SALARY': get_pay(text),
        'OPEN_DATE': get_date(text),
        'REQUIREMENT_SET_TEXT': text[:500]
    }

def get_title(file_name):
    title = file_name.replace('.txt', '')
    title = re.sub(r'\d{4,}', '', title)
    title = re.sub(r'\d{6}', '', title)
    title = title.strip()
    return title if title else "Not Specified"

def get_number(text):
    patterns = [r'Class Code[:\s]*(\d+)', r'Job Class[:\s]*(\d+)', r'Position[:\s]*(\d+)']
    for p in patterns:
        match = re.search(p, text, re.IGNORECASE)
        if match:
            return match.group(1)
    return "Not Specified"

def get_duties(text):
    keywords = ['DUTIES', 'RESPONSIBILITIES', 'JOB DUTIES']
    for word in keywords:
        pattern = rf'{word}[:\s]*(.*?)(?=REQUIREMENTS|QUALIFICATIONS|NOTES|$)'
        match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
        if match:
            duties = match.group(1).strip()
            duties = re.sub(r'\n+', ' ', duties)
            duties = re.sub(r'\s+', ' ', duties)
            return duties[:300]
    return "Not Specified"

def get_education(text):
    lower_text = text.lower()
    if 'doctoral' in lower_text or 'phd' in lower_text: return "Doctoral (8+ years)"
    elif 'master' in lower_text: return "Master's (6 years)"
    elif 'bachelor' in lower_text: return "Bachelor's (4 years)"
    elif 'associate' in lower_text: return "Associate (2 years)"
    elif 'high school' in lower_text: return "High School (12 years)"
    else: return "Not Specified"

def get_school(text):
    lower_text = text.lower()
    if 'university' in lower_text: return "University"
    elif 'college' in lower_text: return "College"
    elif 'high school' in lower_text: return "High School"
    else: return "Not Specified"

def get_major(text):
    subjects = ['engineering', 'business', 'computer science', 'accounting',
                'finance', 'management', 'administration', 'science', 'arts']
    lower_text = text.lower()
    for subject in subjects:
        if subject in lower_text:
            return subject.title()
    return "Not Specified"

def get_experience(text):
    patterns = [
        r'(\d+)\s*(?:years?)\s*of.*?experience',
        r'(?:minimum|at least)\s*(\d+)\s*(?:years?)',
        r'(\d+)\s*(?:year|years)\s*(?:full-time|part-time)?.*?experience'
    ]
    for p in patterns:
        match = re.search(p, text, re.IGNORECASE)
        if match:
            return f"{match.group(1)} years"
    return "Not Specified"

def get_work_type(text):
    lower_text = text.lower()
    if 'full-time' in lower_text: return "Full-time"
    elif 'part-time' in lower_text: return "Part-time"
    else: return "Not Specified"

def get_exp_title(text):
    patterns = [
        r'experience\s*(?:as|in)\s*(?:a\s*|an\s*)?([A-Za-z\s]+?)(?:\s|,|\.)',
        r'(?:working|employment)\s*(?:as|in)\s*(?:a\s*|an\s*)?([A-Za-z\s]+?)(?:\s|,|\.)'
    ]
    for p in patterns:
        match = re.search(p, text, re.IGNORECASE)
        if match:
            title = match.group(1).strip()
            return title[:50]
    return "Not Specified"

def get_course_num(text):
    patterns = [r'(\d+)\s*(?:courses?|units?|credits?)', r'(?:complete|completion of)\s*(\d+)']
    for p in patterns:
        match = re.search(p, text, re.IGNORECASE)
        if match: return int(match.group(1))
    return 0

def get_course_duration(text):
    patterns = [
        r'(\d+)\s*(?:hours?|weeks?|months?)\s*(?:of\s*)?(?:courses?|training)',
        r'(?:courses?|training)\s*(?:of\s*)?(\d+)\s*(?:hours?|weeks?|months?)'
    ]
    for p in patterns:
        match = re.search(p, text, re.IGNORECASE)
        if match: return match.group()
    return "Not Specified"

def get_course_topic(text):
    topics = ['computer', 'accounting', 'management', 'safety', 'technical',
              'administration', 'finance', 'engineering', 'healthcare']
    lower_text = text.lower()
    for topic in topics:
        if topic in lower_text:
            return topic.title()
    return "Not Specified"

def get_license(text):
    words = ['driver license', 'driving license', 'valid license']
    lower_text = text.lower()
    for word in words:
        if word in lower_text: return "Required"
    return "Not Required"

def get_exam(text):
    lower_text = text.lower()
    if 'written' in lower_text and 'performance' in lower_text: return "Written and Performance"
    elif 'written' in lower_text: return "Written"
    elif 'performance' in lower_text: return "Performance"
    elif 'interview' in lower_text: return "Interview"
    else: return "Not Specified"

def get_pay(text):
    salary_patterns = [
        r'\$[\d,]+(?:\s*-\s*\$[\d,]+)?',
        r'[\d,]+\s*(?:annually|per year)',
        r'salary[:\s]*\$?[\d,]+'
    ]
    for p in salary_patterns:
        match = re.search(p, text, re.IGNORECASE)
        if match: return match.group().strip()
    return "Not Specified"

def get_date(text):
    date_patterns = [r'OPEN DATE[:\s]*(\d{1,2}/\d{1,2}/\d{4})', r'(\d{1,2}/\d{1,2}/\d{4})']
    for p in date_patterns:
        match = re.search(p, text)
        if match: return match.group(1)
    return "Not Specified"

def create_visualizations(df):
    plt.style.use('default')
    fig, axes = plt.subplots(3, 3, figsize=(18, 11))
    fig.suptitle('Job Bulletins Analysis Dashboard', fontsize=16, fontweight='bold')

    edu_counts = df['EDUCATION_YEARS'].value_counts()
    axes[0, 0].pie(edu_counts.values, labels=edu_counts.index, autopct='%1.1f%%')
    axes[0, 0].set_title('Education Requirements Distribution')

    school_counts = df['SCHOOL_TYPE'].value_counts()
    axes[0, 1].bar(school_counts.index, school_counts.values)
    axes[0, 1].set_title('School Type Requirements')
    axes[0, 1].tick_params(axis='x', rotation=45)

    exp_counts = df['EXPERIENCE_LENGTH'].value_counts().head(8)
    axes[0, 2].barh(range(len(exp_counts)), exp_counts.values)
    axes[0, 2].set_yticks(range(len(exp_counts)))
    axes[0, 2].set_yticklabels(exp_counts.index)
    axes[0, 2].set_title('Experience Requirements (Top 8)')

    schedule_counts = df['FULL_TIME_PART_TIME'].value_counts()
    axes[1, 0].pie(schedule_counts.values, labels=schedule_counts.index, autopct='%1.1f%%')
    axes[1, 0].set_title('Work Schedule Distribution')

    license_counts = df['DRIVERS_LICENSE_REQ'].value_counts()
    axes[1, 1].bar(license_counts.index, license_counts.values)
    axes[1, 1].set_title('Driver License Requirements')

    exam_counts = df['EXAM_TYPE'].value_counts().head(6)
    axes[1, 2].pie(exam_counts.values, labels=exam_counts.index, autopct='%1.1f%%')
    axes[1, 2].set_title('Exam Type Distribution')

    major_counts = df['EDUCATION_MAJOR'].value_counts().head(8)
    axes[2, 0].bar(range(len(major_counts)), major_counts.values)
    axes[2, 0].set_xticks(range(len(major_counts)))
    axes[2, 0].set_xticklabels(major_counts.index, rotation=45, ha='right')
    axes[2, 0].set_title('Education Major Requirements')

    course_data = df[df['COURSE_COUNT'] > 0]['COURSE_COUNT']
    if len(course_data) > 0:
        course_counts = course_data.value_counts().head(10)
        axes[2, 1].bar(course_counts.index, course_counts.values)
        axes[2, 1].set_title('Course Count Requirements')
    else:
        axes[2, 1].text(0.5, 0.5, 'No Course Data Available',
                        ha='center', va='center', transform=axes[2, 1].transAxes)
        axes[2, 1].set_title('Course Count Distribution')

    years = []
    for filename in df['FILE_NAME']:
        year_match = re.search(r'(\d{4})', filename)
        if year_match:
            years.append(year_match.group(1))

    if years:
        year_counts = pd.Series(years).value_counts().sort_index()
        axes[2, 2].plot(year_counts.index, year_counts.values, marker='o')
        axes[2, 2].set_title('Job Postings by Year')
        axes[2, 2].set_xlabel('Year')
        axes[2, 2].tick_params(axis='x', rotation=45)
    else:
        axes[2, 2].text(0.5, 0.5, 'No Year Data Available',
                        ha='center', va='center', transform=axes[2, 2].transAxes)
        axes[2, 2].set_title('Job Postings by Year')

    plt.tight_layout()
    plt.show()

def analyze_data(df):
    print("\n" + "=" * 60)
    print("COMPREHENSIVE DATA ANALYSIS REPORT")
    print("=" * 60)

    print(f"\n1. Total jobs: {len(df)}")
    print(f"   Total columns: {len(df.columns)}")
    print(f"   Missing values: {df.isnull().sum().sum()}")

    edu_stats = df['EDUCATION_YEARS'].value_counts()
    print(f"\n2. Most common education: {edu_stats.index[0]} ({edu_stats.iloc[0]})")

    exp_stats = df['EXPERIENCE_LENGTH'].value_counts()
    print(f"\n3. Most common experience: {exp_stats.index[0]} ({exp_stats.iloc[0]})")

    schedule_stats = df['FULL_TIME_PART_TIME'].value_counts()
    print(f"\n4. Work schedule:")
    for schedule, count in schedule_stats.items():
        print(f"   {schedule}: {count} jobs")

    license_req = df['DRIVERS_LICENSE_REQ'].value_counts()['Required'] if 'Required' in df['DRIVERS_LICENSE_REQ'].values else 0
    print(f"\n5. Jobs requiring license: {license_req}")

    courses_req = len(df[df['COURSE_COUNT'] > 0])
    print(f"   Jobs requiring courses: {courses_req}")

    exam_stats = df['EXAM_TYPE'].value_counts().head(5)
    print(f"\n6. Exam requirements:")
    for exam, count in exam_stats.items():
        print(f"   {exam}: {count} jobs")

def main():
    folder_path = r"C:\Users\youal\OneDrive\Desktop\Data Analysis Task\cityofla\Job Bulletins"
    job_data = read_files_from_folder(folder_path)
    if not job_data:
        print("No data found!")
        return
    df = pd.DataFrame(job_data)
    output_file = os.path.join(folder_path, "extracted_job_data.csv")
    df.to_csv(output_file, index=False, encoding='utf-8-sig')
    print(f"Data saved to: {output_file}")
    print(f"Total jobs processed: {len(df)}")
    print(df.head())
    create_visualizations(df)
    analyze_data(df)

print(main())
