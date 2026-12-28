---
title: Plancherel, Parseval and weights
---

In @sec:wcub-opening the squares of the four coefficients of the majority had the sum 1. Now we see why, and what the squares mean.

::: theorem thm:wcub-parseval (Plancherel and Parseval) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
For all $f, g \colon \{-1, 1\}^n \to \mathbb{R}$,

$$ \langle f, g \rangle = \sum_{S \subseteq [n]} \hat{f}(S) \hat{g}(S) , \qquad \lVert f \rVert_2^2 = \sum_{S \subseteq [n]} \hat{f}(S)^2 . $$ {#eq:wcub-plancherel}

If $f$ is Boolean, then $\sum_S \hat{f}(S)^2 = 1$.
:::

::: proof
This is the identity for coordinates in an orthonormal basis (@prop:orth-parseval), with the basis of characters from @thm:wcub-expansion. We also give the computation. Insert the expansions of $f$ and $g$ and use that the inner product is bilinear:

$$ \langle f, g \rangle = \sum_{S} \sum_{T} \hat{f}(S) \hat{g}(T) \langle \chi_S, \chi_T \rangle = \sum_S \hat{f}(S) \hat{g}(S) , $$

by part 3 of @lem:wcub-characters. With $g = f$ we get the second formula. A Boolean $f$ has $f(x)^2 = 1$ at each point, so $\lVert f \rVert_2^2 = \mathbb{E}[f^2] = 1$.
:::

The first formula is Plancherel's identity and the second is Parseval's identity. For the majority of three bits, Parseval's identity is $4 \cdot \frac{1}{4} = 1$. This was no accident: it holds for every Boolean function.

::: proposition prop:wcub-mean-variance (Mean, variance and covariance) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
For all $f, g \colon \{-1, 1\}^n \to \mathbb{R}$,

$$ \mathbb{E}[f] = \hat{f}(\emptyset) , \qquad \operatorname{Var}(f) = \sum_{S \ne \emptyset} \hat{f}(S)^2 , \qquad \operatorname{Cov}(f, g) = \sum_{S \ne \emptyset} \hat{f}(S) \hat{g}(S) . $$

If $f$ is Boolean, then $\operatorname{Var}(f) = 1 - \mathbb{E}[f]^2 = 4 \Pr[f = 1] \Pr[f = -1]$.
:::

::: proof
First, $\hat{f}(\emptyset) = \mathbb{E}[f \chi_\emptyset] = \mathbb{E}[f]$. The [[covariance|covariance]] is $\operatorname{Cov}(f, g) = \mathbb{E}[f g] - \mathbb{E}[f] \mathbb{E}[g]$. By @thm:wcub-parseval, $\mathbb{E}[f g] = \sum_S \hat{f}(S) \hat{g}(S)$, and the term with $S = \emptyset$ is $\mathbb{E}[f] \mathbb{E}[g]$. Take it away, and the formula for the covariance follows. The [[variance|variance]] is $\operatorname{Var}(f) = \operatorname{Cov}(f, f)$.

For Boolean $f$, Parseval gives $\sum_S \hat{f}(S)^2 = 1$, so $\operatorname{Var}(f) = 1 - \hat{f}(\emptyset)^2$. Let $p = \Pr[f = 1]$. Then $\mathbb{E}[f] = p - (1 - p) = 2p - 1$, and $1 - (2p - 1)^2 = 4p(1 - p)$.
:::

A Boolean function is *balanced* if $\mathbb{E}[f] = 0$, that is, if it takes each value at half of the points. Then $\operatorname{Var}(f) = 1$, and all its weight sits on nonempty sets.

## Weights

The squares of the coefficients tell how much of $f$ lives at each degree.

::: definition def:wcub-weight (Fourier weight) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
For $f \colon \{-1, 1\}^n \to \mathbb{R}$ and $0 \le k \le n$, the **Fourier weight** of $f$ at degree $k$, or at *level* $k$, is

$$ W^k[f] = \sum_{|S| = k} \hat{f}(S)^2 . $$

We write $W^{\le k}[f] = \sum_{j \le k} W^j[f]$ and $W^{\ge k}[f] = \sum_{j \ge k} W^j[f]$. The part of $f$ of degree $k$ is $f^{=k} = \sum_{|S| = k} \hat{f}(S) \chi_S$, and $f^{\le k} = \sum_{|S| \le k} \hat{f}(S) \chi_S$.
:::

By @thm:wcub-parseval, $W^k[f] = \lVert f^{=k} \rVert_2^2$, and the parts $f^{=0}, \dots, f^{=n}$ are orthogonal with the sum $f$. For a Boolean $f$ the weights $W^0[f], \dots, W^n[f]$ are nonnegative and have the sum 1.

More is true. For a Boolean $f$, the $2^n$ numbers $\hat{f}(S)^2$ are nonnegative and have the sum 1. So they are a probability distribution on the subsets of $[n]$. Let $\boldsymbol{S}$ be a random set with $\Pr[\boldsymbol{S} = S] = \hat{f}(S)^2$. Then $W^k[f]$ is the probability that $\boldsymbol{S}$ has $k$ elements, and $\deg f$ is the largest size that $\boldsymbol{S}$ takes with positive probability.

::: example ex:wcub-majority-five (The majority of five bits)
Let $f = \mathrm{Maj}_5$. By the argument of @ex:wcub-majority-expansion, $\hat{f}(S) = 0$ for $|S|$ even. A permutation of the coordinates does not change $f$, so $\hat{f}(S)$ depends only on $|S|$.

The voter 1 loses when at least three of the four other voters vote against $x_1$. This has the probability $\frac{4 + 1}{16} = \frac{5}{16}$, so @prop:wcub-distance gives $\hat{f}(\{1\}) = 1 - \frac{10}{16} = \frac{3}{8}$. For $S = [5]$, sort the points by the number $j$ of signs $-1$. There are $\binom{5}{j}$ of them, $\chi_{[5]} = (-1)^j$, and $f = 1$ for $j \le 2$ and $f = -1$ for $j \ge 3$. So

$$ \hat{f}([5]) = \frac{1}{32} \big( (1 - 5 + 10) - (-10 + 5 - 1) \big) = \frac{12}{32} = \frac{3}{8} . $$

Let $c$ be the coefficient at the ten sets of size 3. Parseval gives $5 \cdot \frac{9}{64} + 10 c^2 + \frac{9}{64} = 1$, so $c^2 = \frac{1}{64}$. @prop:wcub-majority in @sec:wcub-catalogue gives the sign, $c = -\frac{1}{8}$. The weights are

$$ W^1[f] = \frac{45}{64} , \qquad W^3[f] = \frac{10}{64} , \qquad W^5[f] = \frac{9}{64} . $$
:::

@fig:wcub-spectrum draws these squares above the 32 subsets of $[5]$. For the majority of three bits the weights are $W^1 = 3 \cdot \frac{1}{4} = \frac{3}{4}$ and $W^3 = \frac{1}{4}$.

::: figure fig:wcub-spectrum {fig=d9-wcub-spectrum width=0.95}
The squares $\hat{f}(S)^2$ for $f = \mathrm{Maj}_5$, above the subsets $S$ of $[5]$ in rows by size. Each set is written by its elements, as $134$ for $\{1, 3, 4\}$. The area of each disk is proportional to $\hat{f}(S)^2$, and a set with $\hat{f}(S) = 0$ has a small dot and no disk. The rows of size 1, 3 and 5 carry $\frac{45}{64}$, $\frac{10}{64}$ and $\frac{9}{64}$ of the mass.
:::

::: pitfall pit:wcub-sums-means (Means, not sums)
Parseval's identity in this form needs the probability measure. With the counting measure, $\sum_x f(x)^2 = 2^n \sum_S \hat{f}(S)^2$. Mixing the two conventions loses a factor $2^n$.
:::

::: check chk:wcub-parseval

1. A Boolean function on 3 bits has $\hat{f}(\emptyset) = \frac{1}{2}$. What is $\operatorname{Var}(f)$, and how many points have $f(x) = -1$?
2. Can a Boolean function have exactly three nonzero coefficients, each equal to $\frac{1}{\sqrt{3}}$ in absolute value?
3. Compute $\operatorname{Cov}(x_1, \mathrm{Maj}_5)$ and $W^{\le 1}[\mathrm{Maj}_5]$.
:::
