---
title: Linear maps
---

A linear map $T : \mathbb{R}^n \to \mathbb{R}^n$ carries the unit cube to a parallelepiped, and A1 showed that its volume is $|\det T|$ (@thm:det-volume). N2 extended this to Jordan measurable sets (@thm:linear-change-volume), and on these sets Jordan content is Lebesgue measure (@prop:omeas-jordan). Here we prove it for all Lebesgue measurable sets. Two maps of the plane come first, in @fig:cvar-linear.

::: example ex:cvar-shear-scaling
The shear $S(x, y) = (x + y, y)$ carries the unit square $[0, 1]^2$ to the parallelogram with the corners $(0, 0)$, $(1, 0)$, $(2, 1)$ and $(1, 1)$. The line at the height $y$ meets the square in a segment of length $1$, and $S$ moves this segment to the right by $y$. So each horizontal section of the image has length $1$, and by Tonelli's theorem the area of the image is $1 = \det S$. The scaling $D(x, y) = (2x, 1.5y)$ carries the square to the rectangle $[0, 2] \times [0, 1.5]$, of area $3 = \det D$.
:::

::: figure fig:cvar-linear {fig=n6-cvar-linear width=0.85}
The unit square (outline) and its images under the shear $S$ (left) and the scaling $D$ (right) of @ex:cvar-shear-scaling. In both cases the area is $|\det|$.
:::

::: theorem thm:cvar-linear (Linear change of variables)
Let $T : \mathbb{R}^n \to \mathbb{R}^n$ be linear, and let $E \subseteq \mathbb{R}^n$ be Lebesgue measurable. Then $T(E)$ is Lebesgue measurable, and
$$ m(T(E)) = |\det T| \, m(E) . $$ {#eq:cvar-linear}
:::

The proof splits $T$ into elementary maps. An elementary matrix (@def:elementary-matrix) swaps two coordinates, multiplies one coordinate by a number $c \ne 0$, or adds $c$ times one coordinate to another. @fig:cvar-elementary shows one map of each kind.

::: figure fig:cvar-elementary {fig=n6-cvar-elementary width=0.95}
The square $[1, 2] \times [0.25, 1.25]$ (dashed) and its image (shaded) under three elementary maps. The arrow is the image of the lower edge. (a) The swap $(x, y) \mapsto (y, x)$, with $|\det| = 1$. (b) The scaling $(x, y) \mapsto (2x, y)$, with $|\det| = 2$. (c) The shear $(x, y) \mapsto (x, y + x)$, with $|\det| = 1$.
:::

::: proof
The plan has four steps. A singular $T$ maps into a null hyperplane. An invertible $T$ multiplies Borel measures by a constant $c_T$. The constants multiply, so elementary maps are enough. Null sets then extend the result to all measurable sets.

First let $\det T = 0$. Then $T(\mathbb{R}^n)$ lies in a hyperplane $H = \{ y : a \cdot y = 0 \}$ with $a \ne 0$. Say $a_n \ne 0$. For fixed $y_1, \dots, y_{n-1}$, the section of $H$ in the direction of $y_n$ is one point, of measure $0$. So $m(H) = 0$ by Tonelli's theorem (@thm:fub-tonelli), and the subset $T(E)$ of $H$ is measurable with measure $0$, since Lebesgue measure is complete.

Now let $T$ be invertible. Then $T$ is a homeomorphism, so it carries Borel sets to Borel sets. For a Borel set $B$ put $\mu(B) = m(T(B))$. Since $T$ is one-to-one, $\mu$ is a measure. Since $T(B + x) = T(B) + T(x)$, it is translation invariant. The set $T((0, 1]^n)$ is bounded, so $\mu((0, 1]^n) < \infty$. By @thm:omeas-translation-unique there is a number $c_T \ge 0$ with $m(T(B)) = c_T \, m(B)$ for every Borel set $B$.

For invertible $S$ and $T$ we get $m(ST(B)) = c_S c_T \, m(B)$, so $c_{ST} = c_S c_T$. Also $|\det ST| = |\det S| \, |\det T|$ (@thm:det-product). Every invertible matrix is a product of elementary matrices (@thm:invertible-elementary), so it is enough to prove $c_T = |\det T|$ for an elementary $T$. A swap carries $(0, 1]^n$ to itself, so $c_T = 1$. A scaling of one coordinate by $c$ carries $(0, 1]^n$ to a box with one side $|c|$ and the others $1$, so $c_T = |c|$. Let $T$ add $c x_j$ to $x_i$ with $i \ne j$. Fix all the coordinates except $x_i$. The section of $T((0, 1]^n)$ in the direction of $x_i$ is an interval of length $1$, moved by $c x_j$. So $c_T = 1$ by Tonelli's theorem.

Last, let $E$ be measurable. The proof of @thm:omeas-regularity works in $\mathbb{R}^n$ (@sec:omeas-rn), so $E = B \cup N$ with $B$ an $F_\sigma$ set and $m(N) = 0$. There is a Borel set $Z \supseteq N$ with $m(Z) = 0$. Then $m(T(Z)) = c_T \cdot 0 = 0$, so $T(N)$ is a null set. So $T(E) = T(B) \cup T(N)$ is measurable, and $m(T(E)) = m(T(B)) = |\det T| \, m(E)$.
:::

The theorem covers sets that are not Jordan measurable, such as the set of points of $[0, 1]^n$ with rational coordinates. An orthogonal map keeps distances, and it keeps Lebesgue measure too.

::: proposition prop:cvar-rotation (Rotations keep Lebesgue measure)
Let $R : \mathbb{R}^n \to \mathbb{R}^n$ be linear with $|Rx| = |x|$ for every $x$. Then $m(R(E)) = m(E)$ for every measurable set $E$.
:::

::: proof
The map $R$ is one-to-one, and it carries the open unit ball $B(0, 1)$ onto itself. By @eq:cvar-linear, $m(B(0, 1)) = |\det R| \, m(B(0, 1))$, and $0 < m(B(0, 1)) < \infty$. So $|\det R| = 1$.
:::

::: check chk:cvar-linear
1. Find the area of the image of the disc $\{ x^2 + y^2 \le 1 \}$ under $T(x, y) = (3x, x + 2y)$.
2. Why is $T(\mathbb{R}^2)$ a null set for $T(x, y) = (x + y, 2x + 2y)$?
3. The swap $T(x, y) = (y, x)$ has $\det T = -1$. Find $m(T(E))$ in terms of $m(E)$.
:::
