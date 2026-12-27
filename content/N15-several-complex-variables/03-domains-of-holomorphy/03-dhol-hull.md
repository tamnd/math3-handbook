---
title: The hull of a compact set
---

In a Hartogs figure the values on a circle control the values on a whole disc. We now look for all points that are controlled by a given compact set.

::: definition def:dhol-hull (Hull and holomorphic convexity) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open and $K \subseteq \Omega$ compact. The **holomorphically convex hull** of $K$ in $\Omega$ is
$$ \hat K_\Omega = \Bigl\{ z \in \Omega : \lvert f(z) \rvert \le \max_K \lvert f \rvert \text{ for all } f \in \mathcal{O}(\Omega) \Bigr\} . $$ {#eq:dhol-hull}
For $K = \emptyset$ we put $\hat K_\Omega = \emptyset$. The set $\Omega$ is a **holomorphically convex domain** if $\hat K_\Omega$ is compact for each compact $K \subseteq \Omega$. As in @def:dhol-domain, $\Omega$ need not be connected.
:::

The name has a reason. Replace $\lvert f \rvert$ by the real affine functions on $\mathbb{R}^n$. A closed half space is given by one such function, and the closed convex hull of $K$ is the intersection of the closed half spaces that contain $K$. So the convex hull is the set of points where no affine function is larger than its maximum on $K$. The hull $\hat K_\Omega$ has the same form, with more functions. More functions give a smaller hull.

::: proposition prop:dhol-hull (Properties of the hull) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open, and let $K \subseteq \Omega$ be compact.

1. We have $K \subseteq \hat K_\Omega$ and $\sup_{\hat K_\Omega} \lvert f \rvert = \max_K \lvert f \rvert$ for all $f \in \mathcal{O}(\Omega)$, if $K \ne \emptyset$. The hull is closed in $\Omega$. If $L$ is compact and $K \subseteq L \subseteq \Omega$, then $\hat K_\Omega \subseteq \hat L_\Omega$. If also $L \subseteq \hat K_\Omega$, then the two hulls are equal. In particular a compact hull is its own hull.
2. The hull $\hat K_\Omega$ lies in the closed convex hull of $K$. So it is bounded.
3. The hull $\hat K_\Omega$ is compact if and only if it lies in a compact subset of $\Omega$.
:::

::: proof
*Part 1.* The first two claims follow from the definition. The hull is the intersection of the sets $\{ z \in \Omega : \lvert f(z) \rvert \le \max_K \lvert f \rvert \}$, and each of them is closed in $\Omega$. A larger compact set has larger maxima, so $\hat K_\Omega \subseteq \hat L_\Omega$ for $K \subseteq L$. For $K \subseteq L \subseteq \hat K_\Omega$ we have $\max_K \lvert f \rvert \le \max_L \lvert f \rvert \le \sup_{\hat K_\Omega} \lvert f \rvert = \max_K \lvert f \rvert$. So $K$ and $L$ give the same conditions in @eq:dhol-hull.

*Part 2.* Let $K \ne \emptyset$, let $A$ be the closed convex hull of $K$ (@def:wtop-closed-convex-hull), and let $a \in \Omega \setminus A$. Use @cor:hahn-closed-convex for the real normed space $\mathbb{C}^n = \mathbb{R}^{2n}$. It gives a real linear function $u$ with $\sup_A u < u(a)$. The function
$$ \ell(z) = u(z) - i \, u(iz) $$
is real linear, and $\ell(iz) = u(iz) + i \, u(z) = i \ell(z)$. So it is complex linear, with real part $u$. Then $f = e^\ell$ is holomorphic, and $\lvert f \rvert = e^u$. It follows that $\lvert f(a) \rvert > \max_K \lvert f \rvert$, so $a \notin \hat K_\Omega$. The set $K$ lies in a closed ball. A closed ball is convex and closed, so it contains $A$, and $\hat K_\Omega$ is bounded.

*Part 3.* If the hull is compact, it is itself such a subset. Suppose that $\hat K_\Omega \subseteq L$ with $L \subset \Omega$ compact. The hull is closed in $\Omega$, so $\hat K_\Omega = \hat K_\Omega \cap L$ is closed in $L$. A closed subset of a compact set is compact.
:::

By part 2 the hull never goes to infinity. It fails to be compact only if it comes close to a boundary point of $\Omega$. For a convex $\Omega$ this cannot happen, since the closed convex hull of $K$ is a compact subset of $\Omega$ (@prop:dhol-operations gives the details).

## Four hulls

::: example ex:dhol-torus (A torus in two domains)
Let $K = \{ (z, w) : \lvert z \rvert = 1, \lvert w \rvert = 2 \}$.

*In $\mathbb{C}^2$* the hull is the closed bidisc $B = \{ \lvert z \rvert \le 1, \lvert w \rvert \le 2 \}$. The coordinate functions $z$ and $w$ show that the hull lies in $B$. Conversely let $(z, w) \in B$ and $f \in \mathcal{O}(\mathbb{C}^2)$. The maximum principle in one variable (@cor:cif-maximum-boundary), first for $z$ and then for $w$, gives
$$ \lvert f(z, w) \rvert \le \max_{\lvert \zeta \rvert = 1} \lvert f(\zeta, w) \rvert \le \max_{\lvert \zeta \rvert = 1, \lvert \omega \rvert = 2} \lvert f(\zeta, \omega) \rvert . $$

*In $\Omega = \mathbb{C} \times (\mathbb{C} \setminus \{0\})$* there is one more function, $\frac1w$. It gives $\lvert w \rvert \ge 2$ on the hull. So the hull lies in $\{ \lvert z \rvert \le 1, \lvert w \rvert = 2 \}$. It is equal to this set, by the maximum principle in $z$ with fixed $w$. In @fig:dhol-hull the first hull is a rectangle and the second one is a segment.
:::

::: figure fig:dhol-hull {fig=n15-dhol-hull width=0.95 panels=2}
The torus $\lvert z \rvert = 1$, $\lvert w \rvert = 2$ is one point in the plane of $\lvert z \rvert$ and $\lvert w \rvert$. Left: its hull in $\mathbb{C}^2$ is the closed bidisc. Right: its hull in $\mathbb{C} \times (\mathbb{C} \setminus \{0\})$ is the product of the closed disc and the circle $\lvert w \rvert = 2$. The line $w = 0$ does not belong to this domain.
:::

::: example ex:dhol-circle (A circle in a Hartogs figure)
Let $H$ be the Hartogs figure @eq:dhol-figure. Fix $z_0$ with $a \le \lvert z_0 \rvert < 1$ and $c$ with $b < c < 1$, and let
$$ K = \{ (z_0, w) : \lvert w \rvert = c \} . $$
Let $f \in \mathcal{O}(H)$, and let $F \in \mathcal{O}(\Delta^2)$ be its extension from @thm:hart-figure. By the maximum principle for $F(z_0, \cdot)$ we have $\lvert f(z_0, w) \rvert \le \max_K \lvert f \rvert$ for all $w$ with $b < \lvert w \rvert \le c$. So these points belong to $\hat K_H$. The functions $z - z_0$ and $w$ show that there are no others:
$$ \hat K_H = \{ (z_0, w) : b < \lvert w \rvert \le c \} . $$
This set is not compact. It comes arbitrarily close to the points $(z_0, w)$ with $\lvert w \rvert = b$, which are not in $H$. So $H$ is not holomorphically convex.
:::

::: example ex:dhol-center (The bidisc without its center)
Let $\Omega = \Delta^2 \setminus \{0\}$, and let $K$ be the sphere of radius $\frac12$. Each $f \in \mathcal{O}(\Omega)$ extends to $F \in \mathcal{O}(\Delta^2)$ by part 2 of @cor:hart-isolated. By @thm:hsev-maximum $\lvert F \rvert$ takes its maximum over the closed ball $\overline{B}(0, \frac12)$ on the sphere. So the hull contains the closed ball without 0. It is not larger, by part 2 of @prop:dhol-hull. We get
$$ \hat K_\Omega = \overline{B}(0, \tfrac12) \setminus \{0\} , $$
and this is not compact. The set $\Omega$ is not holomorphically convex.
:::

For $n = 1$ each open set is holomorphically convex. If $K \subset \Omega \subseteq \mathbb{C}$ and $p \notin \Omega$, then $\frac{1}{z - p}$ gives $\lvert z - p \rvert \ge \operatorname{dist}(p, K)$ for all $z \in \hat K_\Omega$. So the hull has the same distance to the complement of $\Omega$ as $K$, and it is compact by parts 2 and 3 of the proposition. The next section proves this equality in $\mathbb{C}^n$ for each domain of holomorphy. No single function like $\frac{1}{z - p}$ is there to help, and the proof uses all functions together.

::: check chk:dhol-hull
1. What is the hull of one point $\{a\}$ in $\Omega$?
2. Let $K = \{ (z, 0) : \lvert z \rvert = 1 \} \subset \mathbb{C}^2$. Use the functions $z$ and $w$ and the maximum principle to find $\hat K_{\mathbb{C}^2}$.
3. In @ex:dhol-circle choose $\lvert z_0 \rvert < a$ instead. What is the hull now, and is it compact?
:::
