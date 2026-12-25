---
title: Forms over the integers
---

The theorem of Hasse and Minkowski is on forms over a field. What remains true for whole numbers? Now "at each place" means over $\mathbb{R}$ and over the rings $\mathbb{Z}_p$. Two integral forms are equivalent over a ring $R$ if an invertible matrix with entries in $R$ takes one to the other. For binary forms T2 has the smallest examples.

::: proposition prop:lhmk-genus-example (Equivalent at each place, not over the integers) {lean="none: the proof needs the local equivalence of forms over the p-adic integers, which this library has not stated yet"}
The forms
$$ f = x^2 + xy + 6y^2 \quad \text{and} \quad g = 2x^2 + xy + 3y^2 $$
are equivalent over $\mathbb{R}$ and over $\mathbb{Z}_p$ for each prime $p$. They are equivalent over $\mathbb{Q}$. They are not equivalent over $\mathbb{Z}$.
:::

::: proof
Both forms have the discriminant $b^2 - 4ac = 1 - 24 = -23$ in the sense of T2. It is $-4$ times the determinant.

*Over $\mathbb{Z}$.* The form $f$ takes the value $1$. We have $8g = (4x + y)^2 + 23y^2$. If $g(x, y) = 1$, then $y = 0$ and $16x^2 = 8$, which is not possible. So $g$ does not take the value $1$, and the forms are not equivalent.

*Over $\mathbb{R}$.* Both forms are positive definite.

*Over $\mathbb{Z}_p$.* We have $g(2, -1) = 8 - 2 + 3 = 9$ and $g(1, -1) = 2 - 1 + 3 = 4$. For $p \neq 3$ let $e = (2, -1)$ and $u = 3$. For $p = 3$ let $e = (1, -1)$ and $u = 2$. In both cases $g(e) = u^2$ with a unit $u$ of $\mathbb{Z}_p$. As $e$ is primitive, there is a basis $(e, e')$ of $\mathbb{Z}_p^2$ with determinant $1$. The basis $(u^{-1}e, ue')$ has determinant $1$ too. In this basis $g$ has the form
$$ X^2 + \beta XY + \gamma Y^2 , \qquad \beta^2 - 4\gamma = -23 , \qquad \beta, \gamma \in \mathbb{Z}_p . $$
Now $\beta - 1$ is in $2\mathbb{Z}_p$: for odd $p$ this is no condition, and for $p = 2$ the number $\beta^2 = 4\gamma - 23$ is odd. We replace $X$ by $X - \frac{\beta - 1}2Y$. The new middle coefficient is $1$. The discriminant is still $-23$, so the last coefficient is $6$. This is $f$.

*Over $\mathbb{Q}$.* This follows from @thm:lhmk-equivalence. Directly, $g\left(\frac12, -\frac12\right) = 1$. So $g$ represents $1$ over $\mathbb{Q}$, and the argument with $u = 1$ and a rational basis works.
:::

So a form over $\mathbb{Z}$ has two kinds of company. Its class consists of the forms that are equivalent to it over $\mathbb{Z}$. Its [[genus-of-forms|genus]] consists of the forms that are equivalent to it over $\mathbb{R}$ and over each $\mathbb{Z}_p$. In T2 we defined the genus of a binary form with characters (@def:qfld-genus). For a fundamental discriminant this is the same: the characters say which units a form represents over $\mathbb{Z}_p$ for the primes $p \mid d$. By @thm:qfld-genus there are $2^{t - 1}$ genera when $t$ primes divide $d$. For $d = -23$ there is one genus. T2 allows only changes of variables with determinant $1$, and then the genus has three classes, of $f$, of $g$ and of $2x^2 - xy + 3y^2$. The change $y \mapsto -y$ carries $g$ to the last form. So with our definition there are two classes, of $f$ and of $g$.

::: example ex:lhmk-genus-values (What the genus knows about values)
Let $p \neq 23$ be an odd prime with $\left(\frac p{23}\right) = 1$. Then $p$ is a value of $f$ or of $g$ by @cor:qfld-genus-primes. No congruence says which one. The first such primes are
$$ 3, 13, 29, 31, 41, 47, 59, 71, 73, 101 , $$
and among them only $59 = f(5, 2)$ and $101 = f(1, 4)$ are values of $f$. The class field theory of T6 gives the reason: $f$ takes the value $p$ exactly if $x^3 - x - 1$ has three roots modulo $p$.
:::

Over $\mathbb{Q}$ the two forms are the same, and each such prime is a value of $f$ over $\mathbb{Q}$. The denominators cannot always be removed. In @lem:lhmk-davenport-cassels the condition on near points makes this possible, and $f$ does not satisfy it.

What does the theorem say about whole numbers? Three facts are worth remembering.

- A zero over $\mathbb{Q}$ is a zero over $\mathbb{Z}$, after multiplication by a common denominator. So for the question of zeros there is no difference.
- If $Q$ represents $a$ over $\mathbb{R}$ and over each $\mathbb{Z}_p$, then some form in the genus of $Q$ represents $a$ over $\mathbb{Z}$. We state this without proof. If the genus has one class, then $Q$ itself does. This is so for $x^2 + y^2 + z^2$.
- A genus has only finitely many classes. For indefinite forms of rank at least $3$ it often has one class. For definite forms the number of classes grows with the discriminant and with the rank.

::: pitfall pit:lhmk-genus (Three kinds of equivalence)
Equivalent over $\mathbb{Z}$ implies equivalent over all $\mathbb{Z}_p$ and $\mathbb{R}$, and this implies equivalent over $\mathbb{Q}$. Neither implication can be reversed. The forms $f$ and $g$ show this for the first implication. For the second take $x^2 + y^2$ and $x^2 + 4y^2$. They are equivalent over $\mathbb{Q}$, but over $\mathbb{Z}_2$ the first form has the matrix with determinant $1$ and the second with determinant $4$.
:::

::: check chk:lhmk-integral
1. Show that $x^2 + 5y^2$ and $2x^2 + 2xy + 3y^2$ have the same discriminant. Are they equivalent over $\mathbb{Q}$?
2. Find a rational vector on which $x^2 + xy + 6y^2$ takes the value $3$.
3. Is $x^2 + xy + 6y^2 = 2$ solvable in $\mathbb{Z}_2$? In $\mathbb{Z}$?
:::
