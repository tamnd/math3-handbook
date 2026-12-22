---
title: Exercises
---

::: exercise exr:anch-mod-eight {level=1}
A character modulo $8$ is fixed by $\chi(3)$ and $\chi(5)$.

1. Write down all characters modulo $8$, and find which ones are primitive with @lem:anch-induced.
2. How many characters modulo $16$ are primitive? Describe them by their values at $-1$ and $5$.
:::

::: exercise exr:anch-values {level=1}
Show that each value of a character modulo $q$ is $0$ or a root of unity whose order divides $\varphi(q)$. Find the least $m \ge 1$ with $\chi(n)^m = 1$ for all characters $\chi$ modulo $63$ and all $n$ prime to $63$, and compare it with $\varphi(63)$.
:::

::: exercise exr:anch-two-m {level=1}
Let $m$ be odd. Show that no character modulo $2m$ is primitive. Do not use @eq:anch-primitive-count.
:::

::: exercise exr:anch-mean-square {level=1}
Let $c_a$ be complex numbers for the classes $a$ modulo $q$. Show that
$$ \frac{1}{\varphi(q)} \sum_\chi \Big| \sum_{a \bmod q} c_a \chi(a) \Big|^2 = \sum_{\gcd(a, q) = 1} |c_a|^2 . $$
Deduce that for $N < q$ the mean of $|\sum_{n \le N} \chi(n)|^2$ over all characters modulo $q$ is at most $N$.
:::

::: exercise exr:anch-primitive-count {level=2}
Let $\varphi^*(q)$ be the number of primitive characters modulo $q$, and assume $\sum_{d \mid q} \varphi^*(d) = \varphi(q)$ for all $q$.

1. Use @thm:arf-mobius-inversion to show that $\varphi^*$ is multiplicative.
2. Find $\varphi^*(p^k)$ and prove @eq:anch-primitive-count.
:::

::: exercise exr:anch-gauss-induced {level=2}
Let the primitive character $\chi^*$ modulo $f$ induce $\chi$ modulo $q$, and let $r = \frac qf$. Show that
$$ g(\chi) = \mu(r) \, \chi^*(r) \, g(\chi^*) . $$
For which $\chi$ is $g(\chi) = 0$? What does the formula say for $\chi = \chi_0$?
:::

::: exercise exr:anch-power-solutions {level=2}
Let $p$ be a prime, $k \ge 1$ and $d = \gcd(k, p - 1)$.

1. Show that exactly $d$ characters modulo $p$ satisfy $\chi^k = \chi_0$.
2. Show that for $p \nmid a$ the congruence $x^k \equiv a \pmod p$ has $\sum_{\chi^k = \chi_0} \chi(a)$ solutions $x$ modulo $p$. Which values can this sum have?
3. For which $a$ modulo $13$ does $x^4 \equiv a$ have a solution?
:::

::: exercise exr:anch-jacobi-sum {level=2}
For characters $\chi$ and $\psi$ modulo a prime $p$ let $J(\chi, \psi) = \sum_{n \bmod p} \chi(n) \psi(1 - n)$. This is a Jacobi sum.

1. Let $\chi$, $\psi$ and $\chi\psi$ be different from $\chi_0$. Show that $J(\chi, \psi) = \frac{g(\chi) g(\psi)}{g(\chi\psi)}$ and $|J(\chi, \psi)| = \sqrt p$.
2. Let $p = 4k + 1$. Show that $p$ is a sum of two squares of integers.
3. Compute $J(\chi, \chi)$ for the character modulo $13$ with $\chi(2) = i$, and check part 2.
:::

::: exercise exr:anch-lower-sum {level=2}
Let $\chi$ be a primitive character modulo $q > 1$, and let $S(t) = \sum_{n \le t} \chi(n)$. Write $g(\chi)$ as an integral of $S(t)$ over $[0, q]$, and show that $|S(t)| \ge \frac{\sqrt q}{2\pi}$ for some $t$.
:::

::: exercise exr:anch-l-one-odd {level=2}
Let $\chi$ be an odd primitive character modulo $q$. Use the functional equation and @prop:anch-continuation to show that
$$ L(1, \chi) = \frac{\pi i \, g(\chi)}{q^2} \sum_{a = 1}^q a \, \bar\chi(a) . $$
What does this say for $\chi_D$ with $D < 0$? Find $L(1, \chi_{-7})$. (In T2 the number $-\frac{1}{|D|} \sum_a a \chi_D(a)$ is the class number of a quadratic field for $D < -4$.)
:::

::: exercise exr:anch-negative-values {level=2}
Let $\chi$ be a character modulo $q$, primitive or not, and let $n \ge 0$ be an integer.

1. Show that $L(-n, \chi) = 0$ if $\chi(-1) = (-1)^n$, except for $n = 0$ and $q = 1$.
2. Show that $L(-n, \chi) \neq 0$ if $\chi(-1) = (-1)^{n + 1}$ and $n \ge 1$.
3. Find an odd character $\chi$ with $L(0, \chi) = 0$.
:::

::: exercise exr:anch-pv-even {level=3}
Let $\chi$ be an even primitive character modulo $q > 1$, and let $S = \sum_{n \le N} \chi(n)$ with $1 \le N < q$.

1. Show that $S = \frac{1}{2 g(\bar\chi)} \sum_{a = 1}^{q - 1} \bar\chi(a) \frac{\sin(\pi a m/q)}{\sin(\pi a/q)}$ with $m = 2N + 1$. Deduce that $|S| < \frac1\pi \sqrt q \log \frac{4q}{\pi}$.
2. Improve this to $|S| \le \frac{2}{\pi^2} \sqrt q \log q + O(\sqrt q)$ with an absolute constant. You may use $|\sin x| = \frac2\pi - \frac4\pi \sum_{k \ge 1} \frac{\cos 2kx}{4k^2 - 1}$ and $\frac{\sin^2 lx}{\sin x} = \sum_{j = 1}^l \sin (2j - 1)x$.
:::

::: exercise exr:anch-gauss-squares {level=3}
Let $p$ be an odd prime, and for $p \nmid c$ let $K(c) = \sum_{ab \equiv c} e(\frac{a + b}{p})$, where $a$ and $b$ run through the classes modulo $p$ with $ab \equiv c$.

1. Show that $\sum_\chi g(\chi)^2 = (p - 1) K(1)$, where $\chi$ runs through all characters modulo $p$.
2. Check this for $p = 7$, where $K(1) = 2.0489$: compute $K(1)$ with cosines.
3. Show that $\sum_{c = 1}^{p - 1} |K(c)|^2 = p^2 - p - 1$. So $|K(c)| < p$ for every $c$, and most of these sums are not much larger than $\sqrt p$.
:::

::: exercise exr:anch-hurwitz-functional {level=3}
This exercise proves the functional equation of $L(s, \chi)$ without theta functions. Let $0 < a \le 1$.

1. Show that $\zeta(s, a) = - \frac{s(s + 1)}{2} \int_0^\infty \tilde B_2(v - a) \, v^{-s - 2} \, dv$ for $-2 < \sigma < -1$, where the integral is a limit over $[0, T]$ as $T \to \infty$.
2. You may use $\int_0^\infty v^{w - 1} e^{\pm iv} \, dv = \Gamma(w) e^{\pm \pi i w/2}$ for $0 < \operatorname{Re} w < 1$. Insert the series $\tilde B_2(x) = \frac{1}{\pi^2} \sum_{n \ge 1} \frac{\cos 2\pi nx}{n^2}$ and show that for $-2 < \sigma < -1$
$$ \zeta(s, a) = \frac{\Gamma(1 - s)}{(2\pi)^{1 - s}} \sum_{n = 1}^\infty \frac{e^{-\pi i (1 - s)/2} \, e(na) + e^{\pi i (1 - s)/2} \, e(-na)}{n^{1 - s}} . $$
3. Let $\chi$ be primitive modulo $q > 1$. Deduce @eq:anch-l-asymmetric.
:::

::: exercise exr:anch-off-line {level=4 source=davenportheilbronn1936}
Let $\chi$ be the character modulo $5$ with $\chi(2) = i$, and let $\kappa = \tan(\frac12 \arg W(\chi)) = 0.284079\ldots$ Put
$$ f(s) = \frac{1 - i\kappa}{2} L(s, \chi) + \frac{1 + i\kappa}{2} L(s, \bar\chi) . $$

1. Show that $f(s) = \sum c_n n^{-s}$ with $c_n = 1, \kappa, -\kappa, -1, 0$ for $n \equiv 1, 2, 3, 4, 5$ modulo $5$, and that $f$ has a functional equation with $s$ and $1 - s$, like $L(s, \chi_{-4})$.
2. Find with a computer a zero of $f$ near $0.81 + 85.70 i$. How sure are you that it is not on the critical line?
3. Read about functions of this kind in the two papers of Davenport and Heilbronn, or in Section 10.25 of Titchmarsh's book. Which property of $L(s, \chi)$ does $f$ not have?
:::

::: exercise exr:anch-schur {level=4 source=schur1918}
Read Schur's note on the inequality, which follows a paper by Pólya in the same volume, or read Chapter 23 of Davenport's book. Then prove the inequality for a primitive character in this short way, and compare it with our proof.

1. Show that $|S| \le \frac{2}{\sqrt q} \sum_{1 \le a < q/2} \frac{1}{\sin(\pi a/q)}$ for a primitive character modulo $q > 1$. Why may the term $a = \frac q2$ be left out when $q$ is even?
2. Use $\sin \pi x \ge 2x$ for $0 \le x \le \frac12$ and $\frac1a < \log \frac{2a + 1}{2a - 1}$ to get $|S| < \sqrt q \log q$.
:::

::: exercise exr:anch-compute {level=2 compute=true}
For an odd prime $p$ let $M(p)$ be the largest value of $\big| \sum_{n \le x} \big( \frac np \big) \big|$ over $x$. Compute $r(p) = \frac{M(p)}{\sqrt p}$ for all odd primes $p \le 10^5$. Find the smallest and the largest value and the median. Compare the means for the primes $4k + 1$ and $4k + 3$. Can you explain the difference?
:::

::: exercise exr:anch-lean {level=2 lean=true}
In Mathlib a character modulo $q$ is a `DirichletCharacter ℂ q`, a function on `ZMod q`, and the principal one is `1`. Prove in Lean that the sum of a character $\chi \neq \chi_0$ over a complete set of residues is $0$. Follow the proof of @thm:anch-orthogonality and do not use a finished lemma on sums.
:::

## Talk about it

- Explain to a friend why complex numbers help to count primes that end in the digit $7$.
- Teach the difference between the period, the modulus and the conductor of a character with the character $1, 0, 0, 0, 1, 0$. Which question do you ask first?
- Project: choose a modulus $q \le 50$ and draw the partial sums of all primitive characters modulo $q$ as paths in the plane. Compare the pictures for even and odd characters, and explain what you see at $x = \frac q2$.
