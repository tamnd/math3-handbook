---
title: Exercises
---

::: exercise exr:cpl-recursions {level=1}
Show that each sequence is monotone and bounded, and find its limit. Follow the three steps of @ex:cpl-sqrt-recursion.

1. $a_1 = 1$ and $a_{n+1} = (a_n + 6)/3$.
2. $a_1 = 0$ and $a_{n+1} = \sqrt{6 + a_n}$.
3. $a_1 = \tfrac12$ and $a_{n+1} = a_n^2$.
:::

::: exercise exr:cpl-divergence {level=1}
Show that each sequence diverges. Find two subsequences with different limits, or one subsequence that is not bounded.

1. $a_n = (-1)^n \, n / (n + 1)$.
2. $a_n = \cos(2 n \pi / 3)$.
3. $a_n = \sin(n \pi / 4) + 1/n$.
4. $a_n = n \sin^2(n \pi / 2)$.
:::

::: exercise exr:cpl-limsup-compute {level=1}
For each sequence find $\sup_n a_n$, $\inf_n a_n$, $\limsup a_n$ and $\liminf a_n$. Say whether the supremum and the infimum are terms of the sequence.

1. $a_n = (-1)^n (2 - 1/n)$.
2. $a_n = (-1)^{n(n+1)/2}$.
3. $a_n = r_n (1 + 1/n)$, where $r_n \in \{0, 1, 2\}$ is the remainder of $n$ on division by 3.
:::

::: exercise exr:cpl-cauchy-check {level=1}
Decide from @def:cauchy-sequence, or with @prop:cpl-geometric-steps, which sequences are Cauchy sequences.

1. $a_n = (n + 1)/n$.
2. $a_n = (-1)^n$.
3. $a_n = \sum_{k=1}^{n} 1/k!$. Use $(n+1)! \ge 2^n$.
4. $a_n = \sum_{k=1}^{n} 1/\sqrt{k}$.
:::

::: exercise exr:cpl-e-variants {level=2}
Find each limit from @def:euler-number and the algebra of limits.

1. $(1 + 1/n)^{2n}$.
2. $(1 + 1/n)^{n + 5}$.
3. $(1 - 1/n)^n$. Write $1 - 1/n = (n - 1)/n$ and compare with $f_{n-1}$.
4. $(1 + 1/(2n))^n$. Square it, and use @exr:seq-root-limit.
:::

::: exercise exr:cpl-e-bounds {level=2}
1. Use $e_n < e < f_n$ to prove $2.5 < e < 3$. Which $n$ do you need for each bound?
2. For which $n$ does @eq:cpl-e-bounds give $e$ to within $10^{-3}$?
3. Show that $e$ is not of the form $f_n$ or $e_n$ for any $n$.
:::

::: exercise exr:cpl-heron-compute {level=2 compute=true}
Use Heron's iteration on exact fractions, by hand or with `Heron` from @sec:cpl-monotone.

1. Compute $x_1, \dots, x_4$ for $c = 10$ and $x_1 = 3$, and the defects $x_n^2 - 10$.
2. Do the same for $c = 5$ and $x_1 = 2$.
3. Start with $x_1 = 1$ for $c = 10$. Why is $x_2$ much worse than $x_1$, and how many steps does it take to get back below $3.2$?
4. Use @eq:cpl-heron-error to show that $x_{n+1} - \sqrt{c} \le (x_n - \sqrt{c})^2 / (2 \sqrt{c})$ for $n \ge 2$. For $c = 10$, how many correct decimals does $x_4$ have?
:::

::: exercise exr:cpl-pell-recursion {level=2}
Let $a_1 = 0$ and $a_{n+1} = 1/(2 + a_n)$.

1. Compute $a_1$ to $a_6$ as fractions. Is the sequence monotone?
2. Show that $0 \le a_n \le \tfrac12$ and $\lvert a_{n+1} - a_n \rvert \le \tfrac14 \lvert a_n - a_{n-1} \rvert$ for $n \ge 2$.
3. Use @prop:cpl-geometric-steps to show that $(a_n)$ converges, and find its limit.
:::

::: exercise exr:cpl-nested-roots {level=2}
Let $c > 0$, $a_1 = \sqrt{c}$ and $a_{n+1} = \sqrt{c + a_n}$. Prove that $(a_n)$ converges to $\tfrac12 (1 + \sqrt{1 + 4c})$. For $c = 2$ this is @ex:cpl-sqrt-recursion with a different start. What is the limit for $c = 6$ and for $c = 12$?
:::

::: exercise exr:cpl-subsequence-tests {level=2}
1. Let $(a_n)$ be monotone, and let some subsequence converge to $L$. Prove that $a_n \to L$.
2. Let $(a_n)$ be bounded, and suppose that every convergent subsequence tends to the same $L$. Prove that $a_n \to L$. Hint: if not, find an $\varepsilon > 0$ and a subsequence that stays at distance at least $\varepsilon$ from $L$, and apply @thm:bolzano-weierstrass to it.
3. Show by an example that part 2 fails for sequences that are not bounded.
:::

::: exercise exr:cpl-limsup-sum {level=3}
Let $(a_n)$ and $(b_n)$ be bounded.

1. Prove that $\limsup (a_n + b_n) \le \limsup a_n + \limsup b_n$.
2. Give an example where the inequality is strict.
3. Prove that equality holds if $(b_n)$ converges.
4. Prove that $\liminf a_n = -\limsup (-a_n)$.
:::

::: exercise exr:cpl-subsequential-limits {level=3}
Let $(a_n)$ be bounded and let $E$ be the set of all limits of convergent subsequences of $(a_n)$.

1. Find $E$ for $a_n = (-1)^n (1 + 1/n)$, for $a_n = 1/n$ and for the sequence of @exr:cpl-limsup-compute, part 3.
2. Prove that $\limsup a_n$ is the largest element of $E$.
3. Prove that $E$ is closed: if $x_k \in E$ for all $k$ and $x_k \to x$, then $x \in E$.
4. Find a sequence with $E = [0, 1]$.
:::

::: exercise exr:cpl-mct-implies-complete {level=3}
Let $F$ be an ordered field with the Archimedean property, in which every increasing sequence that is bounded above converges. Prove that $F$ is complete: every nonempty set $A \subseteq F$ that is bounded above has a supremum.
:::

::: exercise exr:cpl-cauchy-implies-complete {level=3}
Let $F$ be an ordered field with the Archimedean property, in which every Cauchy sequence converges. Prove that $F$ is complete. Use the intervals of @exr:cpl-mct-implies-complete.
:::

::: exercise exr:cpl-root-test-limsup {level=3}
Let $a_n \ge 0$ and $q = \limsup \sqrt[n]{a_n}$, with $q$ finite.

1. Prove that $\sum a_n$ converges if $q < 1$ and diverges if $q > 1$. Use @prop:limsup-characterization.
2. Let $a_n = 2^{-n}$ for even $n$ and $a_n = 3^{-n}$ for odd $n$. Show that $\sqrt[n]{a_n}$ has no limit, find $q$, and decide whether $\sum a_n$ converges.
:::

::: exercise exr:cpl-sin-n-dense {level=4 source=hardy2008}
Prove that every number $y \in [-1, 1]$ is the limit of a subsequence of $(\sin n)$. In particular $\limsup \sin n = 1$ and $\liminf \sin n = -1$. You may use that $\pi$ is irrational, which Chapter 16 proves. The main step is a case of Kronecker's theorem of 1884 [@hardy2008, Chapter 23]: the numbers $n - 2\pi m$, for integers $n \ge 1$ and $m$, come arbitrarily close to every real number. Start with the pigeonhole principle: among the fractional parts of $k / (2\pi)$ for $k = 1, \dots, N + 1$, two lie within $1/N$ of each other.
:::

## Talk about it

- Explain to a friend why the monotone convergence theorem fails in $\mathbb{Q}$. Use Heron's numbers $\tfrac32, \tfrac{17}{12}, \tfrac{577}{408}$ as the example.
- Compound interest gives $(1 + 1/n)^n$. Discuss what the bank pays if it adds interest every second, and why the amount does not grow without bound.
- The proof of @thm:bolzano-weierstrass by halving gives no method to compute the limit. Discuss whether such a proof is as good as one that computes. Can a computer follow the proof?
- Compare the three forms of completeness in this chapter: monotone convergence, Bolzano-Weierstrass and the Cauchy criterion. Which one would you choose as the axiom, and why?
- A small project: run Heron's iteration in floating point for $\sqrt{2}$ and watch the defect $x_n^2 - 2$. After how many steps does it stop falling, and why?
