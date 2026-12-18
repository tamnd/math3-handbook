---
title: Fatou's lemma
---

When a sequence does not converge, we can still ask how the integral of its lower limit compares with its integrals. @fig:mct-fatou shows a sequence that jumps between two squares: $f_n = \mathbf{1}_{[0, 1]}$ for odd $n$ and $f_n = \mathbf{1}_{[1, 2]}$ for even $n$.

::: figure fig:mct-fatou {fig=n6-mct-fatou width=0.85}
The functions $f_n$ take turns between $\mathbf{1}_{[0, 1]}$ (left square) and $\mathbf{1}_{[1, 2]}$ (right square). Each has integral $1$. Their lower limit $\liminf_n f_n$ is $1$ only at the point $1$ (the dot), where the squares meet, and $0$ elsewhere, so its integral is $0$.
:::

Each $\int f_n = 1$. At a point $x \ne 1$ the sequence $f_n(x)$ takes the value $0$ infinitely often, so $\liminf_n f_n(x) = 0$, and $\int \liminf_n f_n = 0 < 1 = \liminf_n \int f_n$.

## The lemma

::: theorem thm:mct-fatou (Fatou's lemma)
Let $f_1, f_2, \dots$ be measurable functions $X \to [0, \infty]$. Then
$$ \int \liminf_{n \to \infty} f_n \, d\mu \le \liminf_{n \to \infty} \int f_n \, d\mu . $$ {#eq:mct-fatou}
:::

This inequality is **Fatou's lemma**. It needs no convergence: the lim inf exists for every sequence.

::: proof
Put $g_k = \inf_{n \ge k} f_n$. These are measurable by @thm:mfn-limits, and they increase to $\liminf_n f_n$. For every $n \ge k$ we have $g_k \le f_n$, so $\int g_k \le \int f_n$, and hence $\int g_k \le \inf_{n \ge k} \int f_n$. By @thm:mct-monotone,
$$ \int \liminf_n f_n = \lim_k \int g_k \le \lim_k \inf_{n \ge k} \int f_n = \liminf_n \int f_n . $$
:::

In words: in the limit, mass can be lost but not gained. The three sequences of @sec:mct-escape give strict inequality, $0 < 1$, and so does the sequence of @fig:mct-fatou, which does not even converge.

## Two uses

The lemma is often used in this form.

::: corollary cor:mct-fatou-bound
Let $f_n \ge 0$ and $f$ be measurable, with $f_n \to f$ almost everywhere and $\int f_n \le C$ for all $n$. Then $\int f \le C$.
:::

::: proof
Almost everywhere $f = \liminf_n f_n$, so $\int f = \int \liminf_n f_n \le \liminf_n \int f_n \le C$ by @prop:lint-zero-ae and @thm:mct-fatou.
:::

For example, a limit almost everywhere of probability densities $f_n$ on $\mathbb{R}$ has $\int f \le 1$. It can be less: the densities $\frac1n \mathbf{1}_{[0, n]}$ tend to $0$.

The inequality cannot be turned around, and the condition $f_n \ge 0$ cannot be dropped. For $f_n = -t_n = -n \mathbf{1}_{(0, 1/n)}$ we have $\liminf_n f_n = 0$ but $\int f_n = -1$, so $\int \liminf_n f_n = 0 > -1$. And for the spikes $t_n$ themselves, $\int \limsup_n t_n = 0 < 1 = \limsup_n \int t_n$. Mass that is lost cannot be recovered with $\limsup$.

::: check chk:mct-fatou
1. Let $f_n = \mathbf{1}_{[0, 1]}$ for even $n$ and $f_n = 2 \cdot \mathbf{1}_{[0, 1/2]}$ for odd $n$. Compute both sides of @eq:mct-fatou.
2. In the proof, why is $g_k$ measurable even when $f_n$ does not converge?
3. Give a sequence $f_n \ge 0$ that tends to $0$ at every point and has $\int f_n = n$.
:::
