---
title: Integer points on a circle
---

## A theorem without a surface measure

On the torus $\mathbb{T}^2$ the transform of a function lives on $\mathbb{Z}^2$, and a circle contains only finitely many points of $\mathbb{Z}^2$. So restriction to a circle is defined for every integrable function. The question is if the constant depends on the circle. Its dual form is a bound for trigonometric polynomials whose frequencies lie on one circle.

::: theorem thm:hrs-zygmund (Zygmund's theorem) {lean="none: new; Mathlib has no bound of the L4 norm of trigonometric polynomials"}
Let $\Lambda \subset \mathbb{Z}^2$ be a finite set that lies on one circle of $\mathbb{R}^2$, with any center and any radius. Let $P(x) = \sum_{k \in \Lambda} c_k e^{2\pi i k \cdot x}$ with $c_k \in \mathbb{C}$. Then
$$ \lVert P \rVert_{L^4(\mathbb{T}^2)} \le 3^{1/4} \, \lVert P \rVert_{L^2(\mathbb{T}^2)} . $$ {#eq:hrs-zygmund}
:::

The constant is the same for all circles. The proof is the one of Section 11.6 with sums in place of integrals. We take the square of $P$. Then we count the ways to write a point as a sum of two points of the circle.

::: proof thm:hrs-zygmund
Let $z$ be the center of the circle, $\Lambda$ all integer points on it, with $c_k = 0$ for the new points, and $A = \sum_k |c_k|^2 = \lVert P \rVert_2^2$. The function $P^2$ has the coefficients $b_m = \sum_{k + l = m} c_k c_l$. So Parseval's theorem gives
$$ \lVert P \rVert_4^4 = \lVert P^2 \rVert_2^2 = \sum_{m} |b_m|^2 , \qquad b_m = \sum_{k + l = m} c_k c_l \quad (k, l \in \Lambda) . $$ {#eq:hrs-energy}

*Sums $m \ne 2z$.* Suppose that $k + l = m$ with $k, l \in \Lambda$. Then $k$ lies on the circle, and also on its image under $\xi \mapsto m - \xi$. This is a circle with the same radius and the center $m - z \ne z$. Two different circles have at most two common points. If $k$ is one of them, $l = m - k$ is the other one or equal to $k$. So $b_m$ is $0$, or $2 c_k c_l$ with $k \ne l$, or $c_k^2$. Hence
$$ \sum_{m \ne 2z} |b_m|^2 \le \sum_{\{k, l\}, \, k \ne l} 4 |c_k|^2 |c_l|^2 + \sum_k |c_k|^4 = 2 \sum_{k \ne l} |c_k|^2 |c_l|^2 + \sum_k |c_k|^4 \le 2A^2 . $$

*The sum $m = 2z$.* Now $l = 2z - k$ is the point opposite to $k$. By the Cauchy-Schwarz inequality $|b_{2z}| \le \sum_k |c_k| |c_{2z - k}| \le A$. Altogether $\lVert P \rVert_4^4 \le 3A^2$.
:::

::: example ex:hrs-circle-five (The circle $|k| = 5$)
The circle $|k| = 5$ has the $12$ integer points $(\pm 5, 0)$, $(0, \pm 5)$, $(\pm 3, \pm 4)$ and $(\pm 4, \pm 3)$. Let all coefficients be $1$, so $\lVert P \rVert_2^2 = 12$. The $144$ ordered pairs $(k, l)$ give $73$ different sums $m$. For $60$ of them $b_m = 2$, for the $12$ sums $2k$ we have $b_m = 1$, and $b_0 = 12$. So
$$ \lVert P \rVert_4^4 = 60 \cdot 4 + 12 \cdot 1 + 144 = 396 , \qquad \frac{\lVert P \rVert_4^4}{\lVert P \rVert_2^4} = \frac{396}{144} = 2.75 . $$
@fig:hrs-circle shows the points and two kinds of sums.
:::

::: figure fig:hrs-circle {fig=n13-hrs-circle width=0.95}
The $12$ integer points on $|k| = 5$. Left: the point $m = (7, 1)$ is the sum of only one pair of them. At these two points the circle meets the dashed circle with the same radius and the center $m$. Right: six chords through the center join the pairs with the sum $0$.
:::

If all $N$ integer points of a circle around $0$ have the coefficient $1$, the fourth power of the ratio is $3 - \frac3N$ (@exr:hrs-equal). There are circles with arbitrarily large $N$. For example, the circle $|k|^2 = 5^j$ has $4(j + 1)$ integer points. So the number $3$ in @eq:hrs-zygmund cannot be replaced by a smaller one.

By duality the theorem is a restriction theorem. For $f \in L^{4/3}(\mathbb{T}^2)$ and each $\rho > 0$
$$ \Big( \sum_{|k| = \rho} |\hat f(k)|^2 \Big)^{1/2} \le 3^{1/4} \, \lVert f \rVert_{4/3} . $$ {#eq:hrs-zygmund-dual}
To see this, let $P$ be the polynomial with the coefficients $\hat f(k)$ on the circle. The left side squared is $\int f \overline P$, which is at most $\lVert f \rVert_{4/3} \lVert P \rVert_4$. In $\mathbb{R}^2$ the exponent $\frac43$ is not allowed. The torus is compact, so there is no loss at infinity. The circle in $\mathbb{Z}^2$ has no arcs that shrink to a point, and the test functions of Section 11.3 are missing.

## What is open

::: remark rem:hrs-conjectures (Three statements beyond this chapter) {lean="none: open statements or statements without proof here"}
1. The *restriction conjecture* for the unit sphere says that $\lVert \hat f \rVert_{L^q(\sigma)} \le C \lVert f \rVert_p$ holds if $p < \frac{2n}{n+1}$ and $\frac{n+1}{p'} \le \frac{n-1}{q}$. These are the two conditions of Section 11.3. For $n = 2$ this is @thm:hrs-plane. For $n \ge 3$ no refereed proof is known as of December 2026. By @eq:hrs-dual-bounds the case $q = 1$ says that for each $s > \frac{2n}{n-1}$ there is a constant $C$ with
$$ \lVert Eg \rVert_{L^s(\mathbb{R}^n)} \le C \, \lVert g \rVert_{L^\infty(\sigma)} \qquad (g \in L^\infty(\sigma)) . $$ {#eq:hrs-restriction-conjecture}
For $n = 3$ this is the range $s > 3$. Section 11.4 gives $s \ge 4$, and Guth proved it for $s > 3.25$ [@guth2016]. A preprint of Wang and Wu proves it for $s > \frac{22}{7}$ [@wangwu2024]. A preprint of OpenAI, dated September 24, 2026, claims the conjecture for $n = 3$ in the case $q = p < \frac32$, and this includes the whole range $s > 3$ here [@openai2026ag]. Its main theorem does not state the pairs with $q > p$, and this chapter does not use it.
2. The *Bochner-Riesz conjecture* says that $B_1^a$ is bounded on $L^p(\mathbb{R}^n)$, $n \ge 2$, if $a > \max(a(p), 0)$ and $1 \le p \le \infty$. For $n = 2$ Carleson and Sjölin proved it [@carlesonsjolin1972]. For $n \ge 3$ no refereed proof is known as of December 2026. A preprint of OpenAI, dated September 24, 2026, claims a proof for $n = 3$ [@openai2026ah], and this chapter does not use it.
3. *Decoupling* is a theorem of Bourgain and Demeter [@bourgaindemeter2015]. Let $S$ be the unit sphere, and cut its $\delta$-neighborhood into pieces $\tau$ of diameter about $\delta^{1/2}$. Let $\hat f$ live in the neighborhood, and let $f_\tau$ be the part of $f$ with the transform in $\tau$. Then for $2 \le s \le \frac{2(n+1)}{n-1}$ and every $\varepsilon > 0$
$$ \lVert f \rVert_s \le C_\varepsilon \, \delta^{-\varepsilon} \, \Big( \sum_\tau \lVert f_\tau \rVert_s^2 \Big)^{1/2} . $$ {#eq:hrs-decoupling}
:::

A preprint of OpenAI, dated October 25, 2026, claims a proof of the Bochner-Riesz conjecture for every $n \ge 2$ [@openai2026aj]. It also claims a proof of the restriction conjecture for every $n \ge 2$, except for the pairs with $\frac{n+1}{p'} = \frac{n-1}{q}$. This includes @eq:hrs-restriction-conjecture. The preprint is not refereed at the time of writing, and this chapter does not use it.

The upper limit of $s$ in @eq:hrs-decoupling is the exponent of Stein and Tomas. Both the restriction conjecture and the Bochner-Riesz conjecture have consequences for thin sets that contain a line segment in each direction. Chapter 12 explains this.

::: check chk:hrs-torus
1. For which $m$ does the circle $|k| = 5$ in @ex:hrs-circle-five have $b_m = 1$, and why?
2. Let $\Lambda = \{0, 1, \dots, N-1\} \times \{0\}$, which lies on a line. How large is $\lVert P \rVert_4^4$ for $c_k = 1$, compared with $N^2$?
3. Where does the proof use that both $k$ and $l$ lie on the same circle?
:::
