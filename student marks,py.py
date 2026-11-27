# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 21:21:34 2026

@author: Asus
"""

# Student Marks Calculator

print("--- Student Marks Calculator ---")

# 1. Accept marks from user
maths = float(input("Enter Mathematics marks: "))
python = float(input("Enter Python marks: "))
chemistry = float(input("Enter Chemistry marks: "))

# 2. Calculate total
total = maths + python + chemistry

# 3. Calculate average
average = total / 3

# 4. Assign grade
if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

# 5. Display result
print("\n--- Result ---")
print("Total Marks:", total)
print("Average Marks:", average)
print("Grade:", grade)