---
title: The ergodic decomposition
---

Now let $\mathcal{Y} = \mathcal{I}$, the [[invariant-sigma-algebra|σ-algebra of the invariant sets]]. The pointwise ergodic theorem gives $\mathbb{E}[f \mid \mathcal{I}]$ as a limit of averages, and this makes the parts ergodic.

::: theorem thm:edc-ergodic-decomposition (Ergodic decomposition)
Let $(X, \mathcal{B}, \mu, T)$ be a standard system, invertible or not, and let $\mu_x$ be the conditional measures of $\mathcal{I}$.

1. For almost every $x$ the map $T$ keeps $\mu_x$, and $(X, \mathcal{B}, \mu_x, T)$ is ergodic.
2. For each integrable $f$ and almost every $x$, the averages $A_N f(z)$ converge to $\int f \, d\mu_x$ for $\mu_x$-almost every $z$.
3. For each $A \in \mathcal{B}$
$$ \mu(A) = \int_X \mu_x(A) \, d\mu(x) . $$ {#eq:edc-decomposition}
:::

We call @eq:edc-decomposition the **ergodic decomposition** of $\mu$, and the measures $\mu_x$ the ergodic parts of $\mu$.

::: proof
Part 3 is part 2 of @thm:edc-disintegration for $f = 1_A$. We may suppose that $X$ is a Borel subset of a compact metric space $K$. Let $D$ be the countable dense subset of $C(K)$ from the proof of that theorem.

*The parts are invariant.* Let $f \in D$. The function $f \circ T$ is bounded and measurable, though it need not be continuous. By part 3 of @lem:bkh-invariant, for almost every $x$
$$ \int f \circ T \, d\mu_x = \mathbb{E}[f \circ T \mid \mathcal{I}](x) = \mathbb{E}[f \mid \mathcal{I}](x) = \int f \, d\mu_x . $$
One null set is enough for all $f \in D$. So $T_* \mu_x$ and $\mu_x$ give the same integral to each $f \in D$, hence to each $f \in C(K)$, and $T_* \mu_x = \mu_x$.

*Part 2.* By @thm:bkh-birkhoff the set $Z$ of the $z$ for which $A_N f(z)$ does not converge to $\mathbb{E}[f \mid \mathcal{I}](z)$ has the measure $0$. By part 1 of @lem:edc-constant, $\mu_x(Z) = 0$ for almost every $x$. The function $\mathbb{E}[f \mid \mathcal{I}]$ is $\mathcal{I}$-measurable. So by part 2 of the lemma its value at $\mu_x$-almost every $z$ is its value at $x$, which is $\int f \, d\mu_x$.

*The parts are ergodic.* Take $x$ such that $T$ keeps $\mu_x$ and such that part 2 holds for all $f \in D$. For these $f$ the averages are bounded, so $A_N f \to \int f \, d\mu_x$ in $L^2(\mu_x)$ by dominated convergence. The set $D$ is dense in $L^2(\mu_x)$ by @thm:rmk-cc-dense, and $A_N$ is a contraction there, since $T$ keeps $\mu_x$. So $A_N f \to \int f \, d\mu_x$ in $L^2(\mu_x)$ for each $f \in L^2(\mu_x)$. Let $A = T^{-1}A$. Then $A_N 1_A = 1_A$, so $1_A = \mu_x(A)$ almost everywhere for $\mu_x$, and $\mu_x(A)$ is $0$ or $1$.
:::

If the system is ergodic, then $\mu_x = \mu$ for almost every $x$.

::: example ex:edc-third (The rotation by $\frac13$)
Let $T x = x + \frac13$ on the circle. A set $A$ is invariant exactly if with $x$ it contains $x + \frac13$ and $x + \frac23$. So $\mathbb{E}[f \mid \mathcal{I}](x)$ is the mean of $f$ over these three points, and
$$ \mu_x = \tfrac13 \big( \delta_x + \delta_{x + 1/3} + \delta_{x + 2/3} \big) . $$
On its three points $T$ is a cycle, which is ergodic. There is one part for each $x \in [0, \frac13)$.
:::

::: example ex:edc-markov (A Markov shift with two closed classes)
Let the stochastic matrix $P$ have the two blocks
$$ \begin{pmatrix} 0.9 & 0.1 \\ 0.5 & 0.5 \end{pmatrix} \ \text{for the states } 0, 1 , \qquad \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \ \text{for the states } 2, 3 , $$
and zeros at the other places. The stationary laws of the blocks are $(\frac56, \frac16)$ and $(\frac12, \frac12)$. Their mean $p = (\frac5{12}, \frac1{12}, \frac14, \frac14)$ is a stationary law of $P$. The sets $\{ x_0 \in \{0, 1\} \}$ and $\{ x_0 \in \{2, 3\} \}$ are invariant up to null sets, and each has the measure $\frac12$. On each of them the Markov shift is ergodic (@thm:wmx-markov). So $\mu$ has two ergodic parts, the Markov shifts of the two blocks. The symbol $0$ has the probability $\frac5{12}$. But a typical sequence has the share $\frac56$ of zeros in the first part and $0$ in the second.
:::

::: pitfall pit:edc-mean (The mean over many runs)
Start a system with several ergodic parts many times and take the mean of $f$ over all runs. The result is near $\int f \, d\mu$. One long run gives $\int f \, d\mu_x$ for the part of its start. The two numbers agree for almost every start only if the integrals over almost all parts are equal.
:::

::: check chk:edc-ergodic
1. Find the ergodic parts of $Tx = x + \frac25$ on the circle.
2. Let $T$ be the identity on $[0, 1)$ with Lebesgue measure. What is $\mu_x$?
3. In the example with the Markov shift, compute $\lim A_N f(x)$ for the function $f$ that is $1$ if $x_0 = x_1$ and $0$ if not.
:::
