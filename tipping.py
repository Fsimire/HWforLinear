import numpy as np
import matplotlib.pyplot as plt
import scipy
import fitting_functions as ff # whatever you called your fitting functions file
from scipy.stats import norm


data = np.loadtxt("tips.csv", delimiter=",", dtype=str)
print(data[0,:])
bill = data[1:, 0].astype(np.float32)
tip = data[1:, 1].astype(np.float32)
params, params_cov = scipy.optimize.curve_fit(ff.linear, bill, tip)
slope = params[0]
intercept = params[1]

#first part
plt.figure()
plt.scatter(bill, tip)
plt.plot(bill, ff.linear(bill, slope, intercept))

plt.xlabel("Bill ($)")
plt.ylabel("Tip ($)")
plt.title("Bill vs Tip")

ff.print_equations(slope, intercept, '$', '$')
# y= 0.18221473222560391 $/$ x + -0.2922674195507699 $
plt.savefig("bill_vs_tip.png")

#Second time
pct_tip = data[1:, 6].astype(np.float32)


params, covariance = scipy.optimize.curve_fit(ff.linear, bill, pct_tip)

slope = params[0]
intercept = params[1]


plt.figure()
plt.scatter(bill, pct_tip)
plt.plot(bill, ff.linear(bill, slope, intercept))

plt.xlabel("Bill ($)")
plt.ylabel("Percentage Tip (%)")
plt.title("Bill vs Percentage Tip")
ff.print_equations(slope, intercept, '$', '$')
# y= 0.04881243455874584 $/$ x + 15.509648238069316 $

plt.savefig("bill_vs_pct_tip.png")

plt.show()
