## 1. Mathematical Foundation & Derivation

### Definition of a Periodic Function
A function $f(t)$ is periodic if there exists a positive constant $T$ (the **fundamental period**) such that:
$$f(t + T) = f(t) \quad \forall t \ge 0$$

### Derivation of the Periodic Laplace Transform
Starting from the unilateral Laplace transform:
$$F(s) = \int_0^\infty e^{-st} f(t)\,dt$$

Splitting the integral into intervals of length $T$:
$$F(s) = \int_0^T e^{-st}f(t)\,dt + \int_T^{2T} e^{-st}f(t)\,dt + \int_{2T}^{3T} e^{-st}f(t)\,dt + \cdots$$

Substituting $t = u + nT$ and using $f(u + nT) = f(u)$:
$$F(s) = \left(1 + e^{-sT} + e^{-2sT} + \cdots\right) \int_0^T e^{-st}f(t)\,dt$$

Applying the infinite geometric series sum $\sum_{n=0}^{\infty} r^n = \frac{1}{1-r}$ (for $\text{Re}(s) > 0$):
$$\boxed{F(s) = \frac{\displaystyle\int_0^T e^{-st}f(t)\,dt}{1 - e^{-sT}}}$$
