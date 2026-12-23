---
title: Weak mixing
---

Between a limit of the means and a limit of all terms there is a middle case, in which you leave out a thin set of times. A set $J \subseteq \{0, 1, 2, \dots\}$ has density $0$ if $\frac1N \lvert J \cap [0, N) \rvert \to 0$. The squares have density $0$, since at most $\sqrt N + 1$ of them are below $N$. A union of two sets of density $0$ has density $0$.

::: definition def:wmx-density (Convergence in density)
A sequence $(a_n)$ of complex numbers has the limit $a$ in the sense of **convergence in density** if there is a set $J$ of density $0$ such that $a_n \to a$ as $n \to \infty$ with $n \notin J$.
:::

::: lemma lem:wmx-density-one (Means and density)
Let $(a_n)$ be a sequence of complex numbers.

1. If $\frac1N \sum_{n<N} \lvert a_n \rvert \to 0$, then $a_n \to 0$ in density.
2. If $(a_n)$ is bounded and $a_n \to 0$ in density, then $\frac1N \sum_{n<N} \lvert a_n \rvert \to 0$.
3. If $(a_n)$ is bounded, both are equivalent to $\frac1N \sum_{n<N} \lvert a_n \rvert^2 \to 0$.
:::

::: proof
1. For $m \ge 1$ let $D_m = \{ n : \lvert a_n \rvert \ge \frac1m \}$. Then $\frac1N \lvert D_m \cap [0, N) \rvert \le m \cdot \frac1N \sum_{n<N} \lvert a_n \rvert$, so $D_m$ has density $0$. Also $D_1 \subseteq D_2 \subseteq \cdots$. Choose integers $0 < N_1 < N_2 < \cdots$ with $\lvert D_m \cap [0, N) \rvert \le N/m$ for all $N \ge N_m$. Let $J$ be the union of the sets $D_m \cap [N_m, N_{m+1})$. If $N_m \le N < N_{m+1}$, then $J \cap [0, N) \subseteq D_m$, so $J$ has at most $N/m$ elements below $N$. Hence $J$ has density $0$. If $n \notin J$ and $n \ge N_m$, then $n$ lies in some $[N_j, N_{j+1})$ with $j \ge m$ and not in $D_j$, so $\lvert a_n \rvert < \frac1j \le \frac1m$.
2. Let $\lvert a_n \rvert \le C$, and let $J$ be the set of density $0$. The terms with $n \in J$ add at most $\frac{C}{N} \lvert J \cap [0, N) \rvert$ to the mean. The other terms tend to $0$, and so do their means.
3. We have $a_n \to 0$ in density exactly if $\lvert a_n \rvert^2 \to 0$ in density. Apply 1 and 2 to both sequences.
:::

The sequence in @fig:wmx-density converges to $0$ in density only. Part 2 needs a bound. If $a_n = n$ at the squares and $a_n = 0$ elsewhere, the mean over $n < N$ is about $\frac13 \sqrt N$.

::: figure fig:wmx-density {fig=n16-wmx-density width=0.9}
The sequence with $a_n = 1$ at the squares and $a_n = 0$ elsewhere, for $n < 100$. The line shows its means $\frac1N \sum_{n<N} a_n$.
:::

::: definition def:wmx-weak (Weakly mixing system)
A system is a **weakly mixing system** if for all $A, B \in \mathcal{B}$
$$ \frac1N \sum_{n=0}^{N-1} \lvert \mu(A \cap T^{-n}B) - \mu(A)\mu(B) \rvert \to 0 . $$ {#eq:wmx-weak}
We also say that $T$ is weakly mixing.
:::

A mixing system is weakly mixing, because means of a sequence that tends to $0$ tend to $0$. A weakly mixing system is ergodic, by form 4 of @prop:wmx-cesaro.

::: theorem thm:wmx-forms (Five forms of weak mixing)
For each system, invertible or not and standard or not, the following are equivalent.

1. $T$ is weakly mixing.
2. For all $A, B \in \mathcal{B}$ we have $\mu(A \cap T^{-n}B) \to \mu(A)\mu(B)$ in density.
3. $T \times T$ is weakly mixing for $\mu \times \mu$.
4. $T \times S$ is ergodic for each ergodic system $(Y, \mathcal{C}, \nu, S)$.
5. $T \times T$ is ergodic for $\mu \times \mu$.
:::

::: proof
*From 1 to 2.* This is part 1 of @lem:wmx-density-one.

*From 2 to 3.* The set $(A \times B) \cap (T \times T)^{-n}(C \times D)$ has the measure $\mu(A \cap T^{-n}C) \, \mu(B \cap T^{-n}D)$. Both factors converge outside a set of density $0$. Outside the union of the two sets the product tends to $\mu(A)\mu(C)\mu(B)\mu(D)$. Let $V = U_{T \times T}$. By part 2 of the lemma the means of $\lvert \langle V^n F, G \rangle - \int F \int \overline{G} \rvert$ tend to $0$ for $F = 1_{C \times D}$ and $G = 1_{A \times B}$, with integrals for $\mu \times \mu$. This passes to linear combinations. The rectangles span a dense subspace (@lem:wmx-pi-dense), and as in the proof of @prop:wmx-cesaro the limit holds for all $F, G \in L^2(\mu \times \mu)$.

*From 3 to 4.* For the sets $A \times X$ and $C \times X$ form 3 gives @eq:wmx-weak, so $T$ is weakly mixing. For $A, C \in \mathcal{B}$ and $B, D \in \mathcal{C}$ let $a_n = \mu(A \cap T^{-n}C)$ and $a = \mu(A)\mu(C)$, and let $c_n = \nu(B \cap S^{-n}D)$ and $c = \nu(B)\nu(D)$. Then $\frac1N \sum_{n<N} a_n c_n - ac$ is the sum of $\frac1N \sum_{n<N} (a_n - a) c_n$ and $a \big( \frac1N \sum_{n<N} c_n - c \big)$. The first term tends to $0$ because $0 \le c_n \le 1$ and $T$ is weakly mixing. The second tends to $0$ because $S$ is ergodic. By @lem:wmx-pi-dense and form 3 of @prop:wmx-cesaro the map $T \times S$ is ergodic.

*From 4 to 5.* The system with one point is ergodic, so 4 says first that $T$ is ergodic. Now take $S = T$.

*From 5 to 1.* Let $a_n = \mu(A \cap T^{-n}B)$ and $a = \mu(A)\mu(B)$. Form 4 of @prop:wmx-cesaro for $T \times T$ and the sets $A \times X, B \times X$ gives $\frac1N \sum_{n<N} a_n \to a$. For the sets $A \times A, B \times B$ it gives $\frac1N \sum_{n<N} a_n^2 \to a^2$. Expand the square: the means of $(a_n - a)^2$ tend to $a^2 - 2a \cdot a + a^2 = 0$. By part 3 of @lem:wmx-density-one the means of $\lvert a_n - a \rvert$ tend to $0$.
:::

If $F$ and $G$ depend on the first point only, the step from 2 to 3 says that in a weakly mixing system
$$ \frac1N \sum_{n=0}^{N-1} \Big\lvert \langle U^n f, g \rangle - \int f \, d\mu \int \overline{g} \, d\mu \Big\rvert \to 0 \qquad \text{for all } f, g \in L^2(\mu) . $$ {#eq:wmx-weak-functions}

The step works in the same way for two different weakly mixing systems, so their product is weakly mixing.

::: example ex:wmx-rotation-square (A rotation times itself)
Let $\alpha$ be irrational. The map $R_\alpha \times R_\alpha$ keeps the difference $x - y$, so each orbit stays on a line of slope $1$ of the torus (@fig:wmx-product). The set $\{ (x, y) : x - y \in [0, \frac12) \}$ is invariant and has the measure $\frac12$. So $R_\alpha$ is ergodic and not weakly mixing, as @pit:mps-product shows with a function.
:::

::: figure fig:wmx-product {fig=n16-wmx-product width=0.95}
The first $120$ points of an orbit in the torus. Left: under $R_\alpha \times R_\alpha$ with $\alpha = \sqrt2 - 1$ they stay on the line $x - y = 0.3$. Right: under $R_\alpha \times R_\beta$ with $\beta = \sqrt3 - 1$ they spread over the torus.
:::

::: example ex:wmx-swap (Two states that alternate)
Let $P$ have the rows $(0, 1)$ and $(1, 0)$, so $\pi = (\frac12, \frac12)$. The measure sits on the two sequences $0101\dots$ and $1010\dots$, and the shift exchanges them. $P$ is irreducible, so the system is ergodic. But $\mu([0] \cap \sigma^{-n}[0])$ is $\frac12$ for even $n$ and $0$ for odd $n$. The distance to $\frac14$ is always $\frac14$, so the system is not weakly mixing. Almost everywhere $f(x) = (-1)^{x_0}$ satisfies $f \circ \sigma = -f$.
:::

::: proposition prop:wmx-markov-weak (Weakly mixing Markov shifts)
A Markov shift is weakly mixing exactly if it is mixing.
:::

::: proof
Let it be weakly mixing, and let $S$ be the set of the states with $\pi_i > 0$. For $i, j \in S$ we have $\pi_i (P^n)_{ij} = \mu([i] \cap \sigma^{-n}[j]) \to \pi_i \pi_j > 0$ in density. So $(P^n)_{ij} > 0$ for all $n$ outside a set of density $0$. There are finitely many pairs, so one $n$ works for all of them, and $P_S$ is primitive. @thm:wmx-mixing-examples gives mixing.
:::

In @fig:wmx-implications the first of the three systems comes from @sec:wmx-chacon.

::: figure fig:wmx-implications {fig=n16-wmx-implications width=0.95}
The properties of a system, from strong to weak. Below each arrow there is a system that has the right property and not the left one.
:::

::: check chk:wmx-weak
1. Does the set of the numbers $2^j$ with $j \ge 0$ have density $0$? And the set of the $n$ whose first decimal digit is $1$?
2. Let $a_n \to a$ and $b_n \to b$ in density. Does $a_n + b_n \to a + b$ in density?
3. Let $T \times S$ be ergodic. Are $T$ and $S$ ergodic?
:::
