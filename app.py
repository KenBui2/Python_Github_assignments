print("Welcome to My Python Program!")
hours = input("How many hours did you study today?")
hours = float(hours)
weekly_hours = hours * 7 # Assuming consistent study every day
print(f"You are on track to study {weekly_hours} hours this week!") # Calculate weekly study hours
try:
    hours = float(hours)
except ValueError: 
    print("Please enter a valid number for hours studied.") # Handle invalid input
    exit()
