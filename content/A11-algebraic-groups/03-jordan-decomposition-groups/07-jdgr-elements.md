---
title: Closed sets of elements
---

The sets $G_s$ and $G_u$ are unions of conjugacy classes. This section asks which of them are closed, and which conjugacy classes are closed. The unipotent elements always form a closed set. The semisimple elements need not, and in $\mathrm{SL}_2$ the closed classes are exactly the classes of semisimple elements.

## The sets $G_u$ and $G_s$

::: proposition prop:jdgr-closed-sets (The sets of unipotent and of semisimple elements) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Let $G$ be an algebraic group.

1. The set $G_u$ is closed in $G$.
2. Let $n \ge 2$. In $\mathrm{GL}_n$ the set of the semisimple elements is dense, and it is not closed.
3. The map $N \mapsto 1 + N$ is an isomorphism of varieties from the set $\mathcal{N}$ of the nilpotent $n \times n$ matrices onto $(\mathrm{GL}_n)_u$, and $1 + xNx^{-1} = x(1 + N)x^{-1}$ for $x \in \mathrm{GL}_n$. So it maps the orbits of $\mathrm{GL}_n$ in $\mathcal{N}$ onto the unipotent conjugacy classes, and it keeps their dimensions and closures.
:::

::: proof
*Part 1.* Take $G \subseteq \mathrm{GL}_n$ closed (@prop:lnag-embedding). By @thm:jdgr-jordan, part 3, an element $g \in G$ is unipotent exactly when $(g - 1)^n = 0$. The entries of $(g - 1)^n$ are polynomials in the entries of $g$, so $G_u$ is the zero set of $n^2$ polynomials in $G$.

*Part 2.* Let $\chi_g$ be the characteristic polynomial of $g$, and let $D(g)$ be its discriminant. The coefficients of $\chi_g$ are polynomials in the entries of $g$, and the discriminant is a polynomial in these coefficients, so $D$ is a regular function on $\mathrm{GL}_n$. The field $k$ is infinite, so it has $n$ different nonzero elements $\lambda_1, \dots, \lambda_n$, and $D(\operatorname{diag}(\lambda_1, \dots, \lambda_n)) \neq 0$. So $\{D \neq 0\}$ is a nonempty open subset of the irreducible variety $\mathrm{GL}_n$, and it is dense. A matrix with $D(g) \neq 0$ has $n$ different eigenvalues, so it is diagonalizable. Hence the semisimple elements form a dense set. The matrix $1 + E_{12}$ is not semisimple, so this set is not all of $\mathrm{GL}_n$, and therefore it is not closed.

*Part 3.* The map $N \mapsto 1 + N$ is the restriction of a translation of the space of all matrices, with the inverse $g \mapsto g - 1$. A matrix $1 + N$ is unipotent exactly when $N$ is nilpotent. The formula for conjugation is clear. An isomorphism of varieties that carries one action to the other keeps orbits, dimensions and closures.
:::

By part 3, @ex:lnag-nilpotent-orbits gives the unipotent classes of $\mathrm{GL}_3$. They are the classes of the Jordan types $(3)$, $(2, 1)$ and $(1, 1, 1)$, of the dimensions $6$, $4$ and $0$. The closure of the class of type $(3)$ is all of $(\mathrm{GL}_3)_u$. Indeed, for $s \neq 0$ the conjugation by $\operatorname{diag}(1, 1, s^{-1})$ maps $1 + E_{12} + E_{23}$ to $1 + E_{12} + sE_{23}$. The map $s \mapsto 1 + E_{12} + sE_{23}$ is continuous, and $k \setminus \{0\}$ is dense in $k$. So the closure of the class contains the value $1 + E_{12}$ at $s = 0$, which has the type $(2, 1)$. The closure of a class is stable under conjugation, so it contains the whole class of type $(2, 1)$. In the same way the conjugation by $\operatorname{diag}(s, 1, 1)$ maps $1 + E_{12}$ to $1 + sE_{12}$, so the closure also contains $1$.

Milne states part 1, and he notes that $G_s$ is not closed in general [@milne2015a, 11.21]. His test for part 1 is the characteristic polynomial $(T - 1)^n$.

## The conjugacy classes of $\mathrm{SL}_2$

Let $G = \mathrm{SL}_2$ and $u = 1 + E_{12}$. For $g$ with the rows $(a, b)$ and $(c, d)$ put $t = a + d$. The characteristic polynomial of $g$ is $x^2 - tx + 1$. Its roots are $\lambda$ and $\lambda^{-1}$, and $(\lambda - \lambda^{-1})^2 = t^2 - 4$. So $g$ has two different eigenvalues exactly when $t^2 \neq 4$. We write $C(g)$ for the conjugacy class of $g$ in $\mathrm{SL}_2$.

We use one fact twice. Let $h \in \mathrm{SL}_2$ and $y \in \mathrm{GL}_2$. If some $z \in \mathrm{GL}_2$ with $\det z = \det y$ commutes with $h$, then $yhy^{-1} = (yz^{-1})h(yz^{-1})^{-1}$ with $\det(yz^{-1}) = 1$. So $yhy^{-1} \in C(h)$.

::: proposition prop:jdgr-sl2-classes (Conjugacy classes of $\mathrm{SL}_2$) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Let $G = \mathrm{SL}_2$ and $t \in k$.

1. If $t^2 \neq 4$, then the set $\{g \in G : \operatorname{tr} g = t\}$ is one conjugacy class. It is closed, and its elements are semisimple.
2. The set $\{g \in G : \operatorname{tr} g = 2\}$ is the set $G_u$. It is the union of the two classes $\{1\}$ and $C(u)$. The closure of $C(u)$ is $C(u) \cup \{1\}$, so $C(u)$ is not closed.
3. The set $\{g \in G : \operatorname{tr} g = -2\}$ is the union of the two classes $\{-1\}$ and $C(-u)$, and the closure of $C(-u)$ is $C(-u) \cup \{-1\}$.

So the class of $g \in \mathrm{SL}_2$ is closed exactly when $g$ is semisimple.
:::

::: proof
*Part 1.* Let $\operatorname{tr} g = \operatorname{tr} g' = t$. Both matrices have the two different eigenvalues $\lambda$ and $\lambda^{-1}$, so both are diagonalizable. So $g = yhy^{-1}$ and $g' = y'hy'^{-1}$ for $h = \operatorname{diag}(\lambda, \lambda^{-1})$ and some $y, y' \in \mathrm{GL}_2$. The matrix $z = \operatorname{diag}(1, \det y)$ commutes with $h$, so $g \in C(h)$ by the fact above, and in the same way $g' \in C(h)$. So the set is one class. It is the zero set of $\operatorname{tr} - t$, so it is closed.

*Part 2.* If $\operatorname{tr} g = 2$, then the characteristic polynomial is $(x - 1)^2$, so $(g - 1)^2 = 0$ and $g$ is unipotent. Conversely, a unipotent $g$ has the only eigenvalue $1$, so $\operatorname{tr} g = 2$. Let $g \neq 1$ be unipotent. Its Jordan form is $u$, so $g = yuy^{-1}$ with $y \in \mathrm{GL}_2$. Choose $a \in k$ with $a^2 = \det y$. The scalar $z = a \cdot 1$ commutes with $u$ and has $\det z = \det y$, so $g \in C(u)$. Hence $G_u = \{1\} \cup C(u)$.

For the closure, let $v(c) = 1 + cE_{12}$ for $c \in k$. The map $v \colon k \to G$ is a morphism. For $c \neq 0$ choose $s$ with $s^2 = c$ and put $x = \operatorname{diag}(s, s^{-1})$. Then $xux^{-1} = 1 + s^2E_{12} = v(c)$, so $v(c) \in C(u)$. The set $k \setminus \{0\}$ is dense in $k$, and $v$ is continuous, so

$$1 = v(0) \in v\big(\overline{k \setminus \{0\}}\big) \subseteq \overline{v(k \setminus \{0\})} \subseteq \overline{C(u)}.$$

The set $\{\operatorname{tr} = 2\}$ is closed and contains $C(u)$, so $\overline{C(u)} = C(u) \cup \{1\}$. Since $1 \notin C(u)$, the class $C(u)$ is not closed.

*Part 3.* The map $g \mapsto -g$ is an isomorphism of the variety $G$ onto itself. It maps conjugacy classes to conjugacy classes, since $-1$ is central, and it changes the sign of the trace. Apply it to part 2. In characteristic $2$ parts 2 and 3 are the same statement.

*The last statement.* The semisimple elements are the elements of part 1 and the central elements $\pm 1$. Their classes are closed. The other elements lie in $C(u)$ or $C(-u)$, and these classes are not closed.
:::

The trace splits $\mathrm{SL}_2$ into the closed sets $\{\operatorname{tr} = t\}$. Each of them contains exactly one semisimple class, and this class is closed. For $t = \pm 2$ the class of the semisimple element $\pm 1$ is a point, and the other class has it in its closure (@fig:jdgr-classes).

::: figure fig:jdgr-classes {fig=a11-jdgr-classes width=0.55}
The fibres of the trace on $\mathrm{SL}_2$. Put $x = \frac{1}{2}(a - d)$. Then $\det g = 1$ says $x^2 + bc = \frac{1}{4}t^2 - 1$, so the fibre $\{\operatorname{tr} = t\}$ is a quadric in the coordinates $(x, b, c)$. The picture shows real points with $b = z$ and $c = -z$, where the equation is $x^2 - z^2 = \frac{1}{4}t^2 - 1$. The two hyperbolas are fibres with $t^2 > 4$ and with $t^2 < 4$, and each is one closed class. The fibre for $t = 2$ is the cone: the class $C(u)$ together with the point $1$ in its closure.
:::

For $\mathrm{GL}_n$ the same holds: the class of $g$ is closed exactly when $g$ is semisimple, and $g_s$ lies in the closure of the class of $g$ (@exr:jdgr-gln-classes).

::: check chk:jdgr-elements
1. Is the set of the semisimple elements of $D_n$ closed in $D_n$? Is the set of the unipotent elements of $B_n$ closed in $B_n$?
2. Find the conjugacy class in $\mathrm{SL}_2$ of the matrix with the rows $(1, 1)$ and $(1, 2)$. In which characteristics is it closed?
3. Let $g \in \mathrm{SL}_2$ have the rows $(-1, 5)$ and $(0, -1)$. Which semisimple element lies in the closure of $C(g)$?
:::
