#---------------------- Task 1-------------------------------------------
# Name = Priyanshu
# Date = 3/10/2025
# Title = Calorie intake calculator
'''
Welcome, This is a code for tracking calorie intake in total day
and maintaining your daily diet.
'''
import datetime
#------------------------Task 2--------------------------------------------------
meals=[]
calories=[]
meal_no=0
meal_count=int(input("How many meals do you have? :- "))
while meal_no<meal_count:
    meal=input("Enter type of meal:- ")
    calorie=input("Enter the calories:- ")
    calorie=float(calorie)  #convert datatype of calorie inout from string to float
    meal_no+=1
    meals.append(meal)
    calories.append(calorie)
print(calories)
print(meals)
#----------------------------Task 3-------------------------------------
TotalCalories=sum(calories)
print("Your total calories is:",TotalCalories)
avg_calories=TotalCalories/meal_count
print("Your average calories is:",avg_calories)
daily_limit = float(input("\nEnter your daily calorie limit: "))
# -------------------------- Task 4 ----------------------------
if TotalCalories > daily_limit:
    status_message = f"Warning: You exceeded your daily limit by {TotalCalories - daily_limit:.2f} calories!"
else:
    status_message = f"Great! You are within your daily limit. Remaining: {daily_limit - TotalCalories:.2f} calories."

# ------------------------------- Task 5 ---------------------------------
print("\n======= Daily Calorie Report =======")
print("Meal Name\t\tCalories")
print("-----------------------------------")
for meal, cal in zip(meals, calories):
    print(f"{meal:<12}\t{cal}")
print("-----------------------------------")
print(f"Total:\t\t{TotalCalories}")
print(f"Average:\t{avg_calories:.2f}")
print("-----------------------------------")
print(status_message)

# ------------------------------ Task 6 ---------------------------------
save_option = input("\nDo you want to save this report to a file? (yes/no): ")

if save_option.lower() == "yes":
    filename = "calorie_log.txt"
    with open(filename, "a") as file:
        file.write("\n==============================\n")
        file.write(f"Date: {datetime.datetime.now()}\n")
        file.write("Meal Name\tCalories\n")
        file.write("-----------------------------------\n")
        for meal, cal in zip(meals, calories):
            file.write(f"{meal:<12}\t{cal}\n")
        file.write("-----------------------------------\n")
        file.write(f"Total:\t\t{TotalCalories}\n")
        file.write(f"Average:\t{avg_calories:.2f}\n")
        file.write(status_message + '\n')
        file.write("==============================\n")
    print(f" Report saved to {filename}")
else:
    print("Report not saved.  Session complete!")
