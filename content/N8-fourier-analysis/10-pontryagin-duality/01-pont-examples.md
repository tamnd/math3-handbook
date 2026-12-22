---
title: Four transforms, one pattern
---

A wave on the line is a function $e^{2\pi i x \xi}$, and a wave on the circle is $e_n(\theta) = e^{in\theta}$. For a sequence, the number $e^{in\theta}$ has another reading: $\theta$ is fixed and $n$ varies. Then $n \mapsto e^{in\theta}$ is a wave on $\mathbb{Z}$. On $\mathbb{Z}/N\mathbb{Z}$ the waves are $\chi_k(j) = e^{2\pi i jk/N}$. All of them satisfy one equation,
$$ \chi(x + y) = \chi(x) \, \chi(y) , \qquad |\chi(x)| = 1 . $$ {#eq:pont-wave}
Each transform integrates $f$ against the conjugate of a wave:

| group | element | wave | transform of $f$ |
| --- | --- | --- | --- |
| the circle | $\theta$ | $e^{in\theta}$, $n \in \mathbb{Z}$ | $\frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta) e^{-in\theta} \, d\theta$ |
| $\mathbb{R}$ | $x$ | $e^{2\pi i x\xi}$, $\xi \in \mathbb{R}$ | $\int_{\mathbb{R}} f(x) e^{-2\pi i x \xi} \, dx$ |
| $\mathbb{Z}$ | $n$ | $e^{in\theta}$, $\theta$ in the circle | $\sum_{n} f(n) e^{-in\theta}$ |
| $\mathbb{Z}/N\mathbb{Z}$ | $j$ | $e^{2\pi i jk/N}$, $k \in \mathbb{Z}/N\mathbb{Z}$ | $\sum_{j} f(j) e^{-2\pi i jk/N}$ |

The integral or sum in the last column is invariant: it does not change when $f$ is replaced by a translate $f(\cdot - h)$. The factor in front is a choice. We have $\frac{1}{2\pi}$ for the circle, so that the whole circle has measure $1$. In the last row we count the points, while Chapter 9 takes the mean over the $N$ points. Section 10.6 shows how such a choice on the group fixes the factor in the inversion formula.

::: example ex:pont-decay (One function on four groups)
Take a function that decays from its peak at $0$ at a constant rate.

1. On $\mathbb{R}$ let $f(x) = e^{-|x|}$. Then $\hat f(\xi) = \frac{1}{1 + 2\pi i \xi} + \frac{1}{1 - 2\pi i \xi} = \frac{2}{1 + 4\pi^2 \xi^2}$.
2. On $\mathbb{Z}$ let $f(n) = 2^{-|n|}$. Two geometric series give
$$ \sum_{n \in \mathbb{Z}} 2^{-|n|} e^{-in\theta} = \frac{1}{1 - \frac12 e^{-i\theta}} + \frac{1}{1 - \frac12 e^{i\theta}} - 1 = \frac{3}{5 - 4\cos\theta} . $$ {#eq:pont-geometric}
3. On the circle let $f(\theta) = \frac{3}{5 - 4\cos\theta}$. By @eq:pont-geometric its coefficients are $\hat f(n) = 2^{-|n|}$, since the series converges uniformly.
4. On $\mathbb{Z}/8\mathbb{Z}$ let $f(j) = 2^{-|j|}$, where $|j|$ is the distance from $j$ to $0$, so $f$ has the values $1, \frac12, \frac14, \frac18, \frac1{16}, \frac18, \frac14, \frac12$. The transform is $\frac{45}{16}$ at $k = 0$ and $\frac{5}{16}$ at $k = 4$.
:::

Items 2 and 3 are the same pair read in both directions. The function on the circle has a transform on $\mathbb{Z}$, and the transform of that is the function on the circle, up to the sign of $\theta$. The line and $\mathbb{Z}/8\mathbb{Z}$ stay with themselves. In all four cases the transform is positive, and Section 10.5 explains what this says about $f$.

The four rows raise the same questions, and we answer them for all groups at once.

- Which groups have an invariant integral? Section 10.2 takes the locally compact ones and defines $L^1(G)$ with its convolution.
- Do the waves of $G$ themselves form a group with a topology? Section 10.3 constructs it, and Section 10.4 uses it as the domain of $\hat f$.
- Which functions are the transforms of positive measures? Section 10.5 answers this with Bochner's theorem.
- Which factor stands in the inversion formula? Section 10.6 fixes it by the measure on the dual group.
- What are the waves of the group of waves? Section 10.7 shows that they are the points of $G$.

Not every statement here has a complete proof in this chapter. We prove the construction of the dual group and the Riemann-Lebesgue lemma for every group. Bochner's theorem is proved on $\mathbb{R}^n$, inversion and Plancherel's theorem in the four cases of the table, and duality for products of these groups. For the general forms we give the sources.

::: check chk:pont-examples
1. Show that a function $\chi$ on $\mathbb{Z}$ with @eq:pont-wave is determined by $\chi(1)$.
2. Evaluate @eq:pont-geometric at $\theta = 0$ and at $\theta = \pi$.
3. Is $\cos 2\pi x \xi$, for a fixed $\xi \ne 0$, a solution of @eq:pont-wave on $\mathbb{R}$?
:::
