---
title: One circle over three rings
---

## Solutions modulo m

Let $C = \operatorname{Spec}\mathbb{Z}[x, y]/(x^2 + y^2 - 1)$. For a ring $A$ the set $C(A)$ of the $A$-valued points is the set of the solutions in $A$ (@ex:schm-solutions). So $C(\mathbb{R})$ is the unit circle, and $C(\mathbb{Z}/m)$ is a finite set. A program counts its elements.

| $m$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ | $13$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| solutions modulo $m$ | $2$ | $4$ | $8$ | $4$ | $8$ | $8$ | $16$ | $12$ | $8$ | $12$ | $32$ | $12$ |

For an odd prime $p$ the number is $p - 1$ or $p + 1$. To see this, take the lines through the point $(-1, 0)$. The line $y = t(x + 1)$ meets the circle in one more point, with
$$ x = \frac{1 - t^2}{1 + t^2} , \qquad y = \frac{2t}{1 + t^2} , $$ {#eq:fpr-circle-lines}
if $1 + t^2 \ne 0$. For $t = 0$ this is $(1, 0)$. If $1 + t^2 = 0$, there is no second point. Each solution with $x \ne -1$ lies on exactly one of these lines. For $x = -1$ we have $y = 0$. So the number of solutions is $p + 1$ minus the number of $t \in \mathbb{F}_p$ with $t^2 = -1$. This number is $2$ for $p \equiv 1$ modulo $4$ and $0$ for $p \equiv 3$ modulo $4$.

## One scheme, many curves

For a ring $A$ let $C_A = \operatorname{Spec} A[x, y]/(x^2 + y^2 - 1)$. The ring of $C_A$ is the tensor product of $A$ with the ring of $C$ over $\mathbb{Z}$. What can we say about the scheme $C_A$ without the equation? By @thm:tnsm-algebra a homomorphism from this tensor product to a ring $B$ is a pair of homomorphisms, one from each factor. So a $B$-valued point of $C_A$ is a pair: a $B$-valued point of $C$, and a morphism $\operatorname{Spec} B \to \operatorname{Spec} A$. This property describes $C_A$ up to isomorphism. It uses the schemes $C$, $\operatorname{Spec} A$ and $\operatorname{Spec}\mathbb{Z}$ only, and it makes sense for schemes that are not affine. In the next section it becomes the definition.

The three rings $A = \mathbb{R}$, $\mathbb{F}_7$ and $\mathbb{F}_2$ show three kinds of behaviour.

::: example ex:fpr-three-circles (The circle over three fields)
1. *Over $\mathbb{R}$.* The scheme $C_{\mathbb{R}}$ has the points of the circle, with the residue field $\mathbb{R}$. It also has closed points with the residue field $\mathbb{C}$. One of them is $(x - 2, y^2 + 3)$, which belongs to the pair of solutions $(2, \pm i\sqrt{3})$. And it has a generic point.
2. *Over $\mathbb{F}_7$.* The scheme $C_{\mathbb{F}_7}$ has $8$ points with the residue field $\mathbb{F}_7$. The other closed points have larger residue fields.
3. *Over $\mathbb{F}_2$.* Modulo $2$ we have
$$ x^2 + y^2 - 1 = (x + y + 1)^2 . $$ {#eq:fpr-circle-two}
So $C_{\mathbb{F}_2}$ has the points of the line $x + y + 1 = 0$. The function $x + y + 1$ is not $0$, but its square is $0$. The curve is a line that is thickened everywhere, as in @ex:aff-embedded.
:::

## A point of a fibre and a solution modulo m

The ring $\mathbb{Z}/4$ is not a field. So the $8$ solutions modulo $4$ are not $8$ points of a scheme over a field. They are $8$ morphisms $\operatorname{Spec}\mathbb{Z}/4 \to C$. The scheme $\operatorname{Spec}\mathbb{Z}/4$ has one point, and it goes to a point over $2$ with the residue field $\mathbb{F}_2$. There are only two such points: $(1, 0)$ and $(0, 1)$. Each of them is the image of $4$ morphisms. For $(1, 0)$ they are the solutions with $x$ odd and $y$ even, because $x^2 = 1$ and $y^2 = 0$ in $\mathbb{Z}/4$ for all such $x$ and $y$.

::: pitfall pit:fpr-solutions-points (Solutions modulo m are not points over m)
The fibres of $C \to \operatorname{Spec}\mathbb{Z}$ belong to the prime numbers and to $(0)$. For a prime $p$ the solutions modulo $p$ are the points of the fibre over $p$ with the residue field $\mathbb{F}_p$. For $m = 4$ or $m = 6$ there is no fibre over $m$. There is only the set $C(\mathbb{Z}/m)$ of points with values in a ring.
:::

For odd $p$ each solution modulo $p$ comes from exactly $p$ solutions modulo $p^2$. The table shows this for $p = 3$, with $12 = 3 \cdot 4$. For $p = 2$ we found $8 = 4 \cdot 2$ instead of $2 \cdot 2$. The nilpotent function in @eq:fpr-circle-two is a sign of this difference. Chapter 10 explains it with smooth morphisms.

::: check chk:fpr-opening
1. List the solutions of $x^2 + y^2 = 1$ modulo $5$ and modulo $3$. How do you get the $4 \cdot 4$ solutions modulo $15$?
2. Which solutions modulo $8$ go to the point $(1, 0)$ of the fibre over $2$?
3. How many solutions are there modulo $17$ and modulo $19$?
4. Write a morphism $\operatorname{Spec}\mathbb{Z} \to C$ as a pair of integers. How many are there? How many morphisms $\operatorname{Spec}\mathbb{Q} \to C$ are there?
:::
