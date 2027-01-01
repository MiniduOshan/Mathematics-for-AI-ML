#Mean
def mean(numbers):
    return sum(numbers) / len(numbers) if numbers else 0 

result = mean([1,2,3,4,5])
print("Mean:", result)

import statistics 

mean_stat = statistics.mean([1,2,3,4,5])
print("Mean (statistics):", mean_stat)

median_stat = statistics.median([1,2,3,4,5])
print("Median (statistics):", median_stat)

mode_stat = statistics.mode([1,2,3,4,5,5])
print("Mode (statistics):", mode_stat)

#Variance

data = [1, 2, 3, 4, 5]

variance = statistics.pvariance(data) # P for population variance , Without P for sample variance 
print("Variance :", variance)

#Standard Deviation

std_dev = statistics.pstdev(data) # P for population standard deviation , Without P for sample standard deviation
print("Standard Deviation :", std_dev)


#normal Distribution

"""

## **The 68–95–99.7 Rule (Empirical Rule)**

Used for a **normal distribution (bell-shaped curve)**.

| Standard deviations | Data coverage |
| ------------------- | ------------- |
| ±1 SD               | 68%           |
| ±2 SD               | 95%           |
| ±3 SD               | 99.7%         |

**Example:**

Mean = 50, Standard Deviation = 10.

- **1 SD:** 50 ± 10 = 40–60 (68%)
- **2 SD:** 50 ± 20 = 30–70 (95%)
- **3 SD:** 50 ± 30 = 20–80 (99.7%)

**Remember:**

- 68% = Most data is close to the mean.
- 95% = Almost all data.
- 99.7% = Nearly all data.

**Key idea:** More standard deviations from the mean = More data covered.

*Note: This rule applies to approximately normal distributions.*
"""
