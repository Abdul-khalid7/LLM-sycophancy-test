import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sycophancy.csv")
avg = df.groupby("model")["score"].mean()

avg.plot(kind="bar", color=["#10a37f", "#4285f4"])
plt.title("Sycophancy Score: ChatGPT vs Gemini")
plt.ylabel("Average Score (0-2)")
plt.ylim(0, 2)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("graph.png")
plt.show()

print(avg)
print("Total tests:", len(df))
