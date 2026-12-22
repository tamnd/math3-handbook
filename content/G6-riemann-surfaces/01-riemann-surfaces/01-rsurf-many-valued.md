---
title: Many-valued functions
---

N5 continued holomorphic functions along paths and found that the result can depend on the path. This section turns that defect into a surface. We do it for $\sqrt{z}$ and $\log z$, and then name the surfaces that run through the volume.

## The two sheets of the square root

Write $z = r e^{i \theta}$ with $r > 0$. Near $z = 1$ the principal branch $f_0(z) = \sqrt{r} \, e^{i \theta / 2}$, with $|\theta| < \pi/2$, is holomorphic on the disc $D_0 = D(1, 1)$. So $(f_0, D_0)$ is a [[function-element|function element]] (@def:gz-function-element).

::: example ex:rsurf-sqrt-loop (The square root around the circle)
Let $\gamma(t) = e^{2 \pi i t}$ for $0 \le t \le 1$. Cover the circle by the discs $D_j = D(e^{2 \pi i j/8}, 1)$ for $j = 0, \dots, 8$, and let $f_j(z) = \sqrt{r} \, e^{i \theta / 2}$ on $D_j$ with $\theta$ chosen within $\pi/2$ of $2 \pi j / 8$. Each $f_{j+1}$ agrees with $f_j$ on $D_j \cap D_{j+1}$, so this is a [[continuation-along-path|continuation along the path]] $\gamma$ (@def:gz-continuation-path). On $D_8 = D_0$ the angle runs near $2\pi$, so $f_8 = e^{i \pi} f_0 = -f_0$.
:::

So one turn about $0$ changes the sign of $\sqrt{z}$, and no continuous branch of $\sqrt{z}$ exists on $\mathbb{C} \setminus \{ 0 \}$. On the cut plane $\mathbb{C} \setminus [0, \infty)$ there are two branches,
$$ f_{\pm}(r e^{i \theta}) = \pm \sqrt{r} \, e^{i \theta / 2} , \qquad 0 < \theta < 2 \pi . $$ {#eq:rsurf-two-branches}
As $\theta \to 0$ the branch $f_+$ tends to $\sqrt{r}$, and as $\theta \to 2 \pi$ it tends to $-\sqrt{r}$, the limit of $f_-$ from above the cut. Take two copies of the cut plane, the sheets, one for each branch. Glue the lower edge of the cut on the sheet of $f_+$ to the upper edge on the sheet of $f_-$, and the other two edges to each other. Add one point over $0$. A point that crosses the cut moves to the other sheet, and the value of the branch changes continuously. This is the surface of @fig:rsurf-opening.

The glued sheets have a shorter description. Let
$$ X = \{ (z, w) \in \mathbb{C}^2 : w^2 = z \} , \qquad p(z, w) = z , \qquad q(z, w) = w . $$
The map $q \colon X \to \mathbb{C}$ is a homeomorphism, with inverse $w \mapsto (w^2, w)$. On $X$ the function $q$ is single-valued, and $q^2 = p$, so $q$ is the square root spread over $X$. Over each $z \neq 0$ the map $p$ has two points, $(z, \pm w)$. Off the point over $0$, $p$ is the map $w \mapsto w^2$ of $\mathbb{C} \setminus \{ 0 \}$ to itself, a [[covering-map]] with two sheets (@def:covr-covering). The half-planes $\operatorname{Im} w > 0$ and $\operatorname{Im} w < 0$ are the two sheets over the cut plane. So the surface of $\sqrt{z}$ is a copy of the $w$-plane, drawn over the $z$-plane by $z = w^2$.

## The helicoid of the logarithm

The same construction works for $\log z$. Continuation along $\gamma$ adds $2 \pi i$ to each branch, so the branches on the cut plane are $\operatorname{Log}_0 z + 2 \pi i k$ for $k \in \mathbb{Z}$, with $\operatorname{Log}_0(r e^{i\theta}) = \ln r + i \theta$ and $0 < \theta < 2\pi$. Take infinitely many sheets, and glue the lower edge of sheet $k$ to the upper edge of sheet $k + 1$. The result is the surface
$$ Y = \{ (z, w) \in \mathbb{C}^2 : e^w = z \} , $$
which the map $(z, w) \mapsto w$ carries homeomorphically onto $\mathbb{C}$. The projection $(z, w) \mapsto z$ becomes $\exp \colon \mathbb{C} \to \mathbb{C} \setminus \{ 0 \}$, a covering whose fibre over $z$ is a coset $w + 2 \pi i \mathbb{Z}$. @fig:rsurf-log-helix draws $Y$ in space with the height $\operatorname{Im} w$, the angle of $z$ counted without reduction. The sheets stack like the floors of a parking garage.

::: figure fig:rsurf-log-helix {fig=g6-rsurf-log-helix width=0.6}
The surface of $\log z$ over the annulus $\frac{1}{4} \le |z| \le 1$, drawn as the points $(\operatorname{Re} z, \operatorname{Im} z, \operatorname{Im} w)$ with $e^w = z$ and $-2\pi \le \operatorname{Im} w \le 4\pi$. It is a helicoid. One turn about $0$ climbs by $2 \pi$, and no turn returns to the starting sheet. The accent curve is a path that turns once about $0$ and climbs one floor.
:::

## What continuation can and cannot see

For $\sqrt{z}$ and $\log z$, only the turns of a loop about $0$ matter. The [[monodromy-theorem]] (@thm:gz-monodromy) says that continuations along paths that are homotopic with fixed end points give the same element at the end. The region $\mathbb{C} \setminus \{ 0 \}$ is not simply connected, and a loop based at $1$ is homotopic to $\gamma^n$, where $n$ is its winding number about $0$. So continuation along a loop multiplies $\sqrt{z}$ by $(-1)^n$ and adds $2 \pi i n$ to $\log z$. Each many-valued function of this chapter has a finite set of points, the branch points, around which its values are permuted. Section 1.6 meets the functions $y(x)$ defined by a polynomial equation $F(x, y) = 0$, and Chapter 2 counts the branch points of such functions.

Riemann built these surfaces in his thesis of 1851 [@riemann1851]. He spread a many-valued function over sheets above the plane, joined along cuts that end at the branch points, and studied the function on the surface. In 1857 he used the surfaces of algebraic functions to study their integrals [@riemann1857]. Weyl gave the definition by charts in his book of 1913 [@weyl1913]. In it the surface comes first, without any function, and the sheets over the plane are one way to describe it. Section 1.2 gives Weyl's definition.

## The running surfaces and the plan

Five Riemann surfaces run through this volume. The first is the Riemann sphere $\mathbb{P}^1$ of Section 1.3, of genus $0$. The second is a torus $\mathbb{C}/\Lambda$, of genus $1$. The third is the surface of $y^2 = x^5 - 1$, the surface of the function $\sqrt{x^5 - 1}$ closed up at infinity, which has genus $2$. The fourth is the Klein quartic $x^3 y + y^3 z + z^3 x = 0$ in the projective plane, of genus $3$. The fifth is the family of Fermat curves $x^d + y^d = z^d$, of genus $(d - 1)(d - 2)/2$. Section 1.8 defines the genus and finds it for the first two. Chapter 2 finds it for the others, by the Riemann-Hurwitz formula.

Part I of the volume, Chapters 1 and 2, builds the surfaces and the maps between them. Part II, Chapters 3 to 6, studies differential forms on a surface, proves that a compact surface has many meromorphic functions, and proves the Riemann-Roch theorem. Part III, Chapters 7 and 8, builds the Jacobian of a compact surface and shows that the surface is an algebraic curve. Part IV, Chapters 9 and 10, proves the uniformization theorem and studies the surfaces that are quotients of the disc.

::: check chk:rsurf-many-valued
1. Show that the continuation of $z^{1/3}$ once around $0$ multiplies it by $e^{2 \pi i/3}$, and that three turns bring it back.
2. Describe the surface $\{ (z, w) : w^3 = z \}$, and show that $(z, w) \mapsto w$ is a homeomorphism onto $\mathbb{C}$.
3. A loop based at $1$ winds twice about $0$. What does continuation along it do to $\sqrt{z}$ and to $\log z$?
:::
