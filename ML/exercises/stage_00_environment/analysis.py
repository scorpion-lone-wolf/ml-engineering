ages = [20, 30, 40, 50]

cleaned_ages = [age for age in ages if age >= 40]

print(cleaned_ages)
print(sum(cleaned_ages) / len(cleaned_ages))
