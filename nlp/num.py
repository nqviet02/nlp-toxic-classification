import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

file_path = "data.xlsx"
df = pd.read_excel(file_path)

# Xóa khoảng trắng tên cột
df.columns = df.columns.str.strip()

classes = ["Hate", "Threat", "Abusive", "Profanity"]

# Đếm số lượng
counts = np.array([df[cls].sum() for cls in classes])
total_samples = len(df)

# In ra console
print("===== CLASS DISTRIBUTION =====")
for cls, count in zip(classes, counts):
    print(f"{cls}: {count} ({count/total_samples*100:.2f}%)")

# ===== Plot =====
plt.figure()

bars = plt.bar(classes, counts)

plt.xlabel("Class")
plt.ylabel("Number of Samples")
plt.title("Class Distribution")
plt.xticks(rotation=45)

# Hiển thị số lên đầu mỗi cột
for bar, count in zip(bars, counts):
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height(),
        f"{int(count)}",
        ha='center',
        va='bottom'
    )

plt.tight_layout()
plt.show()