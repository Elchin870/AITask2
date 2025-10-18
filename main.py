import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt
import seaborn as sns

students = pd.read_excel('students_performance.xlsx')
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)

# 1) head(5), tail(5) və sample(3) ilə datasetə bax.

# print(students.head(5))
# print(students.tail(5))
# print(students.sample(3))

# 2) info() nəticəsinə bax və hansı sütunlarda boş dəyər varsa qeyd et.
#  Hər sütunun dtype-ını yaz.

# print(students.info())
# print(students.isna())

# 3) describe() nəticəsinə bax, GPA və MathScore üçün mean, median, std müqayisə et.

# print(students.describe())

# print(students["GPA"].median())
# print(students["GPA"].mean())
# print(students["GPA"].std())
#
# print(students["MathScore"].median())
# print(students["MathScore"].mean())
# print(students["MathScore"].std())

# 4) Əgər HasScholarship və AttendanceRate sütunları “object” kimi oxunubsa,
#  onları uyğun tiplərə çevir (bool, float).

# print(students.dtypes) # AttendanceRate    float64
#
# students["HasScholarship"]=students["HasScholarship"].astype(bool)
#
# print(students.dtypes)

# 5) isnull().sum() ilə yoxla.
#  Boş dəyərlər varsa — GPA üçün median, Department üçün ən çox rast gəlinəni ilə doldur.

# print(students.isnull().sum())
#
# if students["GPA"].isnull().sum() > 0:
#     students["GPA"].fillna(students["GPA"].median(), inplace=True)
#
# if students["Department"].isnull().sum() > 0:
#     students["Department"].fillna(students["Department"].mode()[0], inplace=True)
#
# if students["MathScore"].isnull().sum() > 0:
#     students["MathScore"].fillna(students["MathScore"].median(), inplace=True)
#
# print(students.isnull().sum())

# 6) Department.value_counts() çıxar

# print(students["Department"].value_counts())

#7) MathScore üçün mean və median müqayisə et.

# median_value = students["MathScore"].median()
# mean_value = students["MathScore"].mean()
#
# if(median_value>mean_value):
#     print("Median is higher than mean")
#     print(median_value)
# else:
#     print("Median is lower than mean")
#     print(mean_value)


# 8) Təqaüd alan və almayan tələbələrin orta GPA-sını müqayisə et.

# scholarship_given = students.loc[students["HasScholarship"] == 1, "GPA"].mean()
# scholarship_not_given = students.loc[students["HasScholarship"] == 0, "GPA"].mean()
#
# print(scholarship_given)
# print(scholarship_not_given)

# 9)GPA, MathScore, ReadingScore, WritingScore, AttendanceRate arasında korelyasiya matrisini çıxar.

# corr_matrix = students[["GPA", "MathScore", "ReadingScore", "WritingScore", "AttendanceRate"]].corr()
# print(corr_matrix)

# 10) MathScore üçün Q1, Q3, IQR hesabla.
#  Ən aşağı və ən yüksək outlier-ləri tap.

# Q1 = students["MathScore"].quantile(0.25)
# Q3 = students["MathScore"].quantile(0.75)
# IQR = Q3 - Q1
#
# print("Q1:", Q1)
# print("Q3:", Q3)
# print("IQR:", IQR)

# 11) MathScore və GPA üçün z-score hesabla.
#  |z| > 3 dəyərləri tap.

# math_outliers = students[np.abs(stats.zscore(students["MathScore"])) > 3]
# gpa_outliers = students[np.abs(stats.zscore(students["GPA"])) > 3]
#
# print(math_outliers[["MathScore"]])
# print(gpa_outliers[["GPA"]])

# 12) groupby("Department")["GPA"].agg(["mean","median","count"]) çıxar.

# result = students.groupby("Department")["GPA"].agg(["mean", "median", "count"])
# print(result)

# 13) Gender üzrə GPA və MathScore medianlarını müqayisə et.

# result = students.groupby("Gender")[["GPA", "MathScore"]].median()
# print(result)

# 14) 	Histogram: GPA və MathScore üçün paylanma
#
# Boxplot: fakültələr üzrə GPA
#
# Scatterplot: AttendanceRate vs GPA (rəngləndirmə HasScholarship-a görə)

# Histogram
# plt.figure(figsize=(8, 5))
# sns.histplot(students["GPA"], bins=10, kde=True, color="skyblue")
# plt.title("GPA paylanması")
# plt.xlabel("GPA")
# plt.ylabel("Tələbə sayı")
# plt.show()

# plt.figure(figsize=(8, 5))
# sns.histplot(students["MathScore"], bins=10, kde=True, color="salmon")
# plt.title("MathScore paylanması")
# plt.xlabel("MathScore")
# plt.ylabel("Tələbə sayı")
# plt.show()

# Boxplot
# plt.figure(figsize=(10, 6))
# sns.boxplot(data=students, x="Department", y="GPA")
# plt.title("Fakültələr üzrə GPA Boxplot")
# plt.xlabel("Department")
# plt.ylabel("GPA")
# plt.xticks(rotation=45)
# plt.show()

# Scatterplot
# plt.figure(figsize=(8, 6))
# sns.scatterplot(data=students, x="AttendanceRate", y="GPA", hue="HasScholarship", palette="Set1")
# plt.title("AttendanceRate vs GPA (HasScholarship rəngləndirilib)")
# plt.xlabel("AttendanceRate")
# plt.ylabel("GPA")
# plt.legend(title="HasScholarship")
# plt.show()


