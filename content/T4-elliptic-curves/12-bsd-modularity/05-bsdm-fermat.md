---
title: The modularity theorem and Fermat
---

Section 12.4 matched one curve with one cusp form. This section states that every curve has its form, and follows the proof of Fermat's last theorem built on it.

## The modularity theorem

The group $\Gamma_0(N)$ acts on $\mathbb{H}$, and the quotient $\Gamma_0(N)\backslash\mathbb{H}$, with its cusps added, is a compact Riemann surface. It is the modular curve $X_0(N)$, defined over $\mathbb{Q}$, and its genus is $\dim S_2(\Gamma_0(N))$. So $X_0(11)$ has genus 1, and it is an elliptic curve isogenous to 11a3 [@cremona1997].

::: theorem thm:bsdm-modularity (Modularity theorem)
Let $E$ be an elliptic curve over $\mathbb{Q}$ of conductor $N$. There is a newform $f = \sum b_n q^n$ in $S_2(\Gamma_0(N))$ with $b_n = a_n$ for every $n \ge 1$. So $L(E, s) = L(f, s)$, and there is a nonconstant map from $X_0(N)$ onto $E$ defined over $\mathbb{Q}$.
:::

We state the **modularity theorem** without proof. Taniyama asked a form of the question in 1955, and Shimura made it precise. Weil proved in 1967 that the functional equations of $L(E, s)$ and its twists imply modularity, with the conductor as the level [@weil1967].

Wiles proved it for semistable curves in 1995 [@wiles1995], with a step completed jointly with Taylor [@taylorwiles1995]. Breuil, Conrad, Diamond and Taylor extended the proof to every curve over $\mathbb{Q}$ in 2001 [@breuil2001]. By Section 12.4 the theorem implies @thm:bsdm-continuation.

## The Frey curve

By @prop:dio-flt4 and the remark after @def:dio-flt, Fermat's last theorem reduces to the exponent 4 and the odd primes. Euler treated $p = 3$ [@euler1770], with a gap that can be filled, as T1 explains. So let $p \ge 5$ be prime, and suppose that
$$ a^p + b^p = c^p $$ {#eq:bsdm-fermat}
with nonzero integers $a$, $b$, $c$. We may divide by a common factor and assume that $\gcd(a, b, c) = 1$. A prime dividing two of the numbers divides the third, so they are pairwise coprime. Exactly one of them is even, since a sum of two odd numbers is even.

Since $p$ is odd, @eq:bsdm-fermat reads $a^p + b^p + (-c)^p = 0$, which is symmetric in $a$, $b$, $-c$ and unchanged when all three change sign. Permuting, we may take $b$ even. Changing all signs if needed, we may take $a \equiv 3 \pmod 4$. Put
$$ A = a^p , \qquad B = b^p , \qquad C = c^p , \qquad A + B = C . $$
For odd $a$ we have $a^2 \equiv 1 \pmod 8$, so $A = a^p \equiv a \equiv 3 \pmod 4$. And $2^5 \mid B$, since $b$ is even and $p \ge 5$. We call these the normalized solutions.

Frey suggested that a solution would give an elliptic curve with strange properties [@frey1986]. The **Frey curve** of the solution is
$$ E_{A, B} : \ y^2 = x(x - A)(x + B) = x^3 + (B - A)x^2 - ABx . $$ {#eq:bsdm-frey}
Its roots $0$, $A$ and $-B$ differ by $A$, $B$ and $C$ (@fig:bsdm-frey), all $p$-th powers, so the discriminant is almost a $2p$-th power.

::: figure fig:bsdm-frey {fig=t4-bsdm-frey width=0.85}
The cubic $x(x - A)(x + B)$ for the toy values $A = 3$, $B = 5$, with its roots $-B$, $0$, $A$ on the $x$-axis. The three gaps between the roots are $B$, $A$ and $A + B = C$. For a solution of $a^p + b^p = c^p$, each gap is a $p$-th power.
:::

::: proposition prop:bsdm-frey-discriminant (The Frey curve)
Let $(a, b, c)$ be a normalized solution of @eq:bsdm-fermat with $p \ge 5$, and let $E_{A, B}$ be its Frey curve.

(a) The equation @eq:bsdm-frey has $\Delta = 16(ABC)^2 = 16(abc)^{2p}$ and $c_4 = 16(A^2 + AB + B^2)$.

(b) Let $q$ be an odd prime. If $q \nmid abc$, then $E_{A, B}$ has good reduction at $q$. If $q \mid abc$, then @eq:bsdm-frey is minimal at $q$ and $E_{A, B}$ has multiplicative reduction there.

(c) $E_{A, B}$ has multiplicative reduction at 2. So it is semistable, and its conductor is the product of the primes that divide $abc$.
:::

::: proof
(a) For $y^2 = (x - e_1)(x - e_2)(x - e_3)$ the discriminant is $16\prod_{i < j}(e_i - e_j)^2$, by @sec:glaw-weierstrass. With the differences $A$, $B$, $C$ this gives $16(ABC)^2$. The coefficients are $a_2 = B - A$ and $a_4 = -AB$, so $b_2 = 4(B - A)$, $b_4 = -2AB$ and
$$ c_4 = b_2^2 - 24b_4 = 16(B - A)^2 + 48AB = 16(A^2 + AB + B^2) . $$

(b) If $q \nmid abc$ then $q \nmid \Delta$, and the reduction is good. Let $q \mid abc$. Since $a$, $b$, $c$ are pairwise coprime, $q$ divides exactly one of $A$, $B$, $C$. If $q \mid A$, then $A^2 + AB + B^2 \equiv B^2 \not\equiv 0$. If $q \mid B$, it is $\equiv A^2 \not\equiv 0$. If $q \mid C$, then $B \equiv -A$ and it is $\equiv A^2 - A^2 + A^2 = A^2 \not\equiv 0$. So $q \nmid c_4$. A change of variables with $u = q$ would divide $c_4$ by $q^4$, so the equation is minimal at $q$. Since $q \mid \Delta$ and $q \nmid c_4$, the reduction is multiplicative.

(c) This needs a change of variables at 2, which @exr:bsdm-frey-two carries out. Given (c), every prime of bad reduction divides $\Delta$ and so divides $abc$, and each has $f_q = 1$.
:::

So $E_{A, B}$ has a small conductor and a discriminant near a $2p$-th power. This tension drives the proof.

## Ribet's theorem

The Galois group of $\overline{\mathbb{Q}}/\mathbb{Q}$ acts on the $p$-torsion $E[p] \cong (\mathbb{Z}/p\mathbb{Z})^2$ through $\mathrm{GL}_2(\mathbb{Z}/p\mathbb{Z})$, the reduction modulo $p$ of the representation of @prop:isog-galois-gl2. For a modular curve this action comes from its newform, and Serre conjectured that it comes from a form of a level read off from the action itself [@serre1987]. For the Frey curve, each odd $q \mid abc$ has $v_q(\Delta) = 2p\,v_q(abc)$, a multiple of $p$. Then the action on $E[p]$ does not see $q$, so $q$ should drop out of the level [@serre1987]. At 2 the minimal discriminant has valuation $2p\,v_2(b) - 8$, which is not divisible by $p$, so 2 stays. Ribet proved the case that Fermat needs [@ribet1990].

::: theorem thm:bsdm-ribet (Ribet)
Let $p \ge 5$ be prime, and let $E_{A, B}$ be the Frey curve of a normalized solution of @eq:bsdm-fermat. If $E_{A, B}$ is modular, then $S_2(\Gamma_0(2))$ contains a nonzero cusp form.
:::

We state the theorem without proof. Its proof needs the action on $E[p]$ to be irreducible, and for Frey curves this follows from Mazur's work on isogenies [@mazur1977], as Ribet explains [@ribet1990].

## Fermat's last theorem

::: theorem thm:bsdm-flt (Fermat's last theorem)
For every integer $n \ge 3$, the equation $x^n + y^n = z^n$ has no solution in positive integers.
:::

::: proof
Every $n \ge 3$ is divisible by 4 or by an odd prime $p$, and a solution for $n$ gives one for that divisor, as in T1. The exponent 4 is @prop:dio-flt4, and $p = 3$ is Euler's case [@euler1770]. Let $p \ge 5$ and suppose that $x^p + y^p = z^p$ with positive integers. Then the steps above give a normalized solution $(a, b, c)$ and its Frey curve $E_{A, B}$. By @prop:bsdm-frey-discriminant it is semistable. By @thm:bsdm-modularity, in the semistable case of Wiles and Taylor-Wiles, it is modular. By @thm:bsdm-ribet there is a nonzero form in $S_2(\Gamma_0(2))$. This contradicts @eq:bsdm-small-levels. So there is no solution.
:::

The proof cites the case $p = 3$, @thm:bsdm-modularity, @thm:bsdm-ribet and @eq:bsdm-small-levels. It leaves part (c) of @prop:bsdm-frey-discriminant and the reduction steps to @exr:bsdm-frey-two and @exr:bsdm-deduce-flt. @fig:bsdm-proof-map draws the chain.

::: figure fig:bsdm-proof-map {fig=t4-bsdm-proof-map width=0.95}
The proof of Fermat's last theorem for $p \ge 5$ as a chain of five boxes. A solution of $a^p + b^p = c^p$ gives the Frey curve, which is semistable with discriminant $16(abc)^{2p}$. Wiles and Taylor-Wiles make it modular of level $N = \prod_{q \mid abc} q$. Ribet, after Serre, lowers the level to 2. The space $S_2(\Gamma_0(2))$ is 0, a contradiction.
:::

::: check chk:bsdm-fermat
1. For the toy values $A = 3$, $B = 5$ of @fig:bsdm-frey, compute $\Delta$ and $c_4$ of @eq:bsdm-frey.
2. Why does $2 \mid abc$ always hold for a solution with $\gcd(a, b, c) = 1$?
3. What would the proof need if $S_2(\Gamma_0(2))$ were not zero?
:::
