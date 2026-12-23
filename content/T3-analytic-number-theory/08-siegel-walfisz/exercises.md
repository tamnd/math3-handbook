---
title: Exercises
---

::: exercise exr:ansg-range {level=1}
What is the largest $q$ that @thm:ansg-siegel-walfisz with $A = 2$ allows for $x = 10^{10}$? For which $x$ does the modulus $1000$ come into the range?
:::

::: exercise exr:ansg-upper-l-one {level=1}
Show that $|L(1, \chi)| \le \log q + 2$ for every character $\chi \neq \chi_0$ modulo $q$.
:::

::: exercise exr:ansg-small-class-numbers {level=1}
The values of $L(1, \chi_D)$ for $D = -7$, $-15$ and $-23$ are $1.187410$, $1.622311$ and $1.965202$. Find the class numbers.
:::

::: exercise exr:ansg-two-cases {level=1}
Let $a = \sqrt 2^{\sqrt 2}$. Show in two cases that there are irrational numbers $u$, $v > 0$ with $u^v$ rational. Which pair does your proof give?
:::

::: exercise exr:ansg-local-factors {level=2}
Prove part 1 of @lem:ansg-four-factors from the Euler product: find $b(p^k)$ for all values of $\chi_1(p)$ and $\chi_2(p)$.
:::

::: exercise exr:ansg-way-back {level=2}
Let $C \le 1$ and $\varepsilon > 0$, and suppose that $\beta \le 1 - C q^{-\varepsilon}$ for each real zero $\beta$ of $L(s, \chi)$ and each real primitive $\chi$ modulo $q > 1$. Derive @thm:ansg-siegel for this $\varepsilon$, with an explicit constant.
:::

::: exercise exr:ansg-pi-form {level=2}
Prove @eq:ansg-siegel-walfisz-pi from the formula for $\theta(x; q, a)$.
:::

::: exercise exr:ansg-mobius {level=2}
Prove @cor:ansg-mobius.
:::

::: exercise exr:ansg-cubefree {level=2}
In how many ways is $n$ a prime plus a number that no cube $d^3 > 1$ divides? Find the main term, and compare it for $n = 10^6$ with the count $73735$.
:::

::: exercise exr:ansg-totient-mean {level=2}
Show that the mean value of $\frac{\varphi(p - 1)}{p - 1}$ over the primes $p \le x$ tends to $\prod_p \big( 1 - \frac{1}{p(p - 1)} \big)$.
:::

::: exercise exr:ansg-shifted-squarefree {level=2}
Find the main term of the number of primes $p \le x$ for which $p + 2$ is squarefree. For $x = 10^6$ there are $58692$.
:::

::: exercise exr:ansg-tatuzawa {level=3}
Prove @thm:ansg-tatuzawa. Use $\delta = \frac{\varepsilon}{48}$ and @eq:ansg-value-from-zero.
:::

::: exercise exr:ansg-grh-class-number {level=3}
Suppose that no $L(s, \chi)$ with a real character has a real zero $\beta > \frac12$. Prove for the fundamental discriminants $D < 0$, with a constant $c > 0$ that you can compute, that $h(D) \ge \frac{c \sqrt{|D|}}{\log |D|}$.
:::

::: exercise exr:ansg-heilbronn {level=3}
Prove Heilbronn's theorem: if some $L(s, \chi_1)$ has a zero $\rho$ with $\operatorname{Re} \rho > \frac12$, then $h(D) \to \infty$ for $D \to -\infty$. For $D < -4$ use that $r(n) = \sum_{d \mid n} \chi_D(d)$ is half the number of all $(u, v)$ with $a u^2 + b u v + c v^2 = n$, over all reduced forms $(a, b, c)$. Study $\sum_n \chi_1(n) r(n) n^{-\rho} e^{-n/|D|}$ in two ways.
:::

::: exercise exr:ansg-class-number-sum {level=3}
Show that $\sum_{-X < D < 0} h(D) \sim \frac{c'}{3\pi} X^{3/2}$ over the fundamental discriminants, where $c' = \prod_p \big( 1 - \frac{1}{p^2(p + 1)} \big)$. Use @thm:anch-polya-vinogradov for the terms $n$ of $L(1, \chi_D)$ that are not squares.
:::

::: exercise exr:ansg-goldfeld {level=4 source=goldfeld1974}
D. Goldfeld proved Siegel's theorem on one page. Let $\chi_1$ have the real zero $\beta$, and let $F$ be the product of four functions. Integrate $F(s + \beta) \frac{x^s}{s(s + 1) \cdots (s + 4)}$ over a vertical line. Derive @thm:ansg-siegel without Taylor series.
:::

::: exercise exr:ansg-compute {level=2 compute=true}
Find the ten smallest values of $L(1, \chi_D) \log \log |D|$ for $-10^6 \le D < -4$. Under the generalized Riemann hypothesis these numbers stay above a positive constant. What do you see?
:::

::: exercise exr:ansg-lean {level=2 lean=true}
Let $f(i) > 0$ for all $i$ in a set $I$, and let $A$ be a statement. If $A$ is true, there is a $C > 0$ with $f(i) \ge C$ for all $i$. If $A$ is false, there is such a $C$ for all $i$ except one $i_0$. Prove in Lean that there is a $C > 0$ with $f(i) \ge C$ for all $i$. Where does the proof use that $A$ is true or false?
:::

## Talk about it

- Which other theorems do you know that say "there is a constant" or "there are only finitely many"? Does their proof give a number?
- A computer finds no zero of $L(s, \chi)$ in $[0.99, 1)$ for all real $\chi$ modulo $q \le 10^{10}$. Which statements of this chapter become better?
- *Project:* change the Go program so that it counts the ways to write $n$ as a prime plus a square times a prime. Guess a main term, and test it.
