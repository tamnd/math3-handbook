---
title: Imaginary fields with division
---

In $\mathbb{Z}[i]$ one divides with remainder, and unique factorization follows. For which quadratic fields does the same method work? In an imaginary field the integers are a lattice in the plane, and the question becomes a question on discs.

## Units

For $d < 0$ the units are few. A unit has norm $1$, so it lies on the unit circle. The integers on the unit circle are the numbers $(x + y\sqrt d)/2$ with $x^2 + \lvert d \rvert y^2 = 4$. This equation has $6$ solutions for $d = -3$ and $4$ solutions for $d = -4$. For every other $d < 0$ we have $\lvert d \rvert > 4$, so $y = 0$, and the units are $1$ and $-1$. All these units are the roots of unity of @ex:nfld-quadratic-units. Real fields have infinitely many units (@sec:qfld-real).

## Division for the norm

::: definition def:qfld-norm-euclidean (Norm-Euclidean field)
A quadratic field $K$ is a **norm-Euclidean field** if for all $\alpha, \beta \in \mathcal{O}_K$ with $\beta \neq 0$ there are $\kappa, \rho \in \mathcal{O}_K$ with $\alpha = \kappa\beta + \rho$ and $\lvert \operatorname{N}(\rho) \rvert < \lvert \operatorname{N}(\beta) \rvert$.
:::

::: lean def:qfld-norm-euclidean
:::

Divide by $\beta$. The condition says that every $\xi \in K$ has an integer $\kappa$ with $\lvert \operatorname{N}(\xi - \kappa) \rvert < 1$. In a norm-Euclidean field every ideal is principal, since a nonzero element of least $\lvert \operatorname{N} \rvert$ in the ideal divides the other elements.

Let $d < 0$. Then $\operatorname{N}(\xi - \kappa) = \lvert \xi - \kappa \rvert^2$ is the square of a distance in the plane. So $K$ is norm-Euclidean exactly when the open unit discs around the integers cover all points of $K$. @fig:qfld-euclidean shows a field for which they do and one for which they do not.

::: figure fig:qfld-euclidean {fig=t2-qfld-euclidean width=0.95}
The integers of $\mathbb{Q}(\sqrt{-11})$ on the left and of $\mathbb{Q}(\sqrt{-15})$ on the right, with the unit discs around them. On the left the discs cover the plane. On the right small gaps remain, and the marked point of the field lies in one of them.
:::

::: theorem thm:qfld-norm-euclidean (Norm-Euclidean imaginary fields) {lean="none: the five norm-Euclidean imaginary quadratic fields need a covering argument for each of them and a counterexample for every other field, which Mathlib does not have"}
An imaginary quadratic field is norm-Euclidean exactly when its discriminant is $-3$, $-4$, $-7$, $-8$ or $-11$.
:::

::: proof
The integers lie on horizontal rows. On each row they have distance $1$. For $d = 4m$ the rows have distance $\sqrt{\lvert m \rvert}$ and stand exactly above each other. For odd $d$ the rows have distance $\sqrt{\lvert d \rvert}/2$, and each row is shifted by $1/2$ against the next one.

*Fields on the list.* Let $\xi \in K$. The nearest row has at most half the distance of two rows from $\xi$, and on this row there is an integer $\kappa$ with horizontal distance at most $1/2$. So $\lvert \xi - \kappa \rvert^2 \leq \frac14 + \frac{\lvert d \rvert}{16}$. This holds for odd $d$ and for $d = 4m$. It is less than $1$ for $\lvert d \rvert < 12$, and this covers $-3, -4, -7, -8, -11$.

*Even discriminants not on the list.* Let $d = 4m$. Since $m \equiv 2, 3 \pmod 4$ and $m \neq -1, -2$, we have $m \leq -5$. The center $\xi = (1 + \sqrt m)/2$ of a rectangle has the distances $\geq \frac12$ and $\geq \frac12\sqrt{\lvert m \rvert}$ from all columns and rows. So $\operatorname{N}(\xi - \kappa) \geq (1 + \lvert m \rvert)/4 \geq 3/2$ for all integers $\kappa$.

*Odd discriminants not on the list.* Let $D = \lvert d \rvert$. The fundamental discriminants between $-12$ and $0$ that are odd are $-3, -7, -11$, so $D \geq 15$. Take the point
$$ \xi = \frac12 + \frac{D - 1}{4D}\sqrt d , \qquad \operatorname{Im}\xi = \frac{D - 1}{4\sqrt D} . $$ {#eq:qfld-center}
It has the same distance $R$ from $0$, from $1$ and from $(1 + \sqrt d)/2$, because
$$ R^2 = \frac14 + \frac{(D - 1)^2}{16D} = \frac{(D + 1)^2}{16D} = \Bigl(\frac{\sqrt D}{2} - \frac{D - 1}{4\sqrt D}\Bigr)^2 . $$
All integers on the row of $0$ have horizontal distance at least $\frac12$ from $\xi$, so their distance is at least $R$. All other rows have vertical distance at least $\frac{\sqrt D}{2} - \operatorname{Im}\xi = R$ from $\xi$, or a larger one below. So every integer has distance at least $R$ from $\xi$. Now $R \geq 1$ means $D + 1 \geq 4\sqrt D$, or $\sqrt D \geq 2 + \sqrt 3$, and this holds for $D \geq 14$. So $\operatorname{N}(\xi - \kappa) \geq 1$ for every $\kappa$.
:::

For $d = -15$ we get $R^2 = 256/240 = 16/15$. The discs miss the point $\frac12 + \frac{7}{30}\sqrt{-15}$ by a small distance (@fig:qfld-euclidean).

## Principal ideals without division

The theorem speaks only about the norm. Could another function measure the remainders? For $d = -19$ the answer is no. We will see in @ex:qfld-class-numbers that this field has only principal ideals. But @exr:ufd-motzkin shows, after Motzkin [@motzkin1949], that its ring has no Euclidean function of any kind.

In real fields the norm of $\xi - \kappa$ can be small while $\xi$ and $\kappa$ are far apart, so more fields have division. There are exactly $16$ norm-Euclidean real quadratic fields, and we state the list in @exr:qfld-real-euclidean. The field $\mathbb{Q}(\sqrt{14})$ is not one of them, but Harper proved that $\mathbb{Z}[\sqrt{14}]$ has another Euclidean function [@harper2004].

::: check chk:qfld-norm-euclidean
1. In $\mathbb{Q}(\sqrt{-7})$ divide $5$ by $1 + \sqrt{-7}$ with a remainder of norm less than $8$.
2. Find a point of $\mathbb{Q}(\sqrt{-5})$ that has norm distance at least $1$ from all integers. What does @thm:qfld-norm-euclidean say for $d = -20$?
3. For $\mathbb{Z}[\sqrt{-3}]$, which is smaller than $\mathcal{O}_K$, find a point of $K$ with norm distance exactly $1$ from the nearest elements. Why does the theorem not contradict this?
:::
