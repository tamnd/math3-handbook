---
title: Balls, bins and the cube
---

The bounded differences inequality needs independent coordinates and a function that changes little when one coordinate changes. This section applies it to three such functions.

## Empty bins

Throw $m$ balls into $n$ bins, each ball uniform and independent of the others, and let $Z$ be the number of empty bins. P3 showed that a move of one ball changes $Z$ by at most 1. So @thm:expo-bounded-differences with the $m$ bins of the balls as coordinates and $c_k = 1$ gives $\mathbb{P}(Z - \mathbb{E}Z \ge s) \le e^{-2s^2/m}$. For $m = n = 100$ we have $\mathbb{E}Z = 36.6032$, and for $s = 10$ the bound is $e^{-2} \approx 0.135$, against $e^{-1/2} \approx 0.607$ in P3. The samples of P3 give about $0.0008$. The scale of the bound is still wrong, since the standard deviation of $Z$ is about 3.1 and not 10.

## The independence number

The independence number $\alpha(G)$ is the largest size of an independent set of $G$ (D1, @def:col-clique-independent).

::: proposition prop:expo-independence (The independence number is close to its mean) {lean="none: rests on cor:expo-graph-lipschitz"}
Let $G = G(n, p)$ with $n \ge 2$ and $0 \le p \le 1$. For each $\lambda > 0$,
$$ \mathbb{P}\big( |\alpha(G) - \mathbb{E}\alpha(G)| \ge \lambda \sqrt{n - 1} \big) \le 2 e^{-2\lambda^2} . $$
:::

::: proof
The function $\alpha$ is vertex Lipschitz. Let $H$ and $H'$ agree on every pair that does not contain $v$, and let $I$ be an independent set of $H$ of size $\alpha(H)$. Then $I \setminus \{v\}$ is independent in $H'$, so $\alpha(H') \ge \alpha(H) - 1$, and by symmetry $|\alpha(H) - \alpha(H')| \le 1$. Part 2 of @cor:expo-graph-lipschitz bounds each tail by $e^{-2\lambda^2}$, and the two tails add.
:::

@fig:expo-independence shows how weak the proposition is for $p = 1/2$. The complement of $G(n, 1/2)$ is again $G(n, 1/2)$, so $\alpha(G)$ has the law of the clique number. By @thm:smm-clique-two-point of Chapter 3 it takes one of two values whp for all large $n$. The proposition gives a window of the size $\sqrt{n}$ for a quantity of the size $2\log_2 n$. Its value is that it holds for every $p$.

::: figure fig:expo-independence {fig=d4-expo-independence width=1}
The law of the independence number $\alpha$ of $G(100, 1/2)$ from 400 samples (seed 9): 2, 306, 89 and 3 graphs have $\alpha = 8, 9, 10, 11$, and the sample mean is $\bar{\alpha} = 9.2325$. The bracket has the half width $\lambda \sqrt{99} = 12.18$ for $\lambda = 1.2239$, centered at the sample mean. Outside the same window around $\mathbb{E}\alpha$ the proposition allows probability at most 0.1.
:::

## Large sets in the cube

The method applies to any finite product of probability spaces. Let $\Omega = \Omega_1 \times \cdots \times \Omega_N$ with finite sets $\Omega_k$, and let $\xi = (\xi_1, \dots, \xi_N)$ have independent coordinates. Its law is the [[product-measure|product measure]] of the laws of the $\xi_k$ (N6, @def:fub-product-measure). The Hamming distance $d_H(x, y)$ is the number of coordinates in which $x$ and $y$ differ (N3, @def:ms-hamming-distance). For a nonempty set $A \subseteq \Omega$ let $d_H(x, A) = \min_{y \in A} d_H(x, y)$.

::: theorem thm:expo-cube (Most points are near a large set) {lean="none: rests on thm:expo-bounded-differences"}
Let $\Omega$ and $\xi$ be as above, let $0 < \varepsilon < 1$, and let $A \subseteq \Omega$ with $\mathbb{P}(\xi \in A) \ge \varepsilon$. Then
$$ \mathbb{P}\Big( d_H(\xi, A) \ge \sqrt{2 N \ln(1/\varepsilon)} \Big) \le \varepsilon . $$
In particular, if $A \subseteq \{0, 1\}^n$ has at least $\varepsilon 2^n$ points, then at least $(1 - \varepsilon) 2^n$ points $x$ of the cube satisfy $d_H(x, A) < \sqrt{2 n \ln(1/\varepsilon)}$.
:::

::: proof
Let $Z = d_H(\xi, A)$. A change of one coordinate of $x$ changes $d_H(x, y)$ by at most 1 for each $y$, so it changes $d_H(x, A)$ by at most 1. Let $\lambda = \sqrt{\ln(1/\varepsilon)/2}$, so that $e^{-2\lambda^2} = \varepsilon$, and let $w = \lambda \sqrt{N}$, which is positive since $\varepsilon < 1$. Suppose that $\mathbb{E}Z > w$. Then the lower tail of @thm:expo-bounded-differences with $c_k = 1$ gives
$$ \mathbb{P}(\xi \in A) = \mathbb{P}(Z = 0) \le \mathbb{P}(Z - \mathbb{E}Z \le -\mathbb{E}Z) \le e^{-2 (\mathbb{E}Z)^2/N} < e^{-2w^2/N} = \varepsilon , $$
against the choice of $A$. So $\mathbb{E}Z \le w$. Then
$$ \mathbb{P}(Z \ge 2w) \le \mathbb{P}(Z - \mathbb{E}Z \ge w) \le \varepsilon , $$
and $2w = \sqrt{2 N \ln(1/\varepsilon)}$. For the cube take $\Omega_k = \{0, 1\}$ with the uniform law, so that $\mathbb{P}(\xi \in A) = |A|/2^n$.
:::

For a set of measure at least $\varepsilon$, the theorem puts most of the cube within the distance $O(\sqrt{n})$ of it, although the diameter of the cube is $n$. @fig:expo-cube shows a Hamming ball, a set with a small neighborhood, and the radius 60.70 of the theorem compares with the radius 46 that this set needs. This is an isoperimetric inequality on the cube. @exr:expo-cube-half compares the theorem with Hoeffding's inequality for a half cube.

::: figure fig:expo-cube {fig=d4-expo-cube width=1}
The law of the weight of a point of the cube $\{0, 1\}^{400}$. The set $A$ of the points of weight at most 177 has the measure $0.01216 \ge 0.01$. A point of weight $w > 177$ is at the distance $w - 177$ from $A$, so the neighborhood of radius $t$ is the set of the points of weight at most $177 + t$. For $\varepsilon = 0.01$ @thm:expo-cube gives the radius $20 \sqrt{2 \ln 100} = 60.70$. The neighborhood of radius 60 has the measure $1 - 8.5 \cdot 10^{-5}$, and the measure first reaches 0.99 at the radius 46.
:::

::: check chk:expo-applications
1. For $n = 100$ and the level 0.05, what window does @prop:expo-independence give?
2. Why does the proof of @thm:expo-cube need $\varepsilon < 1$?
3. In the cube $\{0, 1\}^{400}$, let $A$ be the set of the points of weight at most 177. What does @thm:expo-cube say about the points of weight at least 238?
:::
