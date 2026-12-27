---
title: Tending to infinity
---

A divergent sequence has no limit, but divergent sequences behave in different ways. @fig:seq-divergent-gallery shows three of them. The sequence $(-1)^n$ stays bounded and moves between two values. The sequence equal to $n$ for even $n$ and to 0 for odd $n$ is unbounded, but it comes back to 0 again and again. The sequence $\sqrt{n}$ passes each height and stays above it. Only the last one tends to infinity in the sense below.

::: figure fig:seq-divergent-gallery {fig=n1-divergent-gallery width=1}
Three divergent sequences for $n = 1$ to 20. (a) $(-1)^n$ is bounded and has no limit. (b) The sequence equal to $n$ for even $n$ and to 0 for odd $n$ is unbounded, but it does not tend to infinity. (c) $\sqrt{n}$ tends to infinity: for $M = 3$ (dotted line) all terms with $n > 9$ lie above $M$.
:::

## The definition

::: definition def:tends-to-infinity (Tending to infinity)
A sequence $(a_n)$ **tends to infinity** if for every $M \in \mathbb{R}$ there is an $N$ such that $a_n > M$ for all $n \ge N$. We write $a_n \to \infty$ or $\lim_{n \to \infty} a_n = \infty$. The sequence tends to $-\infty$ if $-a_n \to \infty$.
:::

::: lean def:tends-to-infinity
:::

The definition has the same form as @def:sequence-limit. The band $\lvert a_n - L \rvert < \varepsilon$ becomes the half-line $a_n > M$, and the challenger now picks a height $M$ in place of a width $\varepsilon$. A sequence that tends to infinity is unbounded, so it diverges by @prop:convergent-bounded. The notation $\lim a_n = \infty$ does not make $\infty$ a real number; it is a short way to say which kind of divergence occurs.

::: example ex:seq-infinity-proofs (Proofs with heights)
1. $\sqrt{n} \to \infty$. Given $M$, take $N > M^2$ (and $N \ge 1$). For $n \ge N$ and $M \ge 0$ we have $\sqrt{n} \ge \sqrt{N} > M$; for $M < 0$ every term is above $M$. For $M = 3$ the smallest $N$ is 10, as in panel (c).
2. $(n^2 + 1)/(n + 5) \to \infty$. For $n \ge 5$ we have $n + 5 \le 2n$, so $(n^2 + 1)/(n + 5) > n^2/(2n) = n/2$. Given $M$, take $N > \max(5, 2M)$.
3. $r^n \to \infty$ for $r > 1$. The proof of @prop:geometric-sequence-limit gives $r^n \ge 1 + nh$ with $h = r - 1$, which passes $M$ for $n > M/h$.
:::

::: pitfall pit:seq-unbounded-not-infinity (Unbounded is not the same as tending to infinity)
An unbounded sequence has terms above each $M$, but only some of them. Tending to infinity asks that all terms from some $N$ on lie above $M$. Panel (b) of @fig:seq-divergent-gallery has terms above every height, and has infinitely many terms equal to 0. It does not tend to infinity.
:::

## Rules

::: proposition prop:seq-reciprocal-infinity (Reciprocals)
1. If $a_n \to \infty$, then $1/a_n \to 0$.
2. If $a_n \to 0$ and $a_n > 0$ for all $n$, then $1/a_n \to \infty$.
:::

::: proof
1. Let $\varepsilon > 0$. Take $N$ with $a_n > 1/\varepsilon$ for $n \ge N$. Then $0 < 1/a_n < \varepsilon$ for $n \ge N$.
2. Let $M > 0$. Take $N$ with $\lvert a_n \rvert < 1/M$ for $n \ge N$. Then $0 < a_n < 1/M$, so $1/a_n > M$ for $n \ge N$. For $M \le 0$ every term $1/a_n$ is above $M$.
:::

::: lean prop:seq-reciprocal-infinity
:::

The condition $a_n > 0$ in part 2 is needed. The sequence $(-1)^n/n$ tends to 0, but $1/a_n = (-1)^n n$ takes large positive and large negative values, and it tends neither to $\infty$ nor to $-\infty$.

::: proposition prop:seq-infinity-rules (Rules for infinite limits)
Let $a_n \to \infty$.

1. If $(b_n)$ is bounded below, then $a_n + b_n \to \infty$. In particular this holds if $b_n \to \infty$ or $(b_n)$ converges.
2. If there are $c > 0$ and $N_0$ with $b_n \ge c$ for $n \ge N_0$, then $a_n b_n \to \infty$. In particular this holds if $b_n \to b > 0$ or $b_n \to \infty$.
3. If $b_n \ge a_n$ for all $n$, then $b_n \to \infty$.
:::

::: proof
1. Let $b_n \ge K$ for all $n$. Given $M$, take $N$ with $a_n > M - K$ for $n \ge N$. Then $a_n + b_n > M$ for $n \ge N$. A convergent sequence is bounded (@prop:convergent-bounded), and a sequence that tends to infinity has only finitely many terms below 0, so in both cases $(b_n)$ is bounded below.
2. Given $M > 0$, take $N \ge N_0$ with $a_n > M/c$ for $n \ge N$. Then $a_n b_n > (M/c) c = M$. If $b_n \to b > 0$, take $\varepsilon = b/2$; from some $N_0$ on we have $b_n > b/2 = c$.
3. Given $M$, the $N$ that works for $(a_n)$ also works for $(b_n)$.
:::

::: lean prop:seq-infinity-rules
:::

There is no rule for $\infty - \infty$ or for $0 \cdot \infty$. With $a_n = n$ the differences $(n + c) - n = c$, $n^2 - n$ and $n - n^2$ tend to $c$, to $\infty$ and to $-\infty$. The products $(1/n) \cdot n^2$, $(1/n^2) \cdot n$ and $(c/n) \cdot n$ tend to $\infty$, to 0 and to $c$. Such forms are called indeterminate: the limits of the parts do not decide the limit of the result.

::: check chk:seq-infinity
1. Prove from the definition that $n^2 - 10n \to \infty$.
2. Give a sequence with $a_n \to \infty$ and $b_n \to \infty$ such that $a_n - b_n$ has no limit, finite or infinite.
3. (Uses $\sin$ and $\pi$ as at school; Chapter 16 defines them.) Does $n \sin(n\pi/2)$ tend to infinity? Is it bounded?
:::
