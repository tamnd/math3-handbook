---
title: Summary
---

1. De Moivre's formula: if $z = r(\cos\theta + i\sin\theta)$ with $r > 0$, then $z^n = r^n(\cos n\theta + i\sin n\theta)$ for every integer $n$.
2. To compute $z^n$, raise $|z|$ to the power $n$ and multiply an argument by $n$. The result $n\theta$ is an argument of $z^n$, often not the principal one.
3. The formula is for integers $n$ only. Angles that give the same number give different numbers after a division by $2$.
4. Expanding $(\cos\theta + i\sin\theta)^n$ and comparing parts gives $\cos n\theta$ and $\sin n\theta$, for example $\cos 3\theta = 4\cos^3\theta - 3\cos\theta$.
5. For $|z| = 1$, $z^n + z^{-n} = 2\cos n\theta$ and $z^n - z^{-n} = 2i\sin n\theta$. Expanding $(z + z^{-1})^n$ writes $\cos^n\theta$ with cosines of multiples of $\theta$.
6. The sum $\sum_{k = 0}^{n - 1} \cos k\theta$ is the real part of a geometric series, and it equals $\frac{\sin(n\theta/2)}{\sin(\theta/2)} \cos\frac{(n - 1)\theta}{2}$ when $\theta$ is not a multiple of $2\pi$.
7. For $\theta = 2\pi/n$ the sums of $\cos k\theta$ and $\sin k\theta$ are $0$: the arrows close up into a regular polygon.
8. By definition $e^{i\theta} = \cos\theta + i\sin\theta$, and $z = re^{i\theta}$ is the exponential form of $z$. Then $e^{i\alpha}e^{i\beta} = e^{i(\alpha + \beta)}$ and $(e^{i\theta})^n = e^{in\theta}$.
9. $e^{i\alpha} = e^{i\beta}$ when and only when $\alpha - \beta$ is a multiple of $2\pi$.
10. $\cos\theta = \frac{1}{2}(e^{i\theta} + e^{-i\theta})$ and $\sin\theta = \frac{1}{2i}(e^{i\theta} - e^{-i\theta})$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $e^{i\theta}$ | the number $\cos\theta + i\sin\theta$ on the unit circle | @sec:exponential-form |
