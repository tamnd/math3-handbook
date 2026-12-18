---
title: Growth and the theorem of Perron and Frobenius
---

The full shift on $N$ symbols has $N^n$ words of length $n$. A subshift of finite type has fewer, and the counts of @sec:symb-sft show how many: the golden mean shift has $F_{n+2}$ words, which grow as $\varphi^n$. This section finds the rate of growth for every irreducible matrix, as the Perron root (A2, @thm:man-perron-frobenius), and it reads off from the matrix whether the shift mixes its points.

## The rate of growth

::: theorem thm:symb-growth (Growth of the words)
Let $A$ be an irreducible matrix of $0$s and $1$s, and let $\lambda$ be its Perron root, the eigenvalue $r$ of @thm:man-perron-frobenius. There are constants $0 < c \le C$ with
$$ c\, \lambda^n \le W_n \le C\, \lambda^n $$ {#eq:symb-growth}
for all $n \ge 1$, where $W_n$ is the number of allowed words of length $n$ in $\Sigma_A$. In particular $\frac1n \log W_n \to \log \lambda$. If $A$ is primitive, then also $\operatorname{tr} A^n / \lambda^n \to 1$.
:::

::: proof
By @thm:man-perron-frobenius there is a vector $x > 0$ with $Ax = \lambda x$. Let $m$ and $M$ be its least and its largest entry, and let $\mathbf 1$ be the vector of $1$s. Then $m \mathbf 1 \le x \le M \mathbf 1$ entry by entry. The matrix $A^{n-1}$ has nonnegative entries, so it keeps these inequalities, and $A^{n-1} x = \lambda^{n-1} x$. Summing the entries,
$$ m\, W_n \le \mathbf 1^{\mathsf T} A^{n-1} x = \lambda^{n-1}\, \mathbf 1^{\mathsf T} x \le M\, W_n , $$
since $W_n = \mathbf 1^{\mathsf T} A^{n-1} \mathbf 1$. So @eq:symb-growth holds with $c = \mathbf 1^{\mathsf T} x / (M \lambda)$ and $C = \mathbf 1^{\mathsf T} x / (m \lambda)$. Taking logarithms and dividing by $n$ gives the limit.

If $A$ is primitive, the eigenvalue $\lambda$ is simple and the other eigenvalues $\lambda_2, \ldots, \lambda_N$ have $|\lambda_k| < \lambda$, by @thm:man-perron-frobenius. The trace is the sum of the eigenvalues with their multiplicities, so $\operatorname{tr} A^n = \lambda^n + \sum_{k \ge 2} \lambda_k^n$, and the sum divided by $\lambda^n$ tends to $0$.
:::

The number $\log \lambda$ measures how fast the choices multiply: after $n$ symbols there are about $\lambda^n$ possible continuations. Chapter 10 calls it the topological entropy of the shift of $\Sigma_A$. For the golden mean shift, $\lambda = \varphi$ and $W_n = F_{n+2}$, close to $\varphi^{n+2}/\sqrt5$. For the matrix $B$ of @eq:symb-matrix-b, $\lambda = 1.4656$, the real root of $t^3 - t^2 - 1$. @fig:symb-growth compares the three rates.

::: figure fig:symb-growth {fig=n10-symb-growth panels=1 width=0.8}
The numbers $W_n$ of allowed words of length $n$, for $n = 1, \ldots, 16$, on a logarithmic scale. They are shown for the full shift on two symbols ($W_n = 2^n$), the golden mean shift ($W_n = F_{n+2}$, with $W_{16} = 2584$) and the shift of the matrix $B$ ($W_{16} = 872$). The dashed lines have the slopes $\log \lambda$ for $\lambda = 2$, $\varphi = 1.6180$ and $1.4656$, the Perron roots. The counts come from @alg:symb-count and agree with a search of all words for $n \le 10$.
:::

The growth rate does not change under conjugacy. If $h$ is a conjugacy from the shift of $\Sigma_A$ to the shift of $\Sigma_{A'}$, then $h$ maps the points with $\sigma^n(s) = s$ one to one onto those of $\Sigma_{A'}$. So $\operatorname{tr} A^n = \operatorname{tr} A'^n$ for all $n$, and for primitive matrices the Perron roots agree. So the full shift on two symbols, the golden mean shift and the shift of $B$ are three different systems.

## Transitive and mixing shifts

How well does the shift mix the points of $\Sigma_A$? Two properties measure it, for a continuous map $f$ of a metric space $X$.

::: definition def:symb-transitive (Transitive and mixing maps)
The map $f$ is **topologically transitive** if for every two nonempty open sets $U$ and $V$ of $X$ there is an $n \ge 1$ with $f^n(U) \cap V \ne \emptyset$. It is **topologically mixing** if for every two nonempty open sets $U$ and $V$ there is an $n_0$ with $f^n(U) \cap V \ne \emptyset$ for all $n \ge n_0$.
:::

A mixing map is transitive. A map with a dense orbit, on a space without isolated points, is transitive. A dense orbit visits each open set $V$ infinitely often there, since $V$ minus the first $k$ points of the orbit is still open and nonempty. So if the orbit of $x$ meets $U$ at the time $k$, it meets $V$ at some later time $m > k$, and $f^{m-k}(U) \cap V$ contains $f^m(x)$. So the full shift is transitive by @prop:symb-dense-orbit. It is also mixing: if $U \supseteq [u]$ and $V \supseteq [v]$, then the sequence $u\, w\, v\, 000\ldots$ lies in $U$ and is mapped into $V$ by $\sigma^{|u| + |w|}$ for every word $w$, so every $n \ge |u|$ works.

::: theorem thm:symb-transitive (Transitive and mixing subshifts)
Let $A$ be a matrix of $0$s and $1$s with a $1$ in every row and every column.

1. The shift of $\Sigma_A$ is topologically transitive if and only if $A$ is irreducible.
2. The shift of $\Sigma_A$ is topologically mixing if and only if $A$ is primitive.
:::

::: proof
We prove that the matrix condition suffices; the converses are @exr:symb-transitive-proof. Let $U$ and $V$ be nonempty open sets of $\Sigma_A$. By @prop:symb-cylinders they contain sets $[u] \cap \Sigma_A$ and $[v] \cap \Sigma_A$, both nonempty, with allowed words $u = u_0 \ldots u_{k-1}$ and $v$. Pick a point $t \in [v] \cap \Sigma_A$.

Let $A$ be irreducible. There is a path of some length $\ell \ge 1$ from $u_{k-1}$ to $v_0$, say $u_{k-1}, p_1, \ldots, p_{\ell - 1}, v_0$. The sequence $s = u_0 \ldots u_{k-1} p_1 \ldots p_{\ell - 1} t$ is allowed, it lies in $U$, and $\sigma^{k - 1 + \ell}(s) = t \in V$. So the shift is transitive.

Let $A$ be primitive, with $A^m > 0$. Then $A^n > 0$ for all $n \ge m$: the entry $(A^{n+1})_{ij} = \sum_q A_{iq} (A^n)_{qj}$ is positive, since row $i$ of $A$ has a $1$. So there are paths of every length $\ell \ge m$ from $u_{k-1}$ to $v_0$, and the construction gives $\sigma^n(U) \cap V \ne \emptyset$ for every $n \ge k - 1 + m$. So the shift is mixing.
:::

Both examples of @fig:symb-graphs are mixing. The matrix $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ is irreducible and not primitive: $\Sigma_A$ consists of the two points $\overline{01}$ and $\overline{10}$, which the shift exchanges, so it is transitive and not mixing. In general let $p$ be the greatest common divisor of the lengths of the closed walks at a vertex $i$ of an irreducible graph. It is the same for every vertex. Let walks of lengths $a$ from $i$ to $j$ and $b$ from $j$ to $i$ exist. A closed walk of length $c$ at $j$ gives closed walks of lengths $a + b$ and $a + b + c$ at $i$, so $p$ divides $c$. An irreducible matrix that is not primitive has $p \ge 2$, and its shift returns to a cylinder $[i]$ only at the multiples of $p$.

::: check chk:symb-perron
1. Find the Perron root of $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ and the number of words of length $n$ of its shift.
2. Is the shift of $\Sigma_A$ with $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ transitive? Describe $\Sigma_A$.
3. The golden mean shift has $W_{20} = F_{22} = 17711$ words of length $20$. Estimate $W_{21}$ from @thm:symb-growth.
:::
