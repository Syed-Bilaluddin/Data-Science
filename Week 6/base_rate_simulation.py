import random

random.seed(42)

total_people = 100000
sick_probability = 0.01

sick_positive = 0
healthy_positive = 0

sick_count = 0
healthy_count = 0

for person in range(total_people):

    if random.random() < sick_probability:
        sick_count += 1

        if random.random() < 0.90:
            sick_positive += 1

    else:
        healthy_count += 1

        if random.random() < 0.10:
            healthy_positive += 1

total_positive = sick_positive + healthy_positive

if total_positive > 0:
    share_sick = sick_positive / total_positive
else:
    share_sick = 0

print("Total People:", total_people)
print("Sick People:", sick_count)
print("Healthy People:", healthy_count)

print("\nPositive Test Results:")
print("Sick and Positive:", sick_positive)
print("Healthy and Positive:", healthy_positive)
print("Total Positive:", total_positive)

print("\nShare of Positive Tests Who Are Sick:",
      round(share_sick, 4))
