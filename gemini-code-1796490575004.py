# Run to verify practice answers
q1 = periodic_laplace(sp.Piecewise((10, t < 3), (0, True)), 6)
q2 = periodic_laplace(sp.Piecewise((3, t < 2), (0, True)), 5)
q3 = periodic_laplace(sp.Piecewise((A, t < sp.Rational(2, 1000)), (0, True)), sp.Rational(8, 1000))

print("Q1 Answer:", q1)
print("Q2 Answer:", q2)
print("Q3 Answer:", q3)