---
title: Goursat's theorem
---

A holomorphic function on a disc should have a primitive, and by @cor:cint-primitive-star it is enough to show that its integrals along the boundaries of triangles vanish. Green's theorem gives this at once when $f'$ is continuous, as @sec:cint-disc shows. Goursat found a proof that uses only the existence of the complex derivative at each point.

## Triangles and their boundaries

Let $T$ be a triangle with the vertices $z_0, z_1, z_2$, and let $\partial T = [z_0, z_1, z_2, z_0]$. Let $m_0, m_1, m_2$ be the midpoints of the sides $[z_1, z_2]$, $[z_2, z_0]$ and $[z_0, z_1]$. The segments between the midpoints cut $T$ into four triangles
$$ T^{(1)} = [z_0, m_2, m_1] , \quad T^{(2)} = [m_2, z_1, m_0] , \quad T^{(3)} = [m_1, m_0, z_2] , \quad T^{(4)} = [m_0, m_1, m_2] , $$
where the list of vertices gives the orientation of the boundary. Each inner segment occurs in two of the four boundaries, once in each direction. By @prop:cint-reparametrization the two integrals cancel, and so
$$ \oint_{\partial T} f(z) \, dz = \sum_{j=1}^{4} \oint_{\partial T^{(j)}} f(z) \, dz $$ {#eq:cint-four-triangles}
for each function $f$ that is continuous on $T$. Each small triangle is similar to $T$ with the ratio $\frac12$. So it has half the diameter $d$ and half the perimeter $\ell$ of $T$.

If the three vertices lie on one line, the triangle is a segment, and its boundary runs along the segment and back. Then all integrals along $\partial T$ vanish by parts 3 and 4 of @prop:cint-reparametrization. So only the triangles with an inside need a proof.

## The theorem

The next result is **Goursat's theorem**. Its second part allows one point where $f$ is only continuous.

::: theorem thm:cint-goursat (Goursat's theorem) {lean="none: Mathlib has the integral over the boundary of a rectangle, but not over the boundary of a triangle"}
Let $U$ be an open set, and let $T \subseteq U$ be a triangle.

1. If $f$ is holomorphic on $U$, then $\oint_{\partial T} f(z) \, dz = 0$.
2. The same holds if $f$ is continuous on $U$ and holomorphic on $U \setminus \{p\}$ for one point $p \in U$.
:::

::: proof
Part 1. Let $\eta = \big| \oint_{\partial T} f \big|$. By @eq:cint-four-triangles one of the four triangles, call it $T_1$, has $\big| \oint_{\partial T_1} f \big| \ge \eta / 4$. Repeat with $T_1$ in place of $T$, and so on. This gives nested triangles $T \supseteq T_1 \supseteq T_2 \supseteq \cdots$ with
$$ \Big| \oint_{\partial T_n} f(z) \, dz \Big| \ge \frac{\eta}{4^n} , \qquad \operatorname{diam} T_n = \frac{d}{2^n} , \qquad L(\partial T_n) = \frac{\ell}{2^n} . $$
The sets $T_n$ are closed, not empty and nested, and their diameters tend to $0$. Since $\mathbb{C}$ is complete, by @thm:cmpl-cantor-intersection they have exactly one point $z_0$ in common, and $z_0 \in T \subseteq U$.

The function $f$ has a complex derivative at $z_0$. So
$$ f(z) = f(z_0) + f'(z_0)(z - z_0) + \varepsilon(z)(z - z_0) , $$
where $\varepsilon(z) \to 0$ as $z \to z_0$. The linear function $f(z_0) + f'(z_0)(z - z_0)$ has a primitive, a polynomial of degree $2$. Its integral along the closed curve $\partial T_n$ is $0$ by @thm:cint-primitive-integral. For $z \in \partial T_n$ we have $|z - z_0| \le \operatorname{diam} T_n$, since $z_0 \in T_n$. Let $\varepsilon_n = \sup_{z \in T_n} |\varepsilon(z)|$. The length estimate gives
$$ \frac{\eta}{4^n} \le \Big| \oint_{\partial T_n} \varepsilon(z)(z - z_0) \, dz \Big| \le \varepsilon_n \, \frac{d}{2^n} \, \frac{\ell}{2^n} . $$
So $\eta \le d \, \ell \, \varepsilon_n$ for each $n$. The triangles $T_n$ shrink to $z_0$, so $\varepsilon_n \to 0$, and $\eta = 0$.

Part 2. If $p \notin T$, part 1 applies to $f$ on the open set $U \setminus \{p\}$. Suppose that $p$ is a vertex, say $p = z_0$. For $0 < s < 1$ let $q = z_0 + s(z_1 - z_0)$ and $r = z_0 + s(z_2 - z_0)$. The triangle $T$ is the union of the triangles $[z_0, q, r]$, $[q, z_1, z_2]$ and $[q, z_2, r]$, and the inner sides cancel as before. The last two triangles do not contain $p$, so their integrals are $0$. The first one has the perimeter $s \ell$. Let $M$ be the maximum of $|f|$ on $T$. Then
$$ \Big| \oint_{\partial T} f(z) \, dz \Big| = \Big| \oint_{[z_0, q, r, z_0]} f(z) \, dz \Big| \le M s \ell , $$
for every $s > 0$, and so the integral is $0$. If $p$ lies in $T$ but is no vertex, the segments from $p$ to the three vertices cut $T$ into three triangles with the vertex $p$. Some of them may be segments. Their boundaries add up to $\partial T$, and each has the integral $0$.
:::

@fig:cint-goursat shows the nested triangles. Only $f'(z_0)$ at the one point $z_0$ enters the estimate, but $z_0$ is not known in advance.

::: figure fig:cint-goursat {fig=n5-cint-goursat width=0.55}
Four steps of the subdivision in the proof of @thm:cint-goursat, for the triangle with the vertices $0$, $4$ and $1 + 3i$. At each step the triangle is cut into four by the segments between the midpoints of its sides, and one of the four is kept. The kept triangles $T_1, \dots, T_4$ are shaded darker and darker. The perimeter of $T_4$ is $\frac{1}{16}$ of the perimeter $4 + \sqrt{10} + \sqrt{18} \approx 11.405$ of $T$.
:::

## Rectangles and other shapes

The same proof works for rectangles. A rectangle with sides parallel to the axes is cut into four rectangles by the lines through its centre, and the boundary integrals add up as in @eq:cint-four-triangles. @exr:cint-goursat-rectangle asks for the details. This form is the one in Goursat's paper and in Mathlib.

The theorem fails for functions with no complex derivative. For $f(z) = \bar z$ and the triangle $T$ with the vertices $0$, $1$ and $i$, a computation along the three sides gives $\oint_{\partial T} \bar z \, dz = i$, which is $2i$ times the area of $T$. @exr:cint-conjugate-area explains the factor $2i$ with Green's theorem.

::: check chk:cint-goursat
1. In the proof of part 1, why is $|z - z_0| \le \operatorname{diam} T_n$ for $z \in \partial T_n$?
2. Compute $\oint_{\partial T} z^2 \, dz$ for the triangle with the vertices $0$, $1$ and $i$, once by Goursat's theorem and once by a primitive.
3. Where does the proof of part 1 use that $T \subseteq U$, and not only $\partial T \subseteq U$?
:::
