---
title: Exercises
---

As always in this book, $k$ is an algebraically closed field of any characteristic, unless the exercise says otherwise.

::: exercise exr:grsm-two-lines {level=1}
Find the Plücker coordinates of the line $x_0 = x_1 = 0$ and of the line $x_0 = 0$, $x_1 + x_2 + x_3 = 0$ in $\mathbb{P}^3$. Decide with the form $B$ whether the two lines meet.
:::

::: exercise exr:grsm-dimension {level=1}
What are the dimension of $\mathrm{Gr}(3, 7)$ and the number of its Plücker coordinates? For which other $r$ has $\mathrm{Gr}(r, 7)$ the same dimension?
:::

::: exercise exr:grsm-point-plane {level=1}
Let $a = [1 : 0 : 2 : 0]$. Find three linear equations in the $p_{ij}$ for the plane $\Pi_a$ in $\mathbb{P}^5$, and check that $Q$ is $0$ on it. Which subset of $\Pi_a$ belongs to the lines through $a$ in the plane $x_1 = 0$?
:::

::: exercise exr:grsm-f5 {level=1}
Compute the number of the lines of $\mathbb{P}^3$ over $\mathbb{F}_5$ with the Schubert cells. Compute it again by a count of the pairs of a point and a line through it.
:::

::: exercise exr:grsm-dual {level=2}
Let $0 < r < n$. For $W \in \mathrm{Gr}(r, n)$ let $W^\perp$ be the space of the vectors $y \in k^n$ with $\sum_j x_jy_j = 0$ for all $x \in W$. Show that $W \mapsto W^\perp$ is an isomorphism of varieties $\mathrm{Gr}(r, n) \to \mathrm{Gr}(n - r, n)$. What does it do with the planes $\Pi_a$ and $\Pi_h$ for $r = 2$ and $n = 4$?
:::

::: exercise exr:grsm-cone {level=2}
Let $L$ be a line in $\mathbb{P}^3$ with the Plücker coordinates $p$, and let $Y \subset \mathrm{Gr}(2, 4)$ be the set of the lines that meet $L$ or are equal to $L$. Show that $Y$ is irreducible of dimension $3$, and that the point $p$ is its only singular point.
:::

::: exercise exr:grsm-incidence {level=2}
Prove part 2 of @prop:grsm-incidence.
:::

::: exercise exr:grsm-quadric-line {level=2}
Let $F \ne 0$ be a form of degree $2$ in $x_0, \dots, x_3$. Prove without a count of dimensions that $V(F) \subset \mathbb{P}^3$ contains a line. Start with one point $[p]$ of $V(F)$, and use $\beta(x, y) = F(x + y) - F(x) - F(y)$.
:::

::: exercise exr:grsm-full-flags {level=2}
Let $n \ge 2$, and let $\mathrm{Fl}_n = \mathrm{Fl}(1, 2, \dots, n - 1; n)$ be the variety of the full flags in $k^n$.

1. Show that $\mathrm{Fl}_n$ is irreducible of dimension $n(n - 1)/2$.
2. Show that $\mathbb{F}_q^n$ has $\prod_{j = 1}^n (q^j - 1)/(q - 1)$ full flags.
:::

::: exercise exr:grsm-ideal {level=3}
1. Show that the form $Q$ is irreducible in $R = k[p_{01}, p_{02}, p_{03}, p_{12}, p_{13}, p_{23}]$, and that $I(\mathrm{Gr}(2, 4)) = (Q)$.
2. Let $u_0, \dots, u_3, v_0, \dots, v_3$ be variables, and let $\varphi : R \to k[u_0, \dots, v_3]$ be the homomorphism with $\varphi(p_{ij}) = u_iv_j - u_jv_i$. Show that $\ker \varphi = (Q)$. So every polynomial relation between the six minors follows from the Plücker relation.
3. Find the dimension of the space of the forms of degree $d$ in $R$ modulo those that are $0$ on $\mathrm{Gr}(2, 4)$.
:::

::: exercise exr:grsm-quadric-conics {level=3}
Let $X = V(F) \subset \mathbb{P}^3$ with a smooth form $F$ of degree $2$.

1. Show that in suitable coordinates $(u, v)$ the equation of $X$ is $u_0v_1 = u_1v_0$. The characteristic may be $2$.
2. Show that $\mathcal{L}(X)$ is the union of two disjoint conics, each in its own plane of $\mathbb{P}^5$.
:::

::: exercise exr:grsm-chow {level=3}
Let $C \subset \mathbb{P}^3$ be an irreducible closed curve, and let $Z \subset \mathrm{Gr}(2, 4)$ be the set of the lines that meet $C$. Let $R$ be the ring of @exr:grsm-ideal.

1. Show that $Z$ is the set of the zeros on $\mathrm{Gr}(2, 4)$ of one form $G \in R$, and that every form in $R$ that is $0$ on $Z$ is a multiple of $G$ modulo $Q$.
2. Let $e$ be the degree of $G$. Show that all planes $h$ in a nonempty open set of planes meet $C$ in exactly $e$ points. For this, compare $G$ on a general pencil $(a, h)$ with the points of $C \cap h$.
:::

::: exercise exr:grsm-f2-cubic {level=3}
Find a form $F$ of degree $3$ in four variables over $\mathbb{F}_2$ such that $V(F)$ is a smooth surface over the algebraic closure, but contains no line that is spanned by two points over $\mathbb{F}_2$. Start with a form of degree $3$ in $x, y, z$ that has no zero in $\mathbb{P}^2(\mathbb{F}_2)$.
:::

::: exercise exr:grsm-closure {level=3}
Prove part 2 of @prop:grsm-closure: in $\mathrm{Gr}(2, 4)$ the closure $X_I$ of the cell $C_I$ is the union of the cells $C_J$ with $J \ge I$.
:::

::: exercise exr:grsm-catalan {level=4 source=kleimanlaksov1972}
Let $\operatorname{char} k = 0$ and $n \ge 2$. For $n - 1 \ge a \ge b \ge 0$ let $\sigma_{a, b}$ be the class of the lines $L$ in $\mathbb{P}^n$ that meet $A$ and lie in $B$. Here $A \subset B$ are linear subspaces of $\mathbb{P}^n$ with $\dim A = n - 1 - a$ and $\dim B = n - b$. Use @thm:grsm-schubert.

1. Show that these are the classes of all Schubert varieties of $\mathrm{Gr}(2, n + 1)$, and that the codimension is $a + b$.
2. Prove the rule $\sigma_{1, 0} \, \sigma_{a, b} = \sigma_{a + 1, b} + \sigma_{a, b + 1}$, where a symbol is $0$ if its indices do not satisfy $n - 1 \ge a \ge b \ge 0$.
3. Show that the number of the lines that meet $2(n - 1)$ general linear subspaces of codimension $2$ in $\mathbb{P}^n$ is the Catalan number $\frac{1}{n} \binom{2n - 2}{n - 1}$. What are the numbers for $n = 3$ and $n = 4$?
:::

::: exercise exr:grsm-quintic {level=4 source=eisenbudharris2016}
Let $\operatorname{char} k = 0$, $n \ge 3$ and $d = 2n - 3$. In the ring of @thm:grsm-schubert for $\mathrm{Gr}(2, n + 1)$, write $s = \sigma_{1, 0}$ and $p = \sigma_{1, 1}$ as in @exr:grsm-catalan. We take the following from the theory without proof. The number of the lines in a general hypersurface of degree $d$ in $\mathbb{P}^n$ is the coefficient of the class of a point in
$$ \prod_{i = 0}^d \big( (d - i)\alpha + i\beta \big) , $$
where this symmetric polynomial in $\alpha$ and $\beta$ is written as a polynomial in $s = \alpha + \beta$ and $p = \alpha\beta$.

1. Show that the product has as many factors as $\mathrm{Gr}(2, n + 1)$ has dimensions.
2. Show that multiplication by $p$ means "lies in a hyperplane": the coefficient of the class of a point in $p \cdot f(s, p)$ for $\mathbb{P}^n$ is the coefficient of the class of a point in $f(s, p)$ for $\mathbb{P}^{n - 1}$, if $f$ has the right degree.
3. Find the number of the lines in a general cubic surface in $\mathbb{P}^3$.
4. Find the number of the lines in a general hypersurface of degree $5$ in $\mathbb{P}^4$.
:::

::: exercise exr:grsm-random {level=2 compute=true}
1. Choose four random lines of $\mathbb{P}^3$ over $\mathbb{F}_p$ many times, for $p = 2, 3, 11, 101$. Use @alg:grsm-transversals to find the shares of the cases with no, one, two and infinitely many common transversals. "Infinitely many" is meant over an algebraic closure of $\mathbb{F}_p$.
2. Now take the four lines @eq:grsm-model, where the matrix $A$ runs through all $p^4$ matrices over $\mathbb{F}_p$. Find the exact number of each case by hand, and check the numbers with the program for small $p$.
:::

::: exercise exr:grsm-lean {level=1 lean=true}
The map that sends a pair $(u, v)$ of vectors in $K^4$ to its six minors has its image in the Klein quadric, over every commutative ring $K$. Prove this in Lean. The minors are written with a function `m`.

```lean
import Mathlib.Tactic.Ring

example {K : Type*} [CommRing K] (u v : Fin 4 → K) :
    let m := fun i j => u i * v j - u j * v i
    m 0 1 * m 2 3 - m 0 2 * m 1 3 + m 0 3 * m 1 2 = 0 := by
  sorry
```
:::

## Talk about it

- Explain to a friend why four lines in space usually have two common transversals, although a real picture may show none.
- Discuss with your group: which questions about points and lines in space become easier on the Klein quadric, and which become harder?
- Teach the main idea in your own words: how can one cubic surface with three lines prove something about all cubic surfaces?
- Project: take a problem such as "how many lines meet four given lines" for planes in $\mathbb{P}^4$ or lines in $\mathbb{P}^4$. Write a program that solves it over a small field, and compare its results with the Schubert calculus.
