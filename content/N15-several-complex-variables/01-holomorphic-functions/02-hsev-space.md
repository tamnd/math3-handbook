---
title: The space of n complex variables
---

A point of $\mathbb{C}^n$ is $z = (z_1, \ldots, z_n)$ with $z_j = x_j + i y_j$. The real numbers $x_j$ and $y_j$ make $\mathbb{C}^n$ the same as $\mathbb{R}^{2n}$. All words on open sets, limits and real derivatives have their meaning from $\mathbb{R}^{2n}$, and $\lambda$ is the Lebesgue measure of $\mathbb{R}^{2n}$.

We use the inner product $\langle z, w \rangle = \sum_j z_j \bar w_j$, which is linear in $z$. A2 puts the conjugate at the other vector, and its theorems hold here with the two places exchanged. There are two norms:
$$ \lvert z \rvert = \langle z, z \rangle^{1/2} = \Bigl( \sum_j \lvert z_j \rvert^2 \Bigr)^{1/2} , \qquad \lvert z \rvert_\infty = \max_j \lvert z_j \rvert , \qquad \lvert z \rvert_\infty \le \lvert z \rvert \le \sqrt n \, \lvert z \rvert_\infty . $$ {#eq:hsev-norms}
So both give the same open sets. Their balls are different sets, and both are important.

## Balls and polydiscs

The *ball* with center $a$ and radius $r > 0$ is $B(a, r) = \{ z : \lvert z - a \rvert < r \}$. The *unit ball* is $B_n = B(0, 1)$, and $\Delta = B_1$ is the unit disc.

::: definition def:hsev-polydisc (Polydisc and torus) {lean="none: Mathlib has it only as a product of balls and as the map torusMap"}
Let $a \in \mathbb{C}^n$ and let $r = (r_1, \ldots, r_n)$ with $0 < r_j < \infty$. The **polydisc** with center $a$ and radii $r$ is
$$ P(a, r) = \{ z \in \mathbb{C}^n : \lvert z_j - a_j \rvert < r_j \text{ for } j = 1, \ldots, n \} . $$
Its **distinguished boundary**, or torus, is
$$ \mathbb{T}(a, r) = \{ z \in \mathbb{C}^n : \lvert z_j - a_j \rvert = r_j \text{ for } j = 1, \ldots, n \} . $$
:::

The polydisc is a product of $n$ discs, and $\Delta^n = P(0, (1, \ldots, 1))$ is the unit polydisc. For $n = 2$ we also say *bidisc*. If all radii are equal to $\delta$, then $P(a, r)$ is the open ball of the norm $\lvert \cdot \rvert_\infty$. For radii we write $s < r$ if $s_j < r_j$ for each $j$.

A point of the closure $\overline{P}(a, r)$ lies on the boundary of $P(a, r)$ if $\lvert z_j - a_j \rvert = r_j$ for at least one $j$. On the torus this holds for all $j$. Count real parameters: a piece of the boundary where one coordinate lies on its circle has $1 + 2(n - 1) = 2n - 1$ of them. The torus has $n$. For $n = 1$ the two sets are equal, and for $n = 2$ the dimensions are 3 and 2.

You cannot draw $\mathbb{C}^2$, but you can draw the plane of $\lvert z \rvert$ and $\lvert w \rvert$. A point $(\rho_1, \rho_2)$ with positive coordinates in this picture stands for the torus of all $(\rho_1 e^{i\alpha}, \rho_2 e^{i\beta})$. @fig:hsev-polydisc shows a bidisc in this way.

::: figure fig:hsev-polydisc {fig=n15-hsev-polydisc width=0.95 panels=2}
A bidisc with center 0 in the plane of $\lvert z \rvert$ and $\lvert w \rvert$. Left: the bidisc is a rectangle. The two thick sides are the boundary, and each of their inner points stands for a torus or, on an axis, for a circle. The corner is the distinguished boundary. Right: the unit ball is a quarter of a disc, and its boundary is an arc with no special point.
:::

The picture also gives volumes. Let $E \subseteq \mathbb{C}^n$ be measurable, and let it depend only on the numbers $\rho_j = \lvert z_j \rvert$, with image $E'$. By @thm:fub-tonelli and polar coordinates in each variable, @thm:cvar-polar,
$$ \lambda(E) = (2\pi)^n \int_{E'} \rho_1 \cdots \rho_n \, d\rho_1 \cdots d\rho_n . $$ {#eq:hsev-volume}

::: example ex:hsev-volumes (Two volumes)
For $P(0, r)$ the image is a box, and each integral is $2\pi \int_0^{r_j} \rho \, d\rho = \pi r_j^2$. So the volume is $\pi^n r_1^2 \cdots r_n^2$, and $\lambda(\Delta^n) = \pi^n$.

The unit ball in $\mathbb{C}^n$ is the unit ball in $\mathbb{R}^{2n}$, so $\lambda(B_n) = \frac{\pi^n}{n!}$ by @thm:volume-ball. For $n = 2$ we can check it with @eq:hsev-volume:
$$ 4\pi^2 \int_0^1 \rho_1 \int_0^{\sqrt{1 - \rho_1^2}} \rho_2 \, d\rho_2 \, d\rho_1 = 2\pi^2 \int_0^1 \rho_1 (1 - \rho_1^2) \, d\rho_1 = \frac{\pi^2}{2} . $$
So the ball fills half of the bidisc. For $n = 5$ it fills only $\frac{1}{120}$ of the polydisc.
:::

## Multi-indices

A multi-index is $\nu = (\nu_1, \ldots, \nu_n)$ with integers $\nu_j \ge 0$, as in @def:multi-index. We write
$$ \lvert \nu \rvert = \nu_1 + \cdots + \nu_n , \qquad \nu! = \nu_1! \cdots \nu_n! , \qquad z^\nu = z_1^{\nu_1} \cdots z_n^{\nu_n} . $$
The same signs work for radii, so $r^\nu = r_1^{\nu_1} \cdots r_n^{\nu_n}$. The multi-index with 1 at the place $j$ and 0 elsewhere is $e_j$, and it is also the $j$-th standard vector of $\mathbb{C}^n$. Then $\nu + 1$ means that 1 is added to each $\nu_j$.

If $0 \le q_j < 1$ for each $j$, a sum over all multi-indices is a product of geometric series:
$$ \sum_\nu q^\nu = \prod_{j=1}^n \frac{1}{1 - q_j} . $$ {#eq:hsev-geometric}
All terms are at least 0, so the order of the sum does not matter. For complex $q_j$ with $\lvert q_j \rvert < 1$ the sum converges absolutely, and the same formula holds.

## Real linear maps

A derivative of a complex function is at first only linear over $\mathbb{R}$. Each such map has a normal form.

::: lemma lem:hsev-real-linear (Linear maps over the real numbers) {lean="none: not in Mathlib in this form"}
Let $L \colon \mathbb{C}^n \to \mathbb{C}$ be linear over $\mathbb{R}$. There are unique numbers $a_j, b_j \in \mathbb{C}$ with
$$ L(z) = \sum_{j=1}^n a_j z_j + \sum_{j=1}^n b_j \bar z_j \qquad \text{for all } z \in \mathbb{C}^n . $$ {#eq:hsev-normal-form}
The map $L$ is linear over $\mathbb{C}$ exactly if all $b_j$ are 0.
:::

::: proof
We have $L(z) = \sum_j \bigl( x_j L(e_j) + y_j L(i e_j) \bigr)$. Insert $x_j = \frac12 (z_j + \bar z_j)$ and $y_j = \frac{1}{2i} (z_j - \bar z_j)$. This gives the form with
$$ a_j = \tfrac12 \bigl( L(e_j) - i L(i e_j) \bigr) , \qquad b_j = \tfrac12 \bigl( L(e_j) + i L(i e_j) \bigr) . $$ {#eq:hsev-coefficients}
Conversely, the form gives $L(e_j) = a_j + b_j$ and $L(i e_j) = i a_j - i b_j$. These two equations have only the solution @eq:hsev-coefficients, so the numbers are unique.

If all $b_j$ are 0, then $L$ is linear over $\mathbb{C}$. If $L$ is linear over $\mathbb{C}$, then $L(i e_j) = i L(e_j)$, and $b_j = \frac12 (L(e_j) - L(e_j)) = 0$.
:::

Now let $\Omega \subseteq \mathbb{C}^n$ be open and let $f \colon \Omega \to \mathbb{C}$ be differentiable at $a$ in the real sense. Its derivative $df_a$ is a real linear map. Its coefficients have names:
$$ df_a = \sum_{j=1}^n \partial_j f(a) \, dz_j + \sum_{j=1}^n \bar\partial_j f(a) \, d\bar z_j , $$ {#eq:hsev-df}
where $dz_j(v) = v_j$ and $d\bar z_j(v) = \bar v_j$. By @eq:hsev-coefficients,
$$ \partial_j f = \frac12 \left( \frac{\partial f}{\partial x_j} - i \frac{\partial f}{\partial y_j} \right) , \qquad \bar\partial_j f = \frac12 \left( \frac{\partial f}{\partial x_j} + i \frac{\partial f}{\partial y_j} \right) . $$ {#eq:hsev-wirtinger}
These are the Wirtinger derivatives of N5, @def:hol-wirtinger, one pair for each variable. They obey the product rule, since the real derivatives do. Also $\overline{\partial_j f} = \bar\partial_j \bar f$ by @eq:hsev-wirtinger. If $f$ is of class $C^2$, all these derivatives commute with each other.

::: example ex:hsev-wirtinger (Read the derivatives from the formula)
Let $f(z, w) = z^2 \bar w + w \bar w$. For $\partial_1$ and $\partial_2$ treat $\bar w$ as a constant, and for $\bar\partial_2$ treat $z$ and $w$ as constants:
$$ \partial_1 f = 2 z \bar w , \qquad \bar\partial_1 f = 0 , \qquad \partial_2 f = \bar w , \qquad \bar\partial_2 f = z^2 + w . $$
This is allowed by the product rule and by $\partial_j z_j = \bar\partial_j \bar z_j = 1$ and $\bar\partial_j z_j = \partial_j \bar z_j = 0$.
:::

::: check chk:hsev-space
1. Which points of the bidisc $\Delta^2$ in the picture of $\lvert z \rvert$ and $\lvert w \rvert$ stand for a circle, and which for one point?
2. For which radii $\delta$ is $P(0, (\delta, \delta)) \subseteq B_2$?
3. Write the map $L(z, w) = \operatorname{Re} z + i \operatorname{Im} w$ in the form @eq:hsev-normal-form.
:::
