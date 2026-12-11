import pandas as pd
import numpy as np
#Loading Csv Data
df=pd.read_csv("student_performance.csv")

#Inspecting and Understanding Data
print(df.head())
print(df.shape)
print(df.describe())

#Handliing Duplicate value
print(df.duplicated())
print(df.duplicated().sum())
df=df.drop_duplicates()

#Handling Missing Data
print(df[["Math","Science","English","Attendance","Study_Hours"]].isnull().to_string())
subjects=["Math","Science","English","Attendance","Study_Hours"]
for subject in subjects:
    mean = df[subject].mean()
    df[subject] = df[subject].fillna(mean)
print(df[["Math","Science","English","Attendance","Study_Hours"]].isnull().sum())

#Checking Invalid Values
print(df[df["Math"] > 100])
print(df[df["Science"] > 100])
print(df[df["English"] > 100])
print(df[df["Attendance"] > 100])
print(df[df["Study_Hours"] > 100])

print(df[df["Math"] < 0])
print(df[df["Science"] < 0])
print(df[df["English"] < 0])
print(df[df["Attendance"] < 0])
print(df[df["Study_Hours"] < 0])

#Adding new column of average marks
df["Average_Marks"]=df[["Math", "Science", "English"]].mean(axis=1)
print(df.head())

#Arranging data according to average marks
top_students=df.sort_values(by=["Average_Marks"], ascending=False).head(5)
print(top_students)

#Calculating overall class performance in each subject
overfall_performance=df[["Math", "Science", "English"]].mean()
print(overfall_performance)

#Calculating standard deviation of Math,Science,English
std = df[["Math", "Science", "English"]].std()
print(std)

#Calculating min,max,standard deviation of Average_Marks
avg_marks=np.array(df["Average_Marks"])
print(np.min(avg_marks))
print(np.max(avg_marks))
print(np.std(avg_marks))

# Counting the number of students who passed,total number of students calculating the pass percentage using np.
passed_student=np.array(df["Average_Marks"] >= 40)
no_passed_student=np.sum(passed_student)
total_student=len(df)
passed_percentage=(no_passed_student/total_student)*100

print("Passed students:", no_passed_student)
print("Total students:", total_student)
print("Pass percentage:", passed_percentage.round(2))


#Adding a grade column using np
#Using np.select()
conditions=np.array([df["Average_Marks"] >= 80,
                     df["Average_Marks"] >= 60,
                     df["Average_Marks"] >= 40])
grades=np.array(["A","B","C"])
df["Grades"]=np.select(conditions,grades,default=["Fail"])
print(df.head())

#Finding Correlation
#Single Value
Study_Hours_corr=df["Study_Hours"].corr(df["Average_Marks"])
print(Study_Hours_corr)
Attendance_corr=df["Attendance"].corr(df["Average_Marks"])
print(Attendance_corr)

#Matrix
print(df[["Math", "Science", "English",
    "Attendance", "Study_Hours",
    "Average_Marks"]].corr().to_string())
#2D Matrix
print(df[["Math", "Science"]].corr())







