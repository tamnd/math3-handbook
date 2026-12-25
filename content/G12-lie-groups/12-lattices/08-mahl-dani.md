---
title: Orbits and approximation by fractions
---

How well can a real number $\alpha$ be approximated by fractions $p/q$? A good measure is $q\,|q\alpha - p| = q^2\,|\alpha - p/q|$. Let $\lVert x \rVert$ be the distance from the real number $x$ to the nearest integer, and let
$$ c(\alpha) = \inf_{q \ge 1} q\,\lVert q\alpha \rVert . $$ {#eq:mahl-bad}
The number $\alpha$ is called *badly approximable* if $c(\alpha) > 0$. A rational number has $c(\alpha) = 0$, since $\lVert q\alpha \rVert = 0$ for its denominator $q$. This section turns the question into one about an orbit in $X_2$. Let
$$ \Lambda_\alpha = \begin{pmatrix} 1 & \alpha \\ 0 & 1 \end{pmatrix}\mathbb{Z}^2 = \{ (q\alpha - p, \, q) : p, q \in \mathbb{Z} \} , \qquad g_t = \begin{pmatrix} e^t & 0 \\ 0 & e^{-t} \end{pmatrix} . $$ {#eq:mahl-alpha-lattice}
For growing $t$ the matrix $g_t$ makes the first coordinate, the error of the fraction, longer. It makes the second coordinate, the denominator, shorter. A good fraction $p/q$ is a vector that is short at a certain time.

::: proposition prop:mahl-dirichlet (Dirichlet's theorem)
For each irrational number $\alpha$ there are infinitely many $q \ge 1$ with $q\,\lVert q\alpha \rVert \le 1/\sqrt3$.
:::

::: proof
Let $t > 1$. By @cor:mahl-hermite the lattice $g_t\Lambda_\alpha$ has a nonzero vector $(e^tx, e^{-t}q)$ with $x = q\alpha - p$ and $e^{2t}x^2 + e^{-2t}q^2 \le 2/\sqrt3$. If $q = 0$, then $|x| \ge 1$, which is false because $e^2 > 2/\sqrt3$. So we can take $q \ge 1$. By the inequality between the arithmetic and the geometric mean, $2q|x| \le 2/\sqrt3$. Moreover, $0 < |x| < 2e^{-t}$. If $t$ is large, then this $|x|$ is smaller than the finitely many numbers $\lVert q'\alpha \rVert$ of any finite set of $q'$. So we find new numbers $q$ again and again.
:::

::: lean prop:mahl-dirichlet
:::

::: theorem thm:mahl-dani (Bounded orbits) {lean="none: not in Mathlib"}
Let $\alpha$ be a real number.

1. $\inf_{t \ge 0} \ell(g_t\Lambda_\alpha) = \sqrt{2c(\alpha)}$.
2. The orbit $\{ g_t\Lambda_\alpha : t \ge 0 \}$ has a compact closure in $X_2$ if and only if $\alpha$ is badly approximable.
3. If $\alpha$ is rational, then $\ell(g_t\Lambda_\alpha) \to 0$ for $t \to \infty$. If $\alpha$ is irrational, then $\ell(g_t\Lambda_\alpha) \ge 1$ for arbitrarily large $t$.
:::

::: proof
1\. Let $v = (x, q) \in \Lambda_\alpha$ be a nonzero vector, and let $q \ge 0$. For $q = 0$ we have $|g_tv| \ge e^t \ge 1$. For $q \ge 1$ we have $|x| \ge \lVert q\alpha \rVert$ and
$$ |g_tv|^2 = e^{2t}x^2 + e^{-2t}q^2 \ge 2q|x| \ge 2c(\alpha) . $$ {#eq:mahl-am-gm}
Also $2c(\alpha) \le 2\lVert \alpha \rVert \le 1$. So $\ell(g_t\Lambda_\alpha)^2 \ge 2c(\alpha)$ for $t \ge 0$.

Conversely, let $q \ge 1$, and choose $p$ with $|x| = \lVert q\alpha \rVert$. If $x = 0$, then $|g_tv| = e^{-t}q \to 0$ and $c(\alpha) = 0$. If $x \ne 0$, then $|x| \le \frac12 < q$, so there is $t > 0$ with $e^{2t} = q/|x|$. For this $t$ the first inequality of @eq:mahl-am-gm is an equality, and $|g_tv|^2 = 2q\,\lVert q\alpha \rVert$. The infimum over $q$ gives part 1.

2\. By @thm:mahl-mahler the closure is compact if and only if the infimum in part 1 is positive.

3\. The first sentence is the case $x = 0$ of part 1. Let $\alpha$ be irrational. No nonzero vector of $\Lambda_\alpha$ has $x = 0$, so $|g_tv| \to \infty$ for each of them. Hence the shortest vector must change again and again. At a time of change two independent vectors $v, w$ are both shortest, so $\ell(g_t\Lambda_\alpha)^2 = |g_tv||g_tw| \ge |\det(v, w)| \ge 1$.
:::

Part 2 is due to Dani [@dani1985], who treats matrices in place of the number $\alpha$. In words, the approximation of $\alpha$ is an excursion of the orbit into the cusp, and a fraction with a small $q\,\lVert q\alpha \rVert$ is one excursion.

::: example ex:mahl-golden (The golden number)
Let $\varphi = \frac{1 + \sqrt5}{2}$, and let $p$ be the integer nearest to $q\varphi$, with $x = q\varphi - p$. The integer $p^2 - pq - q^2 = (p - q\varphi)(p + q/\varphi)$ is not $0$. Since $\varphi + 1/\varphi = \sqrt5$, the second factor is $q\sqrt5 - x$. So
$$ q|x| \ge \frac{q}{q\sqrt5 + |x|} \ge \frac{1}{\sqrt5 + 1/(2q)} . $$ {#eq:mahl-golden}
For $q \ge 2$ this is at least $0.402$. For $q = 1$ we have $\lVert \varphi \rVert = 2 - \varphi = \varphi^{-2} \approx 0.382$, which is smaller. Hence $c(\varphi) = \varphi^{-2}$, and the shortest vector on the whole orbit has the length $\sqrt2/\varphi \approx 0.8740$. The orbit has it at $t = \log\varphi \approx 0.481$, with the fraction $2/1$.
:::

::: example ex:mahl-pi (The number $\pi$ and a rational number)
For $\alpha = \pi$ the fraction $\frac{22}{7}$ gives $2 \cdot 7 \cdot |7\pi - 22| \approx 0.1239$, so the orbit has a vector of length $0.3520$ at the time $t = 3.34$. The fraction $\frac{355}{113}$ gives a vector of length $0.0825$ at the time $t = 7.57$. These are two excursions into the cusp (@fig:mahl-dani). By @eq:mahl-short a random lattice has a vector so short only with the probability $0.0065$.

For $\alpha = \frac27$ the vector with $q = 7$ and $x = 0$ has the length $7e^{-t}$. The orbit goes into the cusp and does not come back.
:::

::: figure fig:mahl-dani {fig=g12-mahl-dani width=0.95}
The length of a shortest vector of $g_t\Lambda_\alpha$ for three numbers $\alpha$. For the golden number it stays above $0.874$ (dashed). For $\pi$ the fractions $22/7$ and $355/113$ give the two low minima. For $2/7$ the length tends to $0$.
:::

The picture does not decide whether $\pi$ is badly approximable, because it shows only a finite part of the orbit. A quadratic irrational number such as $\sqrt2$ is badly approximable, and the reason is a compact orbit (@exr:mahl-quadratic).

::: check chk:mahl-dani
1. Compute $\ell(\Lambda_{1/2})$, and find the limit of $e^t\,\ell(g_t\Lambda_{1/2})$ for $t \to \infty$.
2. Show that $\alpha$ is badly approximable if and only if $\alpha + 1$ is, and that then $c(\alpha + 1) = c(\alpha)$.
3. Why does the orbit for $t \to -\infty$ give no information on $\alpha$?
:::
