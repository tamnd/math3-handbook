---
title: Fermat's last theorem
---

Around 1637 Fermat read the problem of Diophantus that asks to split a square into two squares. In the margin of his copy he wrote that a cube cannot be split into two cubes, nor any higher power into two like powers. He added that he had a marvellous proof, which the margin was too narrow to hold. His son printed the note in an edition of Diophantus in 1670 [@weil1984].

::: definition def:dio-flt (Fermat's last theorem)
**Fermat's last theorem** is the statement that for every integer $n \geq 3$ the equation $x^n + y^n = z^n$ has no solution in positive integers.
:::

::: lean def:dio-flt
:::

No proof by Fermat for general $n$ is known. His proof for $n = 4$ is the descent of @thm:dio-fermat-four. By @prop:dio-flt4 it is enough to treat $n = 4$ and the odd primes $n = p$. If $p \mid n$, a solution for $n$ gives one for $p$, with $x^{n/p}$, $y^{n/p}$, $z^{n/p}$.

@fig:dio-flt-history shows the main steps over the following 358 years.

::: figure fig:dio-flt-history {fig=t1-dio-flt-history width=0.95}
A time line of Fermat's last theorem, not to scale. Euler's case $n = 3$ is in his Algebra [@euler1770], Kummer's regular primes in [@kummer1850], and the final proof in [@wiles1995; @taylorwiles1995].
:::

## Single exponents

Euler treated $n = 3$ in his Algebra of 1770 [@euler1770]. His proof is a descent in numbers of the form $a + b\sqrt{-3}$. It uses, without proof, a fact about cubes of this form that needs the unique factorization of the integers of $\mathbb{Q}(\sqrt{-3})$. That fact is true, and Euler's argument can be completed. Around 1825 Dirichlet and Legendre settled $n = 5$, and in 1839 Lamé settled $n = 7$. Each new exponent needed new and longer arguments.

## Kummer and the cyclotomic integers

For an odd prime $p$ let $\zeta \neq 1$ be a complex $p$th root of unity. Then
$$
x^p + y^p = (x + y)(x + \zeta y)(x + \zeta^2 y) \cdots (x + \zeta^{p - 1} y) .
$$
If the ring $\mathbb{Z}[\zeta]$ had unique factorization, an argument like that of @prop:dio-mordell-minus-two would go far. But for $p = 23$ it does not. Kummer repaired the argument with his ideal numbers. In 1850 he proved the theorem for every regular prime $p$, a prime that divides no numerator of the Bernoulli numbers $B_2, B_4, \dots, B_{p-3}$ [@kummer1850]. Below 100 only 37, 59 and 67 are irregular. Kummer's ideal numbers led to the ideals of T2.

## Wiles's proof

The final proof went through elliptic curves. In the 1980s Frey suggested that a solution $a^p + b^p = c^p$ would give the curve $y^2 = x(x - a^p)(x + b^p)$, a curve too strange to be modular. Ribet proved that it could not be modular. So the theorem would follow from the conjecture of Taniyama and Shimura that every elliptic curve over $\mathbb{Q}$ is modular, for the semistable curves of this kind.

Andrew Wiles announced a proof of this case in lectures at Cambridge in June 1993. A gap appeared in one step. With Richard Taylor he closed it in 1994, and the two papers appeared in 1995 [@wiles1995; @taylorwiles1995]. T4 introduces elliptic curves, modular forms and the outline of the proof.

## Three different exponents

What happens when the three exponents can differ? The equation $3^3 + 6^3 = 3^5$ is an example, and there all three bases are divisible by 3. *Beal's conjecture* says that this is no accident: if $x^i + y^j = z^k$ with positive integers $x, y, z$ and exponents $i, j, k \geq 3$, then some prime divides $x$, $y$ and $z$. The condition on the exponents is needed, as $1 + 2^3 = 3^2$ shows.

The conjecture contains Fermat's theorem for $n \geq 3$. If $x^n + y^n = z^n$ and a prime $p$ divides all three numbers, then $x/p$, $y/p$, $z/p$ is a smaller solution. Repeat this until no common prime is left, against the conjecture.

As of December 2026 no refereed proof is known. A preprint of OpenAI, dated December 14, 2026, claims a proof [@openai2026db]. It is not refereed at the time of writing, and this chapter does not use it.

::: check chk:dio-flt
1. Show that a solution of $x^6 + y^6 = z^6$ gives a solution of $x^3 + y^3 = z^3$.
2. Factor $x^3 + y^3$ over $\mathbb{Z}[\zeta]$ with $\zeta = (-1 + \sqrt{-3})/2$.
3. Which exponents $n \leq 20$ does @prop:dio-flt4 settle?
:::
