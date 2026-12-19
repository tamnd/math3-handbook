---
title: Integer points and Mazur's theorem
---

The Nagell-Lutz theorem says that torsion points are integral. The converse fails, and this section starts with a curve where it fails eight times over. It then states the two finiteness theorems that frame the subject: Siegel's for integer points and Mazur's for torsion.

## Integer points of infinite order

The search of @alg:dio-search, run on $y^2 = x^3 + 17$ for $-2 \leq x \leq 10^6$, finds the integer points with
$$ x = -2, \ -1, \ 2, \ 4, \ 8, \ 43, \ 52, \ 5234 , $$
and $y = \pm 3, \pm 4, \pm 5, \pm 9, \pm 23, \pm 282, \pm 375, \pm 378661$. They are drawn in @fig:tors-integer-points. By @ex:tors-x3-plus-17 the torsion of this curve is trivial. So all sixteen points have infinite order. Integrality is necessary for finite order, but it is far from sufficient.

::: figure fig:tors-integer-points {fig=t4-tors-integer-points width=0.9}
The integer points of $y^2 = x^3 + 17$. Left: the ten points with $x \leq 8$. Right: a wider window with the points at $x = 43$ and $x = 52$. The pair at $x = 5234$, with $y = \pm 378661$, lies far outside both windows.
:::

Why does the list stop? The multiples of a point of infinite order have growing denominators, as @fig:tors-filtration shows for $y^2 = x^3 - 2$. Integer points are rare among them, and a theorem of Siegel says that only finitely many points are integral.

::: theorem thm:tors-siegel (Siegel's theorem, stated)
Let $E$ be given by a Weierstrass equation with integer coefficients and $\Delta \neq 0$. Then $E$ has only finitely many points $(x, y)$ with $x, y \in \mathbb{Z}$.
:::

Siegel proved it in 1929 for every affine curve of genus at least 1 [@siegel1929]. We do not give the proof, which rests on Diophantine approximation [@silverman2009, Section IX.3]. It gives no bound on the size of the points, so it does not tell us when a search may stop.

## Mazur's theorem

Torsion groups are much more constrained than integer points. Over all curves, only fifteen groups occur.

::: theorem thm:tors-mazur (Mazur, stated)
Let $E$ be an elliptic curve over $\mathbb{Q}$. Then $E(\mathbb{Q})_{\mathrm{tors}}$ is isomorphic to one of the following fifteen groups:
$$ \mathbb{Z}/N\mathbb{Z} \ \ (1 \leq N \leq 10 \text{ or } N = 12) , \qquad \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2N\mathbb{Z} \ \ (1 \leq N \leq 4) . $$
Each of the fifteen groups occurs.
:::

This is **Mazur's torsion theorem** [@mazur1977]. We do not prove it. The proof shows that certain modular curves, whose points stand for curves with a point of given order, have no rational points beyond a few special ones. It uses methods far beyond this book [@silverman2009, Section VIII.7]. In particular no curve over $\mathbb{Q}$ has a rational point of order 11 or of order at least 13. The torsion has at most 16 points (@fig:tors-mazur).

::: figure fig:tors-mazur {fig=t4-tors-mazur width=0.85}
The fifteen groups of @thm:tors-mazur, by order. The cyclic groups have orders 1 to 10 and 12, with a gap at 11. The four groups $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2N\mathbb{Z}$ have orders 4, 8, 12 and 16.
:::

That each group occurs follows from the families of curves in Kubert's table [@kubert1976], built on the normal form below. The hard half of the theorem is that nothing else occurs.

## The Tate normal form

Most of the fifteen groups need long Weierstrass equations. A point of order at least 4 can be moved into a standard position, which turns "$P$ has order $N$" into one polynomial equation.

::: proposition prop:tors-tate-normal-form (Tate normal form)
Let $K$ be a field, $E$ an elliptic curve over $K$, and $P \in E(K)$ with $2P \neq O$ and $3P \neq O$. Then an admissible change of variables over $K$ moves $P$ to $(0, 0)$ and $E$ to
$$ E(b, c) : y^2 + (1 - c)xy - by = x^3 - bx^2 $$ {#eq:tors-tate-normal}
with $b, c \in K$ and $b \neq 0$. On $E(b, c)$, with $P = (0, 0)$,
$$ -P = (0, b) , \quad 2P = (b, bc) , \quad -2P = (b, 0) , \quad 3P = (c, b - c) , \quad -3P = (c, c^2) . $$
So $P$ has order 4 when $c = 0$, order 5 when $b = c$, and order 6 when $b = c + c^2$.
:::

::: proof
Shift $x$ and $y$ so that $P = (0, 0)$, which makes $a_6 = 0$. The tangent at $(0, 0)$ is the linear part $a_3y - a_4x = 0$. If $a_3 = 0$, it is the vertical line $x = 0$, which meets $E$ twice at $P$ and once at $O$. Then $P * P = O$, and $2P = -(P * P) = O$ by @exr:glaw-collinear-sum, against $2P \neq O$. Hence $a_3 \neq 0$. The change $y \mapsto y + (a_4/a_3)x$ makes the tangent $y = 0$, so $a_4 = 0$.

Now the tangent $y = 0$ meets $E$ where $x^3 + a_2x^2 = 0$, so $P * P = (-a_2, 0)$. If $a_2 = 0$, then $P * P = P$, so $P$ is a flex and $3P = O$ (@prop:tors-order-three-flex). So $a_2 \neq 0$. The scaling $x = u^2x'$, $y = u^3y'$ with $u = a_3/a_2$ gives $a_2' = a_2^3/a_3^2 = a_3'$. Put $b = -a_2'$ and $c = 1 - a_1'$, which gives @eq:tors-tate-normal with $b \neq 0$.

On $E(b, c)$ the negative of $(x, y)$ is $(x, -y - (1 - c)x + b)$. The tangent $y = 0$ meets $E$ at $-2P = (b, 0)$, so $2P = (b, bc)$. The line $y = cx$ through $P$ and $2P$ meets $E$ where $x^3 - (b + c)x^2 + bcx = 0$, that is, at $x = 0, b, c$. So $-3P = (c, c^2)$ and $3P = (c, b - c)$. Finally, $4P = O$ means $2P = -2P$, that is, $bc = 0$, so $c = 0$. Next, $5P = O$ means $3P = -2P$, that is, $b = c$. Last, $6P = O$ means $3P = -3P$, that is, $b - c = c^2$.
:::

No step divides by 2 or 3, so the proposition holds in every characteristic. Order 7 asks for $4P = -3P$. One family of solutions is $b = d^3 - d^2$, $c = d^2 - d$ for $d \in K$. Kubert lists it, with families for the other groups of Mazur's list [@kubert1976]. For $d = 2$ this is $y^2 - xy - 4y = x^3 - 4x^2$, drawn in @fig:tors-tate-normal.

::: figure fig:tors-tate-normal {fig=t4-tors-tate-normal width=0.7}
The curve $E(4, 2) : y^2 - xy - 4y = x^3 - 4x^2$ with the multiples of $P = (0, 0)$: $2P = (4, 8)$, $3P = (2, 2)$, $4P = (2, 4)$, $5P = (4, 0)$, $6P = (0, 4)$ and $7P = O$.
:::

## A curve for each group

The table gives one curve for each group of @thm:tors-mazur. The rows for cyclic groups of order at least 4 are Tate normal forms, scaled to integer coefficients for $\mathbb{Z}/8\mathbb{Z}$.

| Group | $[a_1, a_2, a_3, a_4, a_6]$ | $\Delta$ |
| --- | --- | --- |
| $\mathbb{Z}/1\mathbb{Z}$ | $[0, 0, 0, 0, -2]$ | $-1728$ |
| $\mathbb{Z}/2\mathbb{Z}$ | $[0, 0, 0, 0, 8]$ | $-27648$ |
| $\mathbb{Z}/3\mathbb{Z}$ | $[0, 0, 0, 0, 4]$ | $-6912$ |
| $\mathbb{Z}/4\mathbb{Z}$ | $[1, -2, -2, 0, 0]$ | $528$ |
| $\mathbb{Z}/5\mathbb{Z}$ | $[-1, -2, -2, 0, 0]$ | $-608$ |
| $\mathbb{Z}/6\mathbb{Z}$ | $[-1, -6, -6, 0, 0]$ | $32832$ |
| $\mathbb{Z}/7\mathbb{Z}$ | $[-1, -4, -4, 0, 0]$ | $-1664$ |
| $\mathbb{Z}/8\mathbb{Z}$ | $[-1, -12, -24, 0, 0]$ | $352512$ |
| $\mathbb{Z}/9\mathbb{Z}$ | $[-3, -12, -12, 0, 0]$ | $-124416$ |
| $\mathbb{Z}/10\mathbb{Z}$ | $[-5, -24, -24, 0, 0]$ | $2737152$ |
| $\mathbb{Z}/12\mathbb{Z}$ | $[43, -210, -210, 0, 0]$ | $11650189824000$ |
| $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ | $[0, 0, 0, -1, 0]$ | $64$ |
| $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/4\mathbb{Z}$ | $[1, -3, -3, 0, 0]$ | $3969$ |
| $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$ | $[5, -3, -6, 0, 0]$ | $72900$ |
| $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/8\mathbb{Z}$ | $[-7, -90, -270, 0, 0]$ | $51438240000$ |

The first three rows are $y^2 = x^3 - 2$, $x^3 + 8$ and $x^3 + 4$ from earlier sections, with the points $(-2, 0)$ and $(0, 2)$ of orders 2 and 3. The row $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ is $y^2 = x^3 - x$. In the other rows $(0, 0)$ has the largest order in the group.

How is the torsion pinned down in each row? Two bounds meet. From below, the order of $(0, 0)$ is computed by adding it to itself. In the last four rows the 2-division polynomial $4x^3 + b_2x^2 + 2b_4x + b_6$ also has three rational roots, so all of $E[2]$ is rational. From above, for each good prime $p$ the torsion of order prime to $p$ injects into $\tilde{E}(\mathbb{F}_p)$, by the cited version of @thm:tors-reduction-injective. In every row, the gcd of $\#\tilde{E}(\mathbb{F}_p)$ over the odd good primes $p < 30$ equals the order of the group named, and so does the gcd over those with $30 < p < 60$. Each prime $\ell$ is missing from one of the two ranges, so the $\ell$-part of the torsion order divides the order of the group named. The test `TestTateNormalForms` checks the eleven rows with $a_4 = a_6 = 0$ in this way.

::: check chk:tors-mazur
1. Can a curve over $\mathbb{Q}$ have a rational point of order 11? Of order 12?
2. On $E(b, c)$, show that $c = 0$ gives $2P = (b, 0) = -2P$.
3. Why does the integer point $(2, 5)$ of $y^2 = x^3 + 17$ not contradict @thm:tors-nagell-lutz?
:::
