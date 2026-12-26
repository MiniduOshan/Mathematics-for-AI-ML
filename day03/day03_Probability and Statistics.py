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

#probability