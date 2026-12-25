---
title: Several types
---

Often not all individuals are alike. A child is not an adult, and a person in a city meets more people than a person in a village. A line with several types has a matrix in place of the mean $m$.

::: definition def:brp-multitype (Multitype branching process)
A **multitype branching process** with the types $1, \ldots, d$ has for each type $i$ a law of a random vector $\xi^{(i)} = (\xi^{(i)}_1, \ldots, \xi^{(i)}_d)$ of nonnegative integers. An individual of type $i$ has $\xi^{(i)}_j$ children of type $j$, independently of all other individuals. The row vector $Z_n \in \{0, 1, \ldots\}^d$ counts the members of each type in generation $n$. The mean matrix $M$ has the entries $M_{ij} = \mathbb{E}[\xi^{(i)}_j]$, which we assume to be finite.
:::

::: lean def:brp-multitype
:::

Given $Z_n = z$, the mean of $Z_{n+1}$ is $zM$, so $\mathbb{E}[Z_n] = Z_0 M^n$ for a fixed start. Let $q_i$ be the extinction probability from one individual of type $i$, and
$$ f_i(s) = \mathbb{E}\Big[ \prod_{j=1}^d s_j^{\xi^{(i)}_j} \Big] , \qquad s \in [0, 1]^d . $$
The first generation gives $\mathbb{P}(Z_{n+1} = 0 \mid Z_0 = e_i) = f_i(s)$, where $s_j = \mathbb{P}(Z_n = 0 \mid Z_0 = e_j)$ and $e_i$ is one individual of type $i$. So with $f = (f_1, \ldots, f_d)$ the iterates $f_n(0)$ increase to $q = (q_1, \ldots, q_d)$, as for one type.

Two things can go wrong. First, some type may never appear among the descendants of another type. We exclude this by the condition that $M$ is primitive: some power $M^k$ has only positive entries. Second, each individual may have exactly one child, almost surely. Then the line never dies out. We call such a process singular.

::: lemma lem:brp-perron (The largest eigenvalue) {lean="none: the Perron-Frobenius theorem is not in Mathlib, which has only the definition Matrix.IsPrimitive"}
Let $M$ be a primitive matrix with nonnegative entries. There are $\rho > 0$ and a vector $u$ with positive entries such that $Mu = \rho u$. Each eigenvalue $\lambda$ of $M$ has $\lvert \lambda \rvert \le \rho$.
:::

::: proof
Write $x \ge y$ if this holds in each entry. Let $\rho$ be the largest number $r$ such that $Mx \ge r x$ for some $x \ge 0$ with the sum of entries 1. It exists by compactness, and it is positive: no row of $M$ is zero, so $x = (\frac1d, \ldots, \frac1d)$ works for some $r > 0$. Let $Mu \ge \rho u$ for such an $x = u$. If $w = Mu - \rho u$ were not zero, then $M^k w > 0$ in each entry. With $y = M^k u > 0$ this says $My > \rho y$ in each entry, so $\rho$ was not the largest number. Hence $Mu = \rho u$, and $u = \rho^{-k} M^k u > 0$. If $Mz = \lambda z$ with a complex $z \ne 0$, then $M \lvert z \rvert \ge \lvert \lambda \rvert \lvert z \rvert$ by the triangle inequality, so $\lvert \lambda \rvert \le \rho$.
:::

This is a part of the theorem of Perron and Frobenius [@seneta2006, Chapter 1]. The number $\rho$ takes the place of $m$, and $u_i$ is a value for one individual of type $i$. The total value $Z_n \cdot u = \sum_i Z_{n,i} u_i$ grows by the factor $\rho$ on average.

::: proposition prop:brp-multitype (Extinction with several types) {lean="none: the proof rests on the Perron-Frobenius theorem, which is not in Lean yet"}
Let $M$ be primitive, and let the process not be singular. If $\rho \le 1$, then $q_i = 1$ for each type $i$. If $\rho > 1$, then $q_i < 1$ for each type $i$.
:::

::: proof
*Let $\rho > 1$.* We look at $f$ near $(1, \ldots, 1)$. Let $\lvert x \rvert$ be the sum of the entries of $x$, and replace $\xi^{(i)}$ by $0$ if $\lvert \xi^{(i)} \rvert > K$. By monotone convergence there is a $K$ such that the new mean matrix $M'$ has $M'u \ge r u$ with some $r > 1$. Numbers $a_l \in [0, 1]$ satisfy $1 - \prod_l (1 - a_l) \ge \sum_l a_l - \frac12 (\sum_l a_l)^2$. So for small $\varepsilon > 0$ and $s = (1, \ldots, 1) - \varepsilon u$,
$$ 1 - f_i(s) \ge \varepsilon (M'u)_i - \tfrac12 \varepsilon^2 K^2 \max_j u_j^2 \ge \varepsilon r u_i - \tfrac12 \varepsilon^2 K^2 \max_j u_j^2 \ge \varepsilon u_i . $$
This is $f(s) \le s$. As $f$ is increasing in each variable and $0 \le s$, induction gives $f_n(0) \le s$, so $q \le s$ and $q_i \le 1 - \varepsilon u_i < 1$.

*Let $\rho \le 1$.* Then $Z_n \cdot u$ is a nonnegative supermartingale, so it converges almost surely. Below each bound it has only finitely many possible values, so it is constant from some time on. If $\rho < 1$, its mean $\rho^n \, \mathbb{E}[Z_0 \cdot u]$ tends to $0$, and the constant is $0$. Let $\rho = 1$, and suppose that the constant is some $c > 0$ with positive probability.

We claim that for some type $j$ the variable $\xi^{(j)} \cdot u$ is not constant. Its mean is $(Mu)_j = u_j$. If all these variables were constant, an individual whose value is the smallest one would have exactly one child, again with the smallest value. As $M$ is primitive, its descendants reach each type, so all $u_i$ would be equal. Then each individual would have exactly one child, and the process would be singular.

The set $H$ of the $z$ with $z \cdot u = c$ is finite. From each $z \in H$ a type $j$ of the claim appears $k$ generations later with positive probability, because $M^k > 0$. In the next step the value changes with positive probability, since a sum of independent variables that are not all constant is not constant. So there is an $\varepsilon > 0$ such that from each $z \in H$ the value leaves $c$ within $k + 1$ steps with probability at least $\varepsilon$. By the Markov property the value stays at $c$ for $l(k + 1)$ steps with probability at most $(1 - \varepsilon)^l$. Hence it stays forever with probability $0$, a contradiction.
:::

::: example ex:brp-two-types (Two groups that infect each other)
Let the numbers of children be independent Poisson variables with the means
$$ M = \begin{pmatrix} 0.9 & 0.6 \\ 0.2 & 0.5 \end{pmatrix} . $$
For example, a person of type 1 infects a Poisson number of people with the mean $1.5$, and each of them is of type 1 with probability $0.6$, independently (@exr:dl-poisson-thinning). The characteristic polynomial is $\lambda^2 - 1.4 \lambda + 0.33$, with the roots $1.1$ and $0.3$. So $\rho = 1.1 > 1$, and $u = (3, 1)$. Each type by itself would die out, since $0.9 < 1$ and $0.5 < 1$, but together they can survive. An individual of type 2 has only $0.7$ children on average, and still it can found an infinite line. The iteration gives $q_1 = 0.7909$ and $q_2 = 0.9227$. In the long run both types are equally frequent, because $(1, 1) M = 1.1 \, (1, 1)$.
:::

The last sentence uses the other half of the theory. If $\rho > 1$, $M$ is primitive and $v > 0$ is the row vector with $vM = \rho v$ and $v \cdot u = 1$, then $Z_n / \rho^n \to W v$ almost surely with one random number $W \ge 0$. Kesten and Stigum proved that $\mathbb{P}(W > 0) > 0$ if and only if $\mathbb{E}[\xi^{(i)}_j \log^+ \xi^{(i)}_j] < \infty$ for all $i, j$ [@kestenstigum1966]. We do not prove this.

::: pitfall pit:brp-primitive (A mean matrix that is not primitive)
Let the numbers of children be independent Poisson variables with the means $M = \begin{pmatrix} 1.2 & 0.3 \\ 0 & 0.5 \end{pmatrix}$. The largest eigenvalue is $1.2 > 1$, but an individual of type 2 has only children of type 2, with the mean $0.5$. So $q_2 = 1$, while $q_1 < 1$. No power of $M$ has a positive entry in the lower left corner. If $M$ is not primitive, one number $\rho$ need not decide for all types.
:::

::: check chk:brp-multitype
1. An individual of type 1 has one child of type 2, and an individual of type 2 has 0 or 2 children of type 1, with probability $\frac12$ each. Is $M$ primitive? Does the line die out?
2. In the example, which is larger, $q_1$ or $q_2$? Give the reason before you look.
3. Where does the proof for $\rho > 1$ use that $u$ has only positive entries?
:::
