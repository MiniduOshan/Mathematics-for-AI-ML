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
