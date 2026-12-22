---
title: The first case of Fermat's last theorem
---

Now we have everything for the proof of 1847 in its correct form. We state the theorem, prove one lemma on ideals, and then make the computation modulo $p$.

## The statement

For an odd prime $p$ one divides Fermat's last theorem into two parts. The **first case of Fermat's last theorem** says that $x^p + y^p = z^p$ has no solution in integers with $p \nmid xyz$. The second case is about solutions in which $p$ divides $xyz$ and $xyz \neq 0$.

For small $p$ one can try a congruence. A cube is $0$ or $\pm1$ modulo $9$. If $3 \nmid xyz$, then $x^3 + y^3$ is $0$ or $\pm2$ modulo $9$, and $z^3$ is $\pm1$. So the first case is true for $p = 3$. In the same way a fifth power is $0$, $\pm1$ or $\pm7$ modulo $25$. If $5 \nmid xyz$, then $x^5 + y^5$ is $0$, $\pm2$, $\pm6$, $\pm8$ or $\pm14$, and none of these is $\pm1$ or $\pm7$ modulo $25$. But for $p = 7$ the congruence modulo $49$ has solutions (@exr:cyfd-forty-nine). So we need a better idea.

::: theorem thm:cyfd-first-case (Kummer: the first case for a regular prime)
Let $p$ be a regular prime. Then there are no integers $x, y, z$ with $x^p + y^p = z^p$ and $p \nmid xyz$.
:::

## The ideals are coprime

::: lemma lem:cyfd-coprime (Coprime factors)
Let $x$ and $y$ be coprime integers with $p \nmid x + y$. Then the ideals $(x + \zeta^i y)$ for $0 \leq i < p$ are pairwise coprime in $\mathbb{Z}[\zeta]$.
:::

::: proof
Suppose that a prime $\mathfrak{q}$ contains $x + \zeta^i y$ and $x + \zeta^j y$ with $0 \leq i < j < p$. Then it contains the difference $\zeta^i(1 - \zeta^{j-i})y$. The number $1 - \zeta^{j-i}$ is a unit times $\lambda$ by @eq:cyfd-ratio. So $\lambda y \in \mathfrak{q}$. In the same way $\zeta^j(x + \zeta^i y) - \zeta^i(x + \zeta^j y)$ gives $\lambda x \in \mathfrak{q}$.

If $\lambda \notin \mathfrak{q}$, then $x, y \in \mathfrak{q}$, and $1 \in \mathfrak{q}$ because $x$ and $y$ are coprime. This is false. If $\lambda \in \mathfrak{q}$, then $\zeta^i \equiv 1 \pmod{\mathfrak{q}}$, so $x + y \in \mathfrak{q}$. Also $\mathfrak{q} \cap \mathbb{Z} = p\mathbb{Z}$, since $\lambda$ divides $p$. So $p \mid x + y$, against the hypothesis.
:::

## The proof

::: proof (Proof of @thm:cyfd-first-case)
For $p = 3$ we have the congruence modulo $9$. Let $p \geq 5$, and suppose that there is a solution.

*Step 1. A symmetric equation.* Replace $z$ by $-z$. Then $x^p + y^p + z^p = 0$ with $p \nmid xyz$, and $x$, $y$ and $z$ play the same role. If a prime divides two of the numbers, then it divides the third, and we divide all three by it. So we can suppose that they are pairwise coprime. By Fermat's little theorem $x + y + z \equiv 0 \pmod p$. If $x \equiv y \equiv z \pmod p$, then $3x \equiv 0$, which is false because $p \geq 5$ and $p \nmid x$. So two of the numbers are different modulo $p$, and we call them $x$ and $y$. Now
$$ x \not\equiv y \pmod p , \qquad p \nmid x + y , $$ {#eq:cyfd-choice}
because $x + y \equiv -z$.

*Step 2. Ideals.* By @eq:cyfd-factor
$$ \prod_{i=0}^{p-1}(x + \zeta^i y) = (-z)^p . $$
The factors are pairwise coprime by @lem:cyfd-coprime. So each ideal $(x + \zeta^i y)$ is a $p$-th power (@prop:idfn-product-power). In particular $(x + \zeta y) = \mathfrak{a}^p$.

*Step 3. Back to numbers.* The ideal $\mathfrak{a}^p$ is principal and $p$ is regular. By @lem:cyfd-regular $\mathfrak{a} = (\alpha)$ with $\alpha \in \mathbb{Z}[\zeta]$. So $x + \zeta y = u\alpha^p$ with a unit $u$.

*Step 4. The unit disappears.* By @cor:cyfd-units-integer there is an integer $k$ with
$$ x + \zeta y - \zeta^k x - \zeta^{k-1}y \equiv 0 \pmod p . $$ {#eq:cyfd-four-terms}

*Step 5. The contradiction.* We can take $0 \leq k < p$. We compare the four exponents $0$, $1$, $k$, $k - 1$ modulo $p$.

- If $k = 0$, then the terms with $x$ cancel, and $(\zeta - \zeta^{-1})y$ is divisible by $p$. The exponents $1$ and $-1$ are different modulo $p$. By @lem:cyfd-basis $p \mid y$.
- If $k = 1$, then the congruence is $(x - y)(1 - \zeta) \equiv 0$. By @lem:cyfd-basis $p \mid x - y$, against @eq:cyfd-choice.
- If $k = 2$, then the terms with $y$ cancel, and $x(1 - \zeta^2) \equiv 0$. So $p \mid x$.
- If $3 \leq k \leq p - 1$, then $0$, $1$, $k - 1$ and $k$ are four different exponents. There are $p \geq 5$ powers of $\zeta$, so one power has the coefficient $0$, and @lem:cyfd-basis applies. So $p \mid x$.

Each case contradicts $p \nmid xyz$ or $x \not\equiv y$.
:::

@fig:cyfd-proof shows the steps and the place of each hypothesis.

::: figure fig:cyfd-proof {fig=t2-cyfd-proof width=0.95}
The steps of the proof of the first case. The label on an arrow is the fact that the step uses. The hypothesis that $p$ is regular enters only once, between the ideal and the number.
:::

::: example ex:cyfd-first-case-five (The proof for $p = 5$)
For $p = 5$ Step 5 uses all of the room that there is. The case $k = 3$ has the exponents $0, 1, 2, 3$, and the case $k = 4$ has $0, 1, 3, 4$. In each case exactly one power of $\zeta$ is missing. For $p = 3$ there is no room for four exponents, and the sum $1 + \zeta + \zeta^2 = 0$ destroys the argument. The congruence modulo $9$ replaces it.
:::

::: pitfall pit:cyfd-choice (The case $x \equiv y$)
The case $k = 1$ gives only $x \equiv y \pmod p$. This is no contradiction in itself. One must choose the names of the three numbers before the factorization, as in Step 1. If one starts with $x^p + y^p = z^p$ and does not change the sign of $z$, then the symmetry of the three numbers is hidden, and one can overlook this case.
:::

## What the proof covers

The regular primes below $100$ are all odd primes except $37$, $59$ and $67$, as Section 8 shows. So the theorem settles the first case for $21$ exponents below $100$. For an irregular prime the proof stops at Step 3 and only there. One can still use weaker information about the class of $\mathfrak{a}$. This class is not arbitrary, because it comes from a special equation, and much of the later theory studies such classes.

::: check chk:cyfd-first-case
1. Why is a congruence modulo $p$ not enough to prove the first case for any $p$?
2. In which steps does the proof use $p \nmid xyz$?
3. Let $p = 5$, $x = 1$, $y = 1$. What is the common factor of the numbers $x + \zeta^i y$? Do the same for $x = 2$, $y = 3$.
:::
