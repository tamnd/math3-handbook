---
title: The proof of 1847
---

Lamé's idea was good, and the proof of this chapter keeps most of it. In this section we go through the idea, and we find the exact places where it needs more than Lamé had. These places are the plan of the chapter.

## The factorization

Let $p$ be an odd prime and $\zeta = \zeta_p$. The polynomial $T^p - 1$ is the product of the factors $T - \zeta^i$ for $0 \leq i < p$. For $y \neq 0$ put $T = -x/y$ and multiply by $-y^p$. Since $p$ is odd, this gives
$$ x^p + y^p = (x + y)(x + \zeta y)(x + \zeta^2 y) \cdots (x + \zeta^{p-1} y) , $$ {#eq:cyfd-factor}
and for $y = 0$ the formula is also true. All factors are in the ring $\mathbb{Z}[\zeta]$ of the sums $a_0 + a_1\zeta + \dots + a_{p-2}\zeta^{p-2}$ with integers $a_i$.

::: definition def:cyfd-integer (Cyclotomic integer)
A **cyclotomic integer** is an element of a ring $\mathbb{Z}[\zeta_n]$, that is, a sum of roots of unity with integer coefficients.
:::

::: lean def:cyfd-integer
:::

::: example ex:cyfd-factor-five (Two sums of fifth powers)
For $p = 5$ the product of the factors with $i \neq 0$ is
$$ \frac{x^5 + y^5}{x + y} = x^4 - x^3y + x^2y^2 - xy^3 + y^4 . $$
It is the norm of $x + \zeta y$. For $x = 2$, $y = 1$ it is $11$, so $2 + \zeta$ has the norm $11$, and $33 = 3 \cdot 11$ (@fig:cyfd-opening). For $x = 3$, $y = 2$ it is $55$, and $275 = 5 \cdot 55$. Here the first factor $5$ and the norm $55$ have the common factor $5$. We will see that this happens exactly when $5 \mid x + y$.
:::

## Lamé's argument

Suppose that $x^p + y^p = z^p$ with integers $x, y, z$ that are pairwise coprime and not $0$. Lamé's argument has three steps.

1. The factors $x + \zeta^i y$ are pairwise coprime, or they have a known common factor.
2. Their product is the $p$-th power $z^p$. So each of them is a $p$-th power, up to the common factor.
3. An equation $x + \zeta y = \alpha^p$ in $\mathbb{Z}[\zeta]$ leads to a contradiction.

For the exponent $2$ the same plan works, and it is a good test of the method.

::: example ex:cyfd-pythagoras (The plan for squares)
Let $x^2 + y^2 = z^2$ with coprime $x$ and $y$ and odd $z$. Then $(x + iy)(x - iy) = z^2$ in $\mathbb{Z}[i]$. A common prime factor of the two factors divides $2x$ and $2y$, so it divides $2$. It also divides $z$, and $z$ is odd, so there is none. The ring $\mathbb{Z}[i]$ has unique factorization, so $x + iy = u(a + bi)^2$ with a unit $u$. The units are $\pm1$ and $\pm i$, and $-1 = i^2$ can go into the square. For $u = 1$ we get
$$ x = a^2 - b^2 , \quad y = 2ab , \quad z = \pm(a^2 + b^2) , $$
and for $u = i$ the roles of $x$ and $y$ change, with a sign. Every Pythagorean triple with coprime entries has one of these two forms.
:::

The example uses two facts about $\mathbb{Z}[i]$. The ring has unique factorization, and its units are known. We need both facts because the correct conclusion of step 2 is not "each factor is a square". The correct conclusion is "each factor is a unit times a square".

## What was missing

*Unique factorization.* Step 2 is true in a ring with unique factorization, after the correction by units. In Chapter 3 we saw a ring where it is false (@sec:idfn-opening), and in Section 5 we prove that $\mathbb{Z}[\zeta_{23}]$ has no unique factorization. So for $p = 23$ step 2 has no proof of this kind. The remedy is @prop:idfn-product-power. If the *ideals* $(x + \zeta^i y)$ are pairwise coprime, then they are $p$-th powers of ideals. This is true in every ring of integers. For this we must know that $\mathbb{Z}[\zeta]$ is a ring of integers, and this is Section 2.

*From ideals back to numbers.* If $(x + \zeta y) = \mathfrak{a}^p$, then we want $\mathfrak{a}$ to be principal. We know that $\mathfrak{a}^p$ is principal, so the class of $\mathfrak{a}$ has order $1$ or $p$ in the ideal class group. A prime $p$ is called regular if the order $p$ does not occur. This is the subject of Section 5.

*Units.* If $\mathfrak{a} = (\alpha)$, then $x + \zeta y = \varepsilon\alpha^p$ with a unit $\varepsilon$ of $\mathbb{Z}[\zeta]$. For $p \geq 5$ this ring has infinitely many units. For $p = 5$ the powers of $1 + \zeta$ are different units, as we will see in Section 4. So a list of the units is not possible, but Kummer found a property of all units that is enough.

*The final contradiction.* Step 3 is a computation modulo $p$ in $\mathbb{Z}[\zeta]$. It works if $p$ does not divide $xyz$. This is the first case of the theorem. If $p$ divides one of the three numbers, then the factors have the common factor $1 - \zeta$, and one needs a descent. For $p = 3$ we do it in Section 7. For general regular $p$ it is Kummer's second case, and Section 8 gives an outline.

::: remark rem:cyfd-what-fails
The failure of unique factorization does not say that Fermat's theorem is false for the exponent $23$. It says only that this proof does not exist in this form. In fact $23$ is a regular prime, and the proof with ideals works for it.
:::

The three gaps are different in kind. Rings of integers were not known in 1847, but Kummer had proved that his ideal factors of the numbers of $\mathbb{Z}[\zeta]$ are unique [@kummer1847]. The gap of the class group cannot be closed for every $p$. The gap of the units is closed by one short lemma. Notes at the end of the chapter tell what happened in Paris and Breslau between March and May 1847.

::: check chk:cyfd-opening
1. Write $x^3 + y^3$ as a product of three factors in $\mathbb{Z}[\zeta_3]$, and check the formula for $x = 2$, $y = 1$.
2. Where does the proof of @eq:cyfd-factor use that $p$ is odd? Give the formula for $x^p - y^p$.
3. In $\mathbb{Z}$ we have $(-4) \cdot (-9) = 6^2$, and $-4$ and $-9$ are coprime. Why is $-4$ not a square, and what is the correct conclusion?
:::
