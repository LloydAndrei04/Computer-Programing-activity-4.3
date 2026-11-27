
scores = []

for i in range(5):
    score = float(input(f"Enter quiz score {i + 1}: "))
    scores.append(score)

scores.sort()

print("\nSorted scores:", scores)
print("Highest score:", scores[-1])
print("Lowest score:", scores[0])
print("Average score:", round(sum(scores) / len(scores), 1))
