'''
Python-based Bayesian parameter estimator
'''

print("Bayesian estimator:")

# input parameters
P_d = 0.01  # prevalence
P_plus_d = 0.99  # true positive rate
P_plus_not_d = 0.05  # false positive rate

print(f'prevalence is: {P_d}')
print(f'true positive rate is: {P_plus_d}')
print(f'true negative rate is: {P_plus_not_d}')

P_not_d = 1. - P_d
print(f'1 - prevalence = {P_not_d}')

denom = P_plus_d * P_d + P_plus_not_d * P_not_d
print(f'denominator (normalization factor) is: {denom}')

P_d_plus = (P_plus_d * P_d) / denom
print(f'posterior is: {P_d_plus:.4f}')