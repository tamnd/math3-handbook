---
title: Sequences in $\mathbb{R}^n$
---

A sequence $(\mathbf{x}_k)$ of points of $\mathbb{R}^n$ gives a point $\mathbf{x}_k$ for each $k \ge 1$. Each point has $n$ coordinates, so the sequence is $n$ sequences of numbers side by side. We write $\mathbf{x}_k = (x_{k,1}, \dots, x_{k,n})$. The definition of a limit copies N1, with the norm in place of the absolute value.

::: definition def:top-sequence-limit (Limit of a sequence in $\mathbb{R}^n$)
A sequence $(\mathbf{x}_k)$ of points of $\mathbb{R}^n$ converges to $\mathbf{a} \in \mathbb{R}^n$, and we write $\mathbf{x}_k \to \mathbf{a}$, if for each $\varepsilon > 0$ there is an $N$ such that $\lVert \mathbf{x}_k - \mathbf{a} \rVert < \varepsilon$ for all $k \ge N$.
:::

::: lean def:top-sequence-limit
:::

In words, the distance $\lVert \mathbf{x}_k - \mathbf{a} \rVert$ tends to 0, and the points are eventually inside each ball $B(\mathbf{a}, \varepsilon)$. The proof of N1 (@thm:limit-unique) shows that the limit is unique: two limits $\mathbf{a}$ and $\mathbf{b}$ give $\lVert \mathbf{a} - \mathbf{b} \rVert \le \lVert \mathbf{a} - \mathbf{x}_k \rVert + \lVert \mathbf{x}_k - \mathbf{b} \rVert \to 0$. By @thm:norms-equivalent, the max norm or the 1-norm gives the same convergent sequences and the same limits.

::: proposition prop:coordinatewise-convergence (Convergence coordinate by coordinate)
A sequence $(\mathbf{x}_k)$ in $\mathbb{R}^n$ converges to $\mathbf{a}$ if and only if $x_{k,i} \to a_i$ for each coordinate $i = 1, \dots, n$.
:::

::: proof
For each $i$, @eq:rn-coordinate-bound gives $|x_{k,i} - a_i| \le \lVert \mathbf{x}_k - \mathbf{a} \rVert$. So if $\mathbf{x}_k \to \mathbf{a}$, each coordinate converges, by the squeeze theorem (@thm:squeeze). Conversely, the Euclidean norm is at most the 1-norm (@eq:rn-norm-inequalities), so
$$ \lVert \mathbf{x}_k - \mathbf{a} \rVert \le |x_{k,1} - a_1| + \dots + |x_{k,n} - a_n| . $$
If each coordinate converges, the right side is a sum of $n$ sequences that tend to 0, so it tends to 0, and $\mathbf{x}_k \to \mathbf{a}$ by the squeeze theorem.
:::

::: lean prop:coordinatewise-convergence
:::

::: example ex:top-sequence-limits (Limits in $\mathbb{R}^3$)
The sequence $\mathbf{x}_k = \big( 1/k, \ k/(k + 1), \ 2^{-k} \big)$ converges to $(0, 1, 0)$, since the three coordinates converge to 0, 1 and 0. The sequence $\mathbf{y}_k = \big( 1/k, (-1)^k \big)$ in $\mathbb{R}^2$ diverges: its second coordinate has no limit. Its points jump between two clusters, near $(0, 1)$ and near $(0, -1)$.
:::

With @prop:coordinatewise-convergence the rules of N1 for limits carry over (@thm:limit-algebra). If $\mathbf{x}_k \to \mathbf{a}$, $\mathbf{y}_k \to \mathbf{b}$ and $c_k \to c$ in $\mathbb{R}$, then $\mathbf{x}_k + \mathbf{y}_k \to \mathbf{a} + \mathbf{b}$, $c_k \mathbf{x}_k \to c\mathbf{a}$ and $\mathbf{x}_k \cdot \mathbf{y}_k \to \mathbf{a} \cdot \mathbf{b}$. Each coordinate of these sequences is a sum or a product of convergent sequences of numbers.

## Closed sets and limits

Closed sets have a test with sequences, and in practice it is the most used one.

::: proposition prop:top-closed-sequences (Closed sets contain their limits)
Let $A \subseteq \mathbb{R}^n$.

1. A point $\mathbf{a}$ lies in the closure $\overline{A}$ if and only if $\mathbf{a}$ is the limit of a sequence of points of $A$.
2. The set $A$ is closed if and only if the limit of each convergent sequence of points of $A$ lies in $A$.
:::

::: proof
1. If $\mathbf{a} \in \overline{A}$, then each ball $B(\mathbf{a}, 1/k)$ contains a point $\mathbf{x}_k$ of $A$, and $\lVert \mathbf{x}_k - \mathbf{a} \rVert < 1/k$, so $\mathbf{x}_k \to \mathbf{a}$. Conversely, if $\mathbf{x}_k \to \mathbf{a}$ with $\mathbf{x}_k \in A$, each ball $B(\mathbf{a}, r)$ contains the points $\mathbf{x}_k$ for large $k$, so it meets $A$, and $\mathbf{a} \in \overline{A}$.
2. By part 1, the limits of convergent sequences of $A$ are the points of $\overline{A}$. They all lie in $A$ exactly when $\overline{A} \subseteq A$, that is, when $A = \overline{A}$. By @prop:top-interior-closure this means that $A$ is closed.
:::

::: lean prop:top-closed-sequences
:::

For example, the unit sphere $\{\mathbf{x} : \lVert \mathbf{x} \rVert = 1\}$ is closed. If $\lVert \mathbf{x}_k \rVert = 1$ and $\mathbf{x}_k \to \mathbf{a}$, then $\lVert \mathbf{x}_k \rVert \to \lVert \mathbf{a} \rVert$ by the reverse triangle inequality (@exr:rn-reverse-triangle), so $\lVert \mathbf{a} \rVert = 1$. In the same way each set $\{\mathbf{x} : \mathbf{a} \cdot \mathbf{x} = b\}$ is closed, so hyperplanes are closed. The set $\{(x, y) : 0 < x \le 1\}$ is not closed: the points $(1/k, 0)$ lie in it, and their limit $(0, 0)$ does not.

## Cauchy sequences

A sequence $(\mathbf{x}_k)$ in $\mathbb{R}^n$ is a [Cauchy sequence]{.idx} if for each $\varepsilon > 0$ there is an $N$ with $\lVert \mathbf{x}_k - \mathbf{x}_l \rVert < \varepsilon$ for all $k, l \ge N$. The definition does not name a limit, and that is its use: we can test it with the terms of the sequence and nothing more.

::: proposition prop:top-cauchy-complete (Cauchy sequences converge)
Each Cauchy sequence in $\mathbb{R}^n$ converges.
:::

::: proof
By @eq:rn-coordinate-bound, $|x_{k,i} - x_{l,i}| \le \lVert \mathbf{x}_k - \mathbf{x}_l \rVert$, so each coordinate sequence $(x_{k,i})_k$ is a Cauchy sequence of numbers. By the Cauchy criterion of N1 (@thm:cauchy-criterion) it converges to some $a_i$. By @prop:coordinatewise-convergence, $\mathbf{x}_k \to (a_1, \dots, a_n)$.
:::

::: lean prop:top-cauchy-complete
:::

Chapter 8 uses this proposition to find the inverse of a map as the limit of a sequence of approximations, without knowing the limit in advance.

::: check chk:top-sequences
1. Find the limit of $\mathbf{x}_k = \big( (k + 1)/(2k), \ (1 - 1/k)^2 \big)$.
2. Use sequences to show that the set $\{(x, y) : x^2 + y^2 < 1\}$ is not closed.
:::
