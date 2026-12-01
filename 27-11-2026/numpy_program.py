import numpy as np

marks = np.array([[70, 80, 90],
                  [60, 75, 85],
                  [88, 92, 79],
                  [55, 65, 70]])

print("Shape:", marks.shape)
#print("Dtype:", marks.dtype)
#print("Size:", marks.size)

#print("First two students, last subject:", marks[:2, -1])

student_avg = marks.mean(axis=1)
subject_avg = marks.mean(axis=0)
print("Student averages:", np.round(student_avg, 2))
print("Subject averages:", np.round(subject_avg, 2))

#print("After grace marks:\n", marks + 5)

weights = np.array([0.3, 0.3, 0.4])
print("Weighted scores:", np.dot(marks, weights))   # same as marks @ weights

#print("Reshaped arange(12):\n", np.arange(12).reshape(3, 4))