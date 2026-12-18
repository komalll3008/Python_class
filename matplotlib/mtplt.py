import numpy as np
import matplotlib.pyplot as plt

#student names
students=np.array(["Charu","Bharat","Swara","Ashish","Rohan"])

#marks
marks=np.array([
    [76,87,98,75],
    [72,71,82,76],
    [76,86,84,92],
    [84,82,73,95],
    [76,78,85,91]
])

subjects=["Python","DSA","ADBMS","NT"]
print(marks)
print(subjects)

#calculate subjectwise avg
sub_avg=marks.mean(axis=0)

#calculate student wise avg
std_avg=marks.mean(axis=1)

print("Subject wise average: ",sub_avg)
print("Student wise average: ",std_avg)

#1.Line graph - Subjectwise average
# plt.plot(
#     subjects,
#     sub_avg,
#     color="pink",
#     marker="*",
#     linestyle="-",
#     linewidth=2,
#     markersize=8
# )
# plt.title("Subject wise average")
# plt.xlabel("Subjects")
# plt.ylabel("Average marks")

# plt.ylim(0,100)
# plt.grid(True)
# plt.show()

#Bar chart- student wise avg

# plt.bar(
#     students,std_avg,
#     color=["blue","green","orange","purple"]
# )

# plt.title("Student wise avg")
# plt.xlabel("Students")
# plt.ylabel("Average marks")
# plt.ylim(0,100)
# plt.grid(axis="y")
# plt.show()

#multiple line plots
plt.plot(subjects,marks[0],marker='o',label="Charu")
plt.plot(subjects,marks[1],marker='s',label="Bharat")
plt.plot(subjects,marks[2],marker='^',label="Swara")
plt.plot(subjects,marks[3],marker='d',label="Ashish")
plt.plot(subjects,marks[0],marker='+',label="Rohan")

plt.title("subject wise students performance")
plt.xlabel("Subjects")
plt.ylabel("Marks")

plt.legend()
plt.grid(True)

plt.ylim(0,100)
plt.show()
