
one sample t-test
# Import statistical functions from scipy library
from scipy import stats
# Step 1: Define the sample data (student scores)
# These are the scores obtained by students
scores = [72, 88, 64, 74, 67, 79, 85, 75, 89, 77]
# Step 2: Define the hypothesized population mean
# In the problem statement, it is given as 70
mu = 70
# Step 3: Perform the One Sample T-Test
# ttest_1samp() compares the sample mean with the hypothesized mean
t_statistic, p_value = stats.ttest_1samp(scores, mu)
# Step 4: Print the results of the test
# T-statistic shows the difference between sample mean and hypothesized mean
print("T-statistic:", t_statistic)
# P-value helps decide whether to reject the null hypothesis
print("P-value:", p_value)



two test 
# Import statistical functions
from scipy import stats

# Step 1: Define data for both groups
# Group 1: employees with 0–1 year experience
group1 = [85,95,100,80,90,97,104,95,88,92,94,99]

# Group 2: employees with 1–2 years experience
group2 = [83,85,96,92,100,104,94,95,88,90,93,94]

# Step 2: Perform Two Sample T-Test
# ttest_ind() compares the means of two independent samples
t_statistic, p_value = stats.ttest_ind(group1, group2)

# Step 3: Print results
print("T-statistic:", t_statistic)
print("P-value:", p_value)





chi-sqaure
# Import libraries
import numpy as np
from scipy.stats import chi2_contingency

# Step 1: Create the dataset from the slip
data = np.array([
    [85,70],
    [65,90],
    [50,80],
    [68,89],
    [87,88],
    [74,86],
    [65,78],
    [96,67],
    [68,86],
    [94,90],
    [73,92],
    [84,94],
    [85,99],
    [87,93],
    [91,87]
])

# Step 2: Perform Chi-Square Test
chi2, p, dof, expected = chi2_contingency(data)

# Step 3: Print results
print("Chi-square value:", chi2)
print("P-value:", p)
print("Degrees of freedom:", dof)
print("Expected frequencies:", expected)