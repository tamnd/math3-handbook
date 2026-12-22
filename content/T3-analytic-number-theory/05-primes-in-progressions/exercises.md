---
title: Exercises
---

::: exercise exr:anpr-six-k-five {level=1}
Show with Euclid's argument that there are infinitely many primes $p \equiv 5 \pmod 6$. Which new prime does your proof give for the list $5, 11$?
:::

::: exercise exr:anpr-three-square {level=1}
For which primes $p$ is 3 a square modulo $p$? Find the limit of their share of all primes. Compare it with the counts modulo 12 up to $10^6$, which are $19\,564$, $19\,611$, $19\,667$ and $19\,654$ for the classes 1, 5, 7 and 11.
:::

::: exercise exr:anpr-last-digits {level=1}
1. Let $m$ be a number with $k$ digits that ends with 1, 3, 7 or 9. Show that there are infinitely many primes whose last $k$ digits are the digits of $m$. Find the least one for $m = 1111$.
2. Which share of the primes ends with the digits of $m$?
:::

::: exercise exr:anpr-detector-eight {level=1}
Write the function that is 1 for $n \equiv 1 \pmod 8$ and 0 for other $n$ with the four characters modulo 8. Do the same for the class 3. Use the result to write $\sum_{p \equiv 1 \, (8)} p^{-s}$ with four functions $\log L(s, \chi)$ and a bounded term.
:::

::: exercise exr:anpr-cyclotomic {level=2}
Let $q \ge 2$, and let $\Phi_q$ be the cyclotomic polynomial of T1 (@def:cheb-cyclotomic). Do not use characters.

1. Let $p \nmid q$ be a prime that divides $\Phi_q(m)$ for an integer $m$. Show that $m$ has the order $q$ modulo $p$, and deduce $p \equiv 1 \pmod q$.
2. Deduce that infinitely many primes are $\equiv 1 \pmod q$.
:::

::: exercise exr:anpr-s-version {level=2}
Let $\gcd(a, q) = 1$, $x \ge e$ and $s = 1 + \frac{1}{\log x}$.

1. Show that $\sum_{p \equiv a \, (q)} \frac{\log p}{p^s} = \frac{\log x}{\varphi(q)} + O_q(1)$, where the sum has all primes of the class.
2. Deduce an upper bound for the sum of $\frac{\log p}{p}$ over the $p \le x$ in the class. By which factor is it worse than @thm:anpr-dirichlet?
:::

::: exercise exr:anpr-grouping {level=2}
Show without theory that $L(1, \chi) > 0$ for the character $\chi \ne \chi_0$ modulo 3, for the one modulo 4, and for $\chi_5$. Group the terms of the series.
:::

::: exercise exr:anpr-landau-quotient {level=2}
Let $\chi \ne \chi_0$ be a real character. Prove $L(1, \chi) \ne 0$ with the function $F(s) = \frac{\zeta(s) L(s, \chi)}{\zeta(2s)}$ and Landau's lemma. Do not use @lem:anpr-positive. Hint: what happens to $F$ at $s = \frac12$?
:::

::: exercise exr:anpr-neighbours {level=2}
Let $k \ge 1$. Show that there are infinitely many primes $p$ such that each of $p - 1$ and $p + 1$ has more than $k$ different prime factors. Find such a prime for $k = 2$.
:::

::: exercise exr:anpr-chi-sum {level=2}
Let $\chi \ne \chi_0$ be a character modulo $q$.

1. Show that $\sum_p \frac{\chi(p)}{p}$ converges, and that the part with $p > x$ is $O_q\big( \frac{1}{\log x} \big)$.
2. Deduce that $\prod_{p \le x} \big( 1 - \frac{\chi(p)}{p} \big)^{-1} \to L(1, \chi)$ for $x \to \infty$.
:::

::: exercise exr:anpr-gaps {level=2}
Let $\gcd(a, q) = 1$, and let $p_1 < p_2 < \cdots$ be the primes in the class $a$ modulo $q$.

1. Show that the gaps $p_{n + 1} - p_n$ are not bounded.
2. Show that $\frac{p_{n + 1} - p_n}{\log p_n} > c$ for infinitely many $n$, for each $c < \varphi(q)$.
:::

::: exercise exr:anpr-local-root {level=3}
1. Show that $f(X) = (X^2 + 1)(X^2 - 2)(X^2 + 2)$ has a root modulo every prime, no rational root, and no root modulo 8.
2. Show that $g(X) = (X^2 - 13)(X^2 - 17)(X^2 - 221)$ has a root modulo every integer $m \ge 1$ and no rational root.
3. Show that no polynomial $X^2 - n$ and no product of two such polynomials has a root modulo every prime unless it has an integer root.
:::

::: exercise exr:anpr-error-constant {level=3}
How does the error in @thm:anpr-dirichlet depend on $q$? Let $q \ge 3$ and $T_\chi(x) = \sum_{d \le x} \frac{\chi(d) \Lambda(d)}{d}$. All constants here are absolute.

1. Show that $L(1, \chi)\, T_\chi(x) = O(\log^2 q)$ for $\chi \ne \chi_0$. Use @thm:anch-polya-vinogradov for the inner sums over $m > \sqrt q \log q$ and a trivial bound for the others.
2. Deduce $T_\chi(x) = O(\sqrt q \, \log^3 q)$ for real $\chi$.
3. Show that $|L(1, \chi)| \ge \frac{c}{\log^7 q}$ for complex $\chi$. Use @eq:anpr-three-four-one with $t = 0$, and @prop:anch-near-one.
4. Show that the error in @eq:anpr-dirichlet is $O(\log^9 q)$. Why does the factor $\sqrt q$ disappear?
:::

::: exercise exr:anpr-first-digits {level=3}
Let $D$ be the set of the primes whose first decimal digit is $d$, and let $D(x)$ be the number of $p \le x$ in $D$.

1. For $d = 1$ show that $\frac{D(x)}{\pi(x)}$ tends to $\frac59$ along $x = 2 \cdot 10^k$ and to $\frac19$ along $x = 10^k$. So the primes with the first digit 1 have no density.
2. Show that $\frac{1}{\log\log x} \sum_{p \le x,\, p \in D} \frac1p \to \log_{10} \big( 1 + \frac1d \big)$.
:::

::: exercise exr:anpr-mobius-classes {level=3}
Let $M(x; q, a)$ be the sum of $\mu(n)$ over the $n \le x$ with $n \equiv a \pmod q$. Show that $M(x; q, a) = o(x)$ for $x \to \infty$, for each $q \ge 1$ and each integer $a$. Begin with $\gcd(a, q) = 1$ and the numbers $1 + \mu(n) \ge 0$.
:::

::: exercise exr:anpr-dirichlet-memoir {level=4 source=dirichlet1837}
Read the memoir of 1837. An English translation is on arXiv with the number 0808.1408.

1. Dirichlet takes a prime modulus first. How does he show $L(1, \chi) \ne 0$ for the real character modulo $p$ if $p = 4k + 3$, and if $p = 4k + 1$? Write both proofs in our notation.
2. How does he treat the complex characters? Compare with @prop:anpr-complex.
3. What does he say about real characters for a modulus that is not a prime? Which theorem does he use, and which later work contains it?
:::

::: exercise exr:anpr-races {level=2 compute=true}
Write @alg:anpr-race as a program. Run the races of all classes prime to $q$ for $q = 3, 4, 5, 8$ up to $10^8$.

1. Find for each $q$ the number of changes, and the number of primes at which each class leads.
2. Modulo 4, find the ranges in which the class 1 leads after $10^6$.
3. Does the class 1 modulo 8 ever lead?
:::

::: exercise exr:anpr-lean {level=2 lean=true}
Mathlib has Dirichlet's theorem as `Nat.infinite_setOfPred_prime_and_eq_mod`. Prove in Lean:

1. for $\gcd(a, q) = 1$ and each $n$ there is a prime $p > n$ with $p \equiv a \pmod q$;
2. for each $n$ there is a prime $p > n$ that is a sum of two squares.
:::

## Talk about it

- Explain to a friend why the complex characters are the easy case. Many people expect the opposite.
- A newspaper writes: "The primes prefer the last digits 3 and 7." What is true in this sentence, and what is false?
- Project: choose a modulus $q$ with several squares, for example 24. Run the race of all classes, scale the differences by $\frac{\sqrt x}{\log x}$, and compare them with @prop:anpr-squares. Which order of the classes do you find most often?
