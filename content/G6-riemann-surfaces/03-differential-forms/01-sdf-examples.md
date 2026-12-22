---
title: Four differentials
---

The integral $\int f(z) \, dz$ along a path changes under a substitution. If $z = T(w)$, then $f(z) \, dz = f(T(w)) \, T'(w) \, dw$. So on a surface the object to integrate is not a function. It is an expression $f(z) \, dz$ in each chart, and the expressions in two charts agree by the substitution rule. This section works out four such objects before the general definition.

## The rule

In this section, a differential on a Riemann surface $X$ is a rule that gives in each chart $z$ of an atlas an expression $f(z) \, dz$ with $f$ meromorphic, where on the overlap of two charts $z$ and $w$
$$ f(z) \, dz = g(w) \, dw \quad \text{means} \quad g(w) = f(z(w)) \, \frac{dz}{dw} . $$ {#eq:sdf-substitution}
Section 3.3 makes this precise with the forms of G4. The factor $dz/dw$ is holomorphic and has no zero, since transition maps have a nonzero derivative. So $f$ and $g$ have the same order at each point, and it makes sense to speak of the zeros and the poles of a differential. The value of $f$ at a point has no such meaning, since it changes with the chart.

## The torus and the sphere

Let $\Lambda \subset \mathbb{C}$ be a lattice. The charts of $\mathbb{C}/\Lambda$ are local inverses of the quotient map, and two of them differ by a constant $\lambda \in \Lambda$ on each connected part of the overlap (@ex:rsurf-torus). Since $d(z + \lambda) = dz$, the expression $dz$ is the same in all these charts.

::: proposition prop:sdf-torus-dz (The differential $dz$ on a torus)
The differential $dz$ on $\mathbb{C}$ descends to a differential on $\mathbb{C}/\Lambda$ with no zero and no pole. Each differential on $\mathbb{C}/\Lambda$ without poles is $c \, dz$ for a constant $c \in \mathbb{C}$.
:::

::: proof
The first statement is the remark above. Let $\omega$ be a differential without poles. In the charts of the torus $\omega = f \, dz$, and @eq:sdf-substitution with $dz/dw = 1$ says that the functions $f$ agree on overlaps. So $f$ is a holomorphic function on $\mathbb{C}/\Lambda$, and it is constant by @thm:rsurf-compact-constant.
:::

@fig:sdf-opening at the start of the chapter shows $dz$ as a field of equal arrows. On the sphere the same expression behaves in another way.

::: proposition prop:sdf-sphere-dz (The differential $dz$ on the sphere)
The differential $dz$ on $\mathbb{C}$ extends to a differential on $\mathbb{P}^1$. In the chart $w = 1/z$ at $\infty$ it is
$$ dz = - \frac{dw}{w^2} , $$ {#eq:sdf-sphere-dz}
so it has no zero, and its one pole is a double pole at $\infty$. The only differential on $\mathbb{P}^1$ without poles is $0$.
:::

::: proof
From $z = 1/w$ we get $dz/dw = -1/w^2$, which is @eq:sdf-sphere-dz. Let $f(z) \, dz$ have no pole on $\mathbb{P}^1$. Then $f$ is entire, and $-f(1/w)/w^2$ is holomorphic near $w = 0$. So $|f(1/w)| \le C |w|^2$ near $0$, that is $|f(z)| \le C/|z|^2$ for large $|z|$. By Liouville's theorem (@thm:cif-liouville) $f$ is constant, and the constant is $0$.
:::

::: figure fig:sdf-sphere-pole {fig=g6-sdf-sphere-pole width=0.85}
The differential $dz$ near $\infty$. At each point the arrow is the direction $v$ in which $dz$ takes real positive values. (a) In the chart $z$ all arrows are parallel. (b) In the chart $w = 1/z$ the arrow at $w = r e^{i\theta}$ has the angle $2\theta + \pi$, so it turns twice along a circle round $w = 0$. This is the picture of a double pole.
:::

## Two differentials on y² = x⁵ − 1

Let $X$ be the compact surface $y^2 = x^5 - 1$ of Section 1.7, with one point $\infty$ over $x = \infty$. On $X$ the functions $x$ and $y$ are meromorphic, and $2 y \, dy = 5 x^4 \, dx$.

::: example ex:sdf-genus-two ($dx/y$ and $x \, dx/y$)
At a point with $y \neq 0$ the function $x$ is a chart, so $dx/y$ has no pole and no zero there. At a root $a$ of $x^5 - 1$ the function $y$ is a chart near $(a, 0)$ by @eq:rsurf-branch-chart, and
$$ \frac{dx}{y} = \frac{2 \, dy}{5 x^4} . $$
Here $x$ is near $a \neq 0$, so again there is no pole and no zero. The denominator $y$ of $dx/y$ vanishes at $(a, 0)$, but $dx$ vanishes there too.

At $\infty$ use the chart $v$ of @eq:rsurf-second-chart, with $x = 1/u$, $y = v/u^3$ and $v^2 = u - u^6$. Then $dx = -du/u^2$ and $2 v \, dv = (1 - 6 u^5) \, du$, so
$$ \frac{dx}{y} = - \frac{u \, du}{v} = - \frac{2 u \, dv}{1 - 6 u^5} , \qquad \frac{x \, dx}{y} = - \frac{du}{v} = - \frac{2 \, dv}{1 - 6 u^5} . $$ {#eq:sdf-genus-two-infinity}
Since $u = v^2 + \cdots$, the first has a double zero at $\infty$, and the second has neither zero nor pole there. So neither differential has a pole on $X$. The zeros of $dx/y$ are the double zero at $\infty$. The zeros of $x \, dx/y$ are at $x = 0$, the two points $(0, i)$ and $(0, -i)$, both simple (@fig:sdf-zeros-poles). Each of the two has two zeros, counted with order.
:::

::: figure fig:sdf-zeros-poles {fig=g6-sdf-zeros-poles width=0.9}
The surface $y^2 = x^5 - 1$ over the $x$-sphere, drawn flat, with $\infty$ on the right. The crosses are the five roots of $x^5 - 1$, where the two sheets meet. (a) $dx/y$ has one double zero, at the single point over $\infty$. (b) $x \, dx/y$ has two simple zeros, the points $(0, \pm i)$ over $x = 0$. Neither has a pole.
:::

If $c_0 \, dx/y + c_1 x \, dx/y = 0$, then $c_0 + c_1 x = 0$ at infinitely many points, so $c_0 = c_1 = 0$. So the sphere has no nonzero differential without poles, a torus has one up to a factor, and $y^2 = x^5 - 1$ has at least two that are linearly independent. The genera are $0$, $1$ and $2$. The question of this chapter is how many such differentials a compact surface has. Here we find $g$ independent ones on many curves of genus $g$, and @exr:sdf-upper-bound shows that no surface of genus $g$ has more than $g$. That each one has exactly $g$ is proved in Part II.

::: check chk:sdf-examples
1. Write $z \, dz$ and $dz/z$ on $\mathbb{P}^1$ in the chart $w = 1/z$, and find their zeros and poles.
2. Find the zeros and poles of $x^2 \, dx/y$ on $y^2 = x^5 - 1$.
3. Let $\Lambda' = 2 \Lambda$. The map $F \colon \mathbb{C}/\Lambda \to \mathbb{C}/\Lambda'$, $[z] \mapsto [2z]$, is biholomorphic. Which differential on $\mathbb{C}/\Lambda$ does the substitution $z' = 2z$ make from $dz'$?
:::
