---
title: Closed operators and the graph norm
---

An unbounded operator is not continuous, so a sequence $x_n \to x$ in its domain need not give a convergent sequence $A x_n$. The best one can ask is that the limit is right when it exists. This is the closed operator of N7 (@def:omap-closed-operator): $A$ is closed if $\Gamma(A)$ is closed in $\mathcal{H} \oplus \mathcal{H}$. In terms of sequences, $A$ is closed when
$$ x_n \in D(A) , \quad x_n \to x , \quad A x_n \to y \qquad \Longrightarrow \qquad x \in D(A) \text{ and } A x = y . $$ {#eq:ubd-closed-sequences}
A bounded operator on all of $\mathcal{H}$ is closed. By the closed graph theorem (@thm:omap-closed-graph), a closed operator with $D(A) = \mathcal{H}$ is bounded. So a closed operator that is not bounded has a domain smaller than $\mathcal{H}$, and the domain is not a closed subspace.

## The graph norm

The convergence in @eq:ubd-closed-sequences is that of $x_n$ and of $A x_n$ together. A norm on $D(A)$ measures both.

::: definition def:ubd-graph-norm (Graph norm)
Let $A$ be an operator in $\mathcal{H}$. The **graph norm** of $A$ is the norm on $D(A)$ given by
$$ \lVert x \rVert_A^2 = \lVert x \rVert^2 + \lVert A x \rVert^2 , $$ {#eq:ubd-graph-norm}
with the inner product $\langle x, y \rangle_A = \langle x, y \rangle + \langle A x, A y \rangle$.
:::

The map $x \mapsto (x, A x)$ is a linear isometry of $(D(A), \lVert \cdot \rVert_A)$ onto $\Gamma(A)$, with the norm of $\mathcal{H} \oplus \mathcal{H}$. In the graph norm, $A$ is a bounded map of $D(A)$ into $\mathcal{H}$, with norm at most $1$.

::: proposition prop:ubd-closed-graph-norm (Closed means complete in the graph norm)
An operator $A$ is closed if and only if $D(A)$ is complete in the graph norm. Then $(D(A), \langle \cdot, \cdot \rangle_A)$ is a Hilbert space.
:::

::: proof
The space $\mathcal{H} \oplus \mathcal{H}$ is complete, so a subspace of it is complete if and only if it is closed. The isometry $x \mapsto (x, A x)$ carries $(D(A), \lVert \cdot \rVert_A)$ onto $\Gamma(A)$, and an isometry carries Cauchy sequences to Cauchy sequences and convergent sequences to convergent sequences, in both directions. So $D(A)$ is complete in the graph norm if and only if $\Gamma(A)$ is complete, that is, closed. The graph norm comes from the inner product $\langle \cdot, \cdot \rangle_A$, so a complete $D(A)$ is a Hilbert space.
:::

@fig:ubd-graph draws the graph of a diagonal operator one coordinate at a time.

::: figure fig:ubd-graph {fig=n12-ubd-graph width=0.7}
The graph of the operator $A e_k = k e_k$ on $\ell^2$, seen in the plane of the $k$-th coordinates of $x$ and of $A x$: there it is the line $y = k x$, drawn for $k = 1, 2, 4, 8$. The lines turn toward the vertical axis $\{0\} \oplus \mathcal{H}$ as $k$ grows, so $A$ is not bounded, but each line meets that axis only in $0$.
:::

## Closed operators

::: example ex:ubd-multiplication-closed
Every multiplication operator $M_g$ is closed. Let $f_n \in D(M_g)$ with $f_n \to f$ and $g f_n \to h$ in $L^2$. By @thm:lsp-riesz-fischer a subsequence $f_{n_k}$ converges to $f$ almost everywhere, and by the same theorem a further subsequence has $g f_{n_k} \to h$ almost everywhere. Along it $g f_{n_k} \to g f$ at almost every point, so $h = g f$ almost everywhere. Hence $g f \in L^2$, $f \in D(M_g)$ and $M_g f = h$.
:::

For the derivative we need a bound of the values of $u$ by the graph norm. For $u \in H^1(0, 1)$ and $x, t \in [0, 1]$, @eq:ubd-ftc gives $u(x) = u(t) + \int_t^x u'$. Integrate over $t \in [0, 1]$ and use $\lVert w \rVert_1 \le \lVert w \rVert_2$ on $(0, 1)$:
$$ \max_{0 \le x \le 1} |u(x)| \le \int_0^1 |u| + \int_0^1 |u'| \le \lVert u \rVert_2 + \lVert u' \rVert_2 \le \sqrt 2 \, \lVert u \rVert_{A_{max}} . $$ {#eq:ubd-sup-bound}

::: example ex:ubd-derivative-closed
The operators $A_{max}$, $A_0$ and $A_{per}$ of @eq:ubd-four-domains are closed. Let $u_n \in H^1(0, 1)$, $u_n \to u$ and $u_n' \to v$ in $L^2(0, 1)$. Then $(u_n)$ is Cauchy in the graph norm, and by @eq:ubd-sup-bound it converges uniformly on $[0, 1]$ to a continuous function $\tilde u$. Since $u_n \to u$ in $L^2$, $\tilde u = u$ almost everywhere. For each $x$, $\big| \int_0^x (u_n' - v) \big| \le \lVert u_n' - v \rVert_2 \to 0$, so the limit of $u_n(x) = u_n(0) + \int_0^x u_n'$ is
$$ \tilde u(x) = \tilde u(0) + \int_0^x v(t) \, dt . $$
Hence $u \in H^1(0, 1)$ with $u' = v$, and $A_{max}$ is closed. Point values converge, so $u_n(0) = 0$ for all $n$ gives $u(0) = 0$, and $u_n(0) = u_n(1)$ gives $u(0) = u(1)$. So $A_0$ and $A_{per}$ are closed too.
:::

N7 proved the same for the derivative on $C^1[0, 1]$ in $C[0, 1]$ with the max norm (@prop:omap-derivative-closed). The space matters: the derivative on $C^1[0, 1]$ is not closed in $L^2(0, 1)$ (@exr:ubd-c1-not-closed).

::: example ex:ubd-cc-not-closed
The operator $A_c$ is not closed. Let $u(x) = x(1 - x)$, which lies in $D(A_0) \cap D(A_{per})$ but not in $C_c^\infty(0, 1)$. Choose a smooth $\chi \colon \mathbb{R} \to [0, 1]$ with $\chi = 0$ on $(-\infty, 1]$ and $\chi = 1$ on $[2, \infty)$, and let $\chi_n(x) = \chi(n x) \chi(n (1 - x))$ and $u_n = \chi_n u \in C_c^\infty(0, 1)$. Then $u_n \to u$ in $L^2$, and
$$ u_n' - u' = (\chi_n - 1) u' + \chi_n' u . $$
The first term tends to $0$ by dominated convergence. The second vanishes outside $[\frac1n, \frac2n] \cup [1 - \frac2n, 1 - \frac1n]$, where $|\chi_n'| \le n \max |\chi'|$ and $|u| \le \frac2n$. So $\lVert \chi_n' u \rVert_2^2 \le \frac2n \cdot (2 \max |\chi'|)^2 \to 0$. Hence $A_c u_n \to u'$, while $u \notin D(A_c)$.
:::

The example shows that the closure of $\Gamma(A_c)$ contains the graph of the derivative on $u(x) = x(1 - x)$. @exr:ubd-closure-cc shows that the closure is the graph of $A_c$ extended to all $u \in H^1(0, 1)$ with $u(0) = u(1) = 0$.

::: pitfall
"Closed" refers to the graph, not to the domain. The domain of a closed operator that is not bounded is never a closed subspace of $\mathcal{H}$, by the closed graph theorem applied to $A$ on the Hilbert space $\overline{D(A)}$. And a closed operator need not be bounded: $M_x$ on $L^2(\mathbb{R})$ is closed and unbounded.
:::

::: check chk:ubd-closed
1. Let $A$ be closed. Why is $\ker A$ a closed subspace? Is $\operatorname{ran} A$ always closed?
2. Compute the graph norm of $u(x) = e^{x}$ for $A_{max}$.
3. Let $A$ be closed and injective. Why is $\Gamma(A^{-1})$ closed?
:::
