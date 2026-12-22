---
title: Exercises
---

::: exercise exr:anzr-borel-shift {level=1}
Prove part 2 of @lem:anzr-borel-caratheodory from part 1. Where does the proof need that $A + |f(a)| \ge 0$?
:::

::: exercise exr:anzr-borel-equality {level=1}
Let $f$ be holomorphic for $|z| < R$ with $f(0) = 0$ and $\operatorname{Re} f \le A$, $A > 0$.

1. Show that $F = \frac{f}{2A - f}$ satisfies $|F| \le 1$. Use @thm:conf-schwarz-lemma to get the bound for $|f|$ in @eq:anzr-borel-caratheodory again.
2. Show that $f(z) = \frac{2Az}{R + z}$ gives equality in both bounds at $z = -r$.
:::

::: exercise exr:anzr-polynomials {level=1}
1. Show that $5 + 8 \cos\theta + 4 \cos 2\theta + \cos 3\theta = (1 + x)(1 + 2x)^2$ with $x = \cos\theta$. So this sum is never negative.
2. Use it in place of @eq:anzr-angle. By which factor does the constant $975$ of @ex:anzr-constant improve?
:::

::: exercise exr:anzr-low-heights {level=1}
1. Why do the heights $|t| \le 14$ put no condition on $c$ in @thm:anzr-zeta, as long as $c < \log 2$?
2. Which two steps of the proof fail for a zero with a small $\gamma$?
3. Show without any computed zero that some $c > 0$ works for all $|t| \le 14$. What do you lose?
:::

::: exercise exr:anzr-product {level=2}
Prove @thm:anzr-zeta from @cor:anzf-log-derivative, with no use of the two lemmas of this chapter. Show that every $c < \frac{(2 - \sqrt3)^2}{5/2} = \frac{1}{34.82\ldots}$ works for all zeros with large $|\gamma|$.
:::

::: exercise exr:anzr-log-zeta {level=2}
In the region of @prop:anzr-bounds with $|t| \ge 2$ let $\log \zeta(s)$ be the branch that one gets from the real values for $\sigma > 1$ by going first up and then to the left. Show that $\log \zeta(s) = O(\log\log(|t| + 2))$.
:::

::: exercise exr:anzr-complex {level=2}
1. Let $\chi \neq \chi_0$ be a character modulo $q$, primitive or not, and let $1 < \sigma \le 1.2$. Show from @eq:anch-log-derivative-real that $-\operatorname{Re} \frac{L'}{L}(\sigma, \chi) \le \frac12 \log q - \sum_\rho \operatorname{Re} \frac{1}{\sigma - \rho}$ with the sum over the zeros in $0 < \sigma < 1$.
2. Let $\chi^2 \neq \chi_0$. Show that each real zero of $L(s, \chi)$ satisfies $\beta < 1 - \frac{1}{35 \log q}$.
:::

::: exercise exr:anzr-entire {level=2}
Let $f$ be an entire function of order $1$ without zeros. Use @lem:anzr-borel-caratheodory to show that $f(z) = e^{a + bz}$ with constants $a$ and $b$.
:::

::: exercise exr:anzr-powers {level=2}
Let $A \ge 1$ and $c' = \frac{c}{A + 1}$ with the constant $c$ of @def:anzr-exceptional. Let $\chi_1$ and $\chi_2$ be different real primitive characters modulo $q_1 < q_2$, whose L-functions have real zeros $\beta_i > 1 - \frac{c'}{\log q_i}$. Show that $q_2 > q_1^A$.
:::

::: exercise exr:anzr-coefficients {level=2}
Let $T(\theta) = a_0 + a_1 \cos\theta + \dots + a_n \cos n\theta \ge 0$ for all $\theta$, and $a_0 > 0$.

1. Show that the method of @thm:anzr-zeta gives nothing if $a_1 \le a_0$.
2. Show that $a_1 < 2a_0$.
3. Show that $\frac{a_1}{a_0}$ can come as near to $2$ as we like.
:::

::: exercise exr:anzr-partial-sums {level=2}
Let $D \neq 1$ be a fundamental discriminant, and let $S(n) = \sum_{m \le n} \chi_D(m)$.

1. Suppose that $L(s, \chi_D)$ has a real zero $\beta \ge \frac12$. Show that some $S(n)$ is negative.
2. Let $D > 0$. Show that some $S(n)$ is negative. So step 1 of @alg:anzr-real-zeros can only help for $D < 0$.
3. Show that $L(\sigma, \chi_5) > 0$ for $\sigma > 0$. So the converse of part 1 is false.
:::

::: exercise exr:anzr-small-l-one {level=3}
Let $\chi \neq \chi_0$ be a real character modulo $q$. Let $A \ge 1$ and $y \ge A^2 \sqrt q \log q$, and suppose that $\chi(p) = -1$ for all primes $p \le y$. Show that $L(1, \chi) \le \frac5A$. (Count $\sum_{n \le y} r(n)$ for $r = 1 * \chi$ in two ways, and use @thm:anch-polya-vinogradov.)
:::

::: exercise exr:anzr-littlewood {level=3}
Suppose that $|\zeta(\sigma + it)| \le C \log^5 t$ for $t \ge 3$ and $\sigma \ge 1 - \frac{(\log\log t)^2}{\log t}$. Show that there is a constant $c > 0$ such that $\zeta(s)$ has no zero with $\sigma \ge 1 - \frac{c \log\log t}{\log t}$, $t \ge 3$. Check each hypothesis of @thm:anzr-general-region.
:::

::: exercise exr:anzr-l-one-lower {level=3}
Let $\chi \neq \chi_0$ be a real character modulo $q$. The letter $c'$ is a positive absolute constant, not always the same one.

1. Suppose that $L(s, \chi)$ has no exceptional zero. Show that $L(1, \chi) \ge \frac{c'}{\log q}$.
2. Suppose that $\beta_1$ is an exceptional zero of $L(s, \chi)$, and $q \ge 8$. Show that $c' (1 - \beta_1) \le L(1, \chi) \le 3 (1 - \beta_1) \log^2 q$.
3. Show that $L(1, \chi) \ge \frac{c'}{\log Q}$ for all real primitive characters with $1 < q \le Q$, with at most one exception.
:::

::: exercise exr:anzr-vallee-poussin {level=4 source=vallee1899}
Read how de la Vallée Poussin found his region in 1899, in the memoir or in Chapter 13 of Davenport's book. Compare his argument with @exr:anzr-product. Which facts about $\zeta(s)$ does he need that our proof does not use? Which of the two ways is easier to carry over to a function for which we know only a bound?
:::

::: exercise exr:anzr-page-paper {level=4 source=page1935}
Let $x$ be large and $Q = e^{\sqrt{\log x}}$. Suppose that a character modulo $q_1 \le Q$ is the exception in @thm:anzr-page.

1. Show that $q_1 \ge \frac{c' \log x}{(\log\log x)^6}$ with an effective constant $c' > 0$.
2. Read Page's paper, or Chapters 14 and 20 of Davenport's book. What does his theorem say about the primes in progressions to all moduli $q \le Q$? What has one to do with the multiples of $q_1$?
:::

::: exercise exr:anzr-compute {level=2 compute=true}
Show with @alg:anzr-real-zeros that no $L(s, \chi_D)$ with $|D| \le 10^4$ has a real zero in $[\frac12, 1]$. Which $D$ need the most steps? What happens to the least value of $L$ when the limit grows?
:::

::: exercise exr:anzr-lean {level=2 lean=true}
Mathlib has the inequality of Borel and Carathéodory as `Complex.borelCaratheodory_zero`, for a function on the open disc with $f(0) = 0$ and with the bound at the point $z$. Deduce in Lean the first bound of @eq:anzr-borel-caratheodory for all $|z| \le r$.
:::

## Talk about it

- Explain to a friend why a region without zeros that gets thinner is still enough for an error term.
- Teach the step from $3 + 4\cos\theta + \cos 2\theta \ge 0$ to a repulsion between the pole and a zero.
- Project: find other cosine sums that are never negative, with a computer. How good a constant do you get in @thm:anzr-zeta?
