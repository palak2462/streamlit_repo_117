

import streamlit as st

print("===== LOAN APPROVAL APPLICATION =====")

name = input("Enter your name: ")
age = int(input("Enter your age: "))
salary = float(input("Enter your monthly salary: "))
loan_amount = float(input("Enter loan amount: "))
credit_score = int(input("Enter credit score: "))

print("\n===== LOAN DETAILS =====")
print("Name:", name)
print("Age:", age)
print("Salary:", salary)
print("Loan Amount:", loan_amount)
print("Credit Score:", credit_score)


if age >= 18 and salary >= 25000 and credit_score >= 650:
    print("\nCongratulations!", name)
    print("Your loan is APPROVED.")
else:
    print("\nSorry!", name)
    print("Your loan is NOT APPROVED.")

