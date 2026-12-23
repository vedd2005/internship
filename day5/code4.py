#4. Unique Student Attendance
#• Create two sets representing students attending classes on
#Monday and Tuesday.
#• Find students who attended both days.
#• Find students who attended only Monday.
#• Find students who attended only Tuesday.

set_Monday = {"Ved", "adi", "sahil", "satyam","shreyas"}
set_Tuesday = {"sahil", "Ved", "satyam", "abhi","adi"}

# both days
both_days = set_Monday & set_Tuesday

# only Monday
only_monday = set_Monday - set_Tuesday

# only Tuesday
only_tuesday = set_Tuesday - set_Monday

print("Students who attended both days:", both_days)
print("Students who attended only Monday:", only_monday)
print("Students who attended only Tuesday:", only_tuesday)








