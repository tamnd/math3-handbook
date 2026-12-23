---
title: The two equations
---

We return to the equations of @sec:idfn-opening. The proof now has the right form: factor ideals, take a cube root there, and ask for its class.

::: proposition prop:idfn-two-equations (Two equations) {lean="none: the two Diophantine equations need the class groups of the quadratic fields for -5 and -26, which Mathlib does not compute"}
1. The equation $y^2 + 5 = x^3$ has no solution in integers.
2. Let $x, y$ be integers with $y^2 + 26 = x^3$. Then $(y + \sqrt{-26}) = \mathfrak{a}^3$ for an ideal $\mathfrak{a}$ of $\mathbb{Z}[\sqrt{-26}]$ of norm $x$, and $\mathfrak{a}$ is in the class of $(1)$, $\mathfrak{q}$ or $\mathfrak{q}'$. The solutions for which $\mathfrak{a}$ is principal are $(35, 207)$ and $(35, -207)$. For $(3, 1)$ and $(3, -1)$ the ideal $\mathfrak{a}$ is $\mathfrak{q}$ and $\mathfrak{q}'$.
:::

::: proof
Let $d = 5$ or $d = 26$, let $R = \mathbb{Z}[\sqrt{-d}]$, and let $y^2 + d = x^3$. Put $\delta = y + \sqrt{-d}$ and $\delta' = y - \sqrt{-d}$, so $\delta\delta' = x^3$.

First we show that $(\delta)$ and $(\delta')$ are coprime. A prime $\mathfrak{p}$ that divides both contains $x$ and $\delta - \delta' = 2\sqrt{-d}$. So the prime number $p$ in $\mathfrak{p}$ divides $x$, and it divides $\operatorname{N}(2\sqrt{-d}) = 4d$. Let $p = 2$. Then $8 \mid x^3$, so $y^2 \equiv -d \pmod 4$. But $-5 \equiv 3$ and $-26 \equiv 2 \pmod 4$ are not squares. Let $p$ be odd. Then $p = 5$ or $p = 13$, and $p$ divides $y^2 = x^3 - d$, so $p^2$ divides $x^3 - y^2 = d$. This is false.

By @prop:idfn-product-power, $(\delta) = \mathfrak{a}^3$ for an ideal $\mathfrak{a}$ of $R$. Its norm satisfies $(\operatorname{N}\mathfrak{a})^3 = \operatorname{N}(\delta) = x^3$, so $\operatorname{N}\mathfrak{a} = x$. The class of $\mathfrak{a}$ satisfies $[\mathfrak{a}]^3 = 1$.

Assume that $\mathfrak{a} = (\varepsilon)$ is principal. Then $\delta = \pm\varepsilon^3$, because $\pm 1$ are the only units of $R$ (@ex:nfld-quadratic-units). Since $-1 = (-1)^3$, we can choose $\varepsilon = a + b\sqrt{-d}$ with $\delta = \varepsilon^3$. The coefficients of $\sqrt{-d}$ give
$$ b\,(3a^2 - db^2) = 1 , $$ {#eq:idfn-coefficient}
so $b = \pm 1$ and $3a^2 = d \pm 1$ with the same sign.

1. For $d = 5$ the class group has order $2$ (A7, @prop:dede-class-z-sqrt-5). By @lem:idfn-power-principal, $\mathfrak{a}$ is principal. But $3a^2 = 6$ and $3a^2 = 4$ have no integer solution. So there is no solution $(x, y)$.
2. For $d = 26$ the class of $\mathfrak{a}$ is $1$, $[\mathfrak{q}]$ or $[\mathfrak{q}']$ by @prop:idfn-class-26. If $\mathfrak{a}$ is principal, then $3a^2 = 27$ with $b = 1$, or $3a^2 = 25$, which is impossible. So $a = \pm 3$, $x = a^2 + 26 = 35$ and $y = a^3 - 78a = \mp 207$. Conversely, both pairs solve the equation, and $\mathfrak{a}$ is the principal ideal $(\pm 3 + \sqrt{-26})$. The last statement is $\mathfrak{q}^3 = (1 + \sqrt{-26})$ and its conjugate, up to the unit $-1$.
:::

The solution $(3, 1)$ was missing because its ideal $\mathfrak{q}$ is in another class. There is no such class for $-5$, since a group of order $2$ has no element of order $3$.

## Where the method stops

Are there more solutions with $\mathfrak{a} \sim \mathfrak{q}$ or $\mathfrak{a} \sim \mathfrak{q}'$? The conjugation changes $y$ into $-y$ and exchanges the two classes. So let $\mathfrak{a} \sim \mathfrak{q}$. By @lem:idfn-conjugate, $\mathfrak{a}\mathfrak{q}'$ is principal, with a generator $\gamma$. The number $\gamma$ is in $\mathfrak{q}' = \mathbb{Z}3 + \mathbb{Z}\beta'$, so $\gamma = 3s + t\beta'$ with integers $s, t$. From
$$ (\gamma)^3 = \mathfrak{a}^3\mathfrak{q}'^3 = (y + \sqrt{-26})(\beta') $$
we get $\gamma^3 = (y + \sqrt{-26})\beta'$, after a change of the sign of $\gamma$ if necessary. We expand $\gamma^3$ and divide by $\beta'$:
$$ \frac{\gamma^3}{\beta'} = (s^3 + 27s^2t + 9st^2 - 25t^3) + (s^3 - 9st^2 - 2t^3)\sqrt{-26} . $$
So the solutions in this class correspond to the integer solutions of
$$ s^3 - 9st^2 - 2t^3 = 1 , $$ {#eq:idfn-thue}
with $x = \operatorname{N}(\gamma)/3 = 3s^2 + 2st + 9t^2$. The pair $(s, t) = (1, 0)$ gives $(x, y) = (3, 1)$.

@eq:idfn-thue is an equation in a cubic field. The polynomial $x^3 - 9x - 2$ has no root among the divisors $\pm 1, \pm 2$ of its constant term, so it is irreducible. Let $\theta$ be a root, as in @eq:idfn-theta. The product of $s - t\sigma(\theta)$ over the three embeddings $\sigma$ of $\mathbb{Q}(\theta)$ is $s^3 - 9st^2 - 2t^3$. So @eq:idfn-thue asks for the units of norm $1$ of the form $s - t\theta$. Chapter 7 describes all units of such a field, but there are infinitely many, and to find those with no term $\theta^2$ needs methods beyond this book.

::: remark rem:idfn-all-solutions (The full answer)
The equation $y^2 + 26 = x^3$ has no integer solutions other than $(3, \pm 1)$ and $(35, \pm 207)$. We state this without proof. Gebel, Pethő and Zimmer found all integer solutions of $y^2 = x^3 + k$ for every $k$ with $0 < \lvert k \rvert \leq 10000$, with the theory of elliptic curves [@gebelpethozimmer1998].
:::

This closes the question of Chapter 1. Its first proof found the squares whose ideal has a generator, and the class group accounts for the other one. In @exr:idfn-minus-13 the same proof solves $y^2 + 13 = x^3$ completely, because the class group has order $2$. Chapter 6 treats all equations $y^2 + d = x^3$ of this kind at once.

::: check chk:idfn-equations
1. Where does the proof of @prop:idfn-two-equations use that $y^2 + d$ is a cube and not a square?
2. Why does the coprime step fail for $d = 7$? The equation $y^2 + 7 = x^3$ has the solution $(2, 1)$.
3. Let $(x, y) = (35, 207)$. Find $\varepsilon$ with $\varepsilon^3 = 207 + \sqrt{-26}$ and check its norm.
:::
