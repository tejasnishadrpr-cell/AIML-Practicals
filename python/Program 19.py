# Practical 19: Bayes' theorem diagnostic example
def posterior(prior,sensitivity,false_positive):
    return sensitivity*prior/(sensitivity*prior+false_positive*(1-prior))
print("P19 Posterior:",round(posterior(.01,.90,.05),4))
