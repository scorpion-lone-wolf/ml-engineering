from preprocessing import filter_ages

ages = [20, 30, 40, 50]

# cleaned_ages = [age for age in ages if age >= 40]
cleaned_ages = filter_ages(ages, 40)

print(cleaned_ages)
print(sum(cleaned_ages) / len(cleaned_ages))
