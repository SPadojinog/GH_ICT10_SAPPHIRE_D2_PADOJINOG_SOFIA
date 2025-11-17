#D2
from pyscript import display

Varsity_Club = {'Jill', 'Sofia', 'Zavana', 'Sim', 'Leona'}
Science_Club = {'MJ', 'Tessa', 'Harvey', 'Jade', 'Jill'}

# 1. Students at least in one club
display(f"Students in At Least One Club: {Varsity_Club | Science_Club}", target="output")

# 2. Students in both clubs
display(f"Students in Both Clubs: {Varsity_Club & Science_Club}", target="output")

# 3. Students only in varsity
display(f"Only in Varsity Club: {Varsity_Club - Science_Club}", target="output")

# 4. Students only in science
display(f"Only in Science Club: {Science_Club - Varsity_Club}", target="output")

# 5. Students only in one club
display(f"Students in Only One Club: {Varsity_Club ^ Science_Club}", target="output")

# 6. Students in Science Club
display(f"Students in Science Club: {Science_Club}", target="output")

# 7. Students in Varsity Club
display(f"Students in Varsity Club: {Varsity_Club}", target="output")