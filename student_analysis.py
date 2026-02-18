import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("students.csv")

print("Dataset:")
print(df)

# Calculate Average Marks
df['Average'] = df[['Math', 'Science', 'English']].mean(axis=1)

print("\nAverage Marks:")
print(df[['Student Name', 'Average']])

# Top Performer
top_student = df.sort_values(by='Average', ascending=False).iloc[0]

print("\nTop Performer:")
print(top_student['Student Name'], "-", round(top_student['Average'], 2))

# Subject-wise Average
subject_avg = df[['Math', 'Science', 'English']].mean()

print("\nSubject-wise Average Marks:")
print(subject_avg)

# Plot Subject-wise Average
plt.figure()
plt.bar(subject_avg.index, subject_avg.values)
plt.title("Subject-wise Average Marks")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.show()
