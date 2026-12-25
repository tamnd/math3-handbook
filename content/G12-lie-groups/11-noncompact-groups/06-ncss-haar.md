---
title: Haar measure
---

The group $G$ is unimodular (@prop:lhaa-unimodular), so it has one Haar measure up to a positive factor, and this measure is left and right invariant. The three groups $K$, $A$ and $N$ have Haar measures of their own. We need the density that connects them with $\mu_G$.

Let $dk$ be a left Haar measure of $K$. Let $da$ and $dH$ be the Lebesgue measure of $\mathfrak{a}$, carried to $A$ by $\exp$. Let $dn$ be a Haar measure of the nilpotent group $N$, which is unimodular too.

::: theorem thm:ncss-haar (Haar measure in the factors) {lean="none: the proof needs the Iwasawa decomposition, which this library has not stated yet"}
1. A Haar measure of $G$ is given by
$$ \int_G f \, d\mu_G = \int_K \int_A \int_N f(kan) \, e^{2\rho(\log a)} \, dn \, da \, dk $$ {#eq:ncss-haar-kan}
for all Borel functions $f \ge 0$ and for all integrable $f$.
2. Let $Z(G)$ be finite. There is a constant $c > 0$ with
$$ \int_G f \, d\mu_G = c\int_K \int_{\mathfrak{a}^+} \int_K f(k_1\exp(H)k_2) \prod_{\alpha \in \Phi^+} \sinh(\alpha(H))^{m_\alpha} \, dk_1 \, dH \, dk_2 . $$ {#eq:ncss-haar-kak}
:::

For $SL(n, \mathbb{R})$ the function $e^{2\rho(\log a)}$ is the product of the numbers $a_i/a_j$ with $i < j$. This is the density of @eq:mahl-kan, where it is called $\rho(a)$.

::: proof
*Part 1.* Let $\omega$ be a left-invariant form of the highest degree on $G$. By @eq:lhaa-velocities the density of $|\omega|$ in some coordinates is the determinant of the left velocities. By @eq:ncss-moved the left velocities at $kan$ are $\operatorname{Ad}(an)^{-1}(U + H + \operatorname{Ad}(a)X)$, where $U$ and $H$ are left velocities in $K$ and $A$, and $X$ is a right velocity in $N$. As $G$ is unimodular, $|\det\operatorname{Ad}(an)^{-1}| = 1$ (@prop:lhaa-modular). The determinant of the map $(U, H, X) \mapsto U + H + \operatorname{Ad}(a)X$ is a constant times the determinant of $\operatorname{Ad}(a) = e^{\operatorname{ad}\log a}$ on $\mathfrak{n}$. This determinant is $e^{2\rho(\log a)}$. The map $(k, a, n) \mapsto kan$ is a diffeomorphism, so no set is lost.

*Part 2, the map.* Now $K$ is compact. Let $M = Z_K(\mathfrak{a})$, a closed subgroup with the Lie algebra $\mathfrak{m}$. Consider the map $F \colon K/M \times \mathfrak{a}^+ \times K \to G$ with $F(k_1M, H, k) = k_1\exp(H)k_1^{-1}k$. Let $g = F(k_1M, H, k)$. By the Cartan decomposition $g$ determines $\operatorname{Ad}(k_1)H$ and $k$, and by @cor:ncss-kak it determines $H$. If $\operatorname{Ad}(k_1')H = \operatorname{Ad}(k_1)H$, then $l = k_1^{-1}k_1'$ fixes $H$. As $H$ is regular, $\operatorname{Ad}(l)$ keeps the set $\mathfrak{a}$ of the elements of $\mathfrak{p}$ that commute with $H$. So it acts on $\mathfrak{a}$ by an element of $W$ that fixes a point of a chamber. This element is $1$, and $l \in M$. Hence $F$ is injective.

*The differential.* The space $\mathfrak{k}$ is the sum of $\mathfrak{m}$ and of the vectors $U = E + \theta E$ with $E \in \mathfrak{n}$. So $K/M$ has the dimension of $\mathfrak{n}$, and $F$ goes between manifolds of the same dimension. Move the factors along $k_1\exp(sU)$, $H + sH'$ and $\exp(sV)k$ with $V \in \mathfrak{k}$. As in @eq:ncss-moved the derivative of $F$ is, up to translations, $\operatorname{Ad}(\exp(-H))U - U + H' + \operatorname{Ad}(k_1^{-1})V$. For $E \in \mathfrak{g}_\alpha$ we have $\operatorname{Ad}(\exp(-H))E = e^{-\alpha(H)}E$ and $\operatorname{Ad}(\exp(-H))\theta E = e^{\alpha(H)}\theta E$. So
$$ \operatorname{Ad}(\exp(-H))(E + \theta E) = \cosh\alpha(H)\,(E + \theta E) - \sinh\alpha(H)\,(E - \theta E) . $$ {#eq:ncss-hyperbolic}
The part in $\mathfrak{p}$ is $-\sinh\alpha(H)(E - \theta E) + H'$, and $V$ gives only a part in $\mathfrak{k}$. So the determinant is a constant times $\prod_{\alpha \in \Phi^+}\sinh(\alpha(H))^{m_\alpha}$, up to the sign. It is not $0$ on $\mathfrak{a}^+$, and $F$ is a diffeomorphism onto an open set.

*The rest has measure $0$.* By @cor:ncss-kak a point outside the image is $k_1\exp(H)k_1^{-1}k$ with $\alpha(H) = 0$ for some $\alpha \in \Phi^+$. These points lie in the images of the finitely many manifolds $K/M \times \ker\alpha \times K$, of dimension $\dim G - 1$. They have measure $0$ (@prop:pou-mini-sard).

*The formula.* So $\int_G f \, d\mu_G$ is the integral of $f \circ F$ with this density over $K/M \times \mathfrak{a}^+ \times K$. The integrand is a function of $k_1M$, and $M$ is compact, so by @eq:lhaa-weil we can integrate over $k_1 \in K$ up to a factor. For a fixed $k_1$ put $k = k_1k_2$. This gives @eq:ncss-haar-kak.
:::

::: remark rem:ncss-other-orders (Other orders)
With $n' = ana^{-1}$ we have $dn' = e^{2\rho(\log a)} \, dn$, so for $g = kna$ the density is $1$. The group $K$ is unimodular, because $\operatorname{Ad}(K)$ is compact. So $g \mapsto g^{-1}$ keeps $\mu_G$ and the measures $dk$, $da$ and $dn$. It takes $kan$ to $n^{-1}a^{-1}k^{-1}$, so for $g = nak$ the density is $e^{-2\rho(\log a)}$.
:::

::: example ex:ncss-ball (Balls in $SL(2, \mathbb{R})$)
Here $\log a = \operatorname{diag}(t, -t)$, the only positive root is $\alpha(\log a) = 2t$, and $2\rho = \alpha$. So $d\mu_G = e^{2t} \, dk \, dt \, dx$, up to a factor. We take the factor as in @eq:mahl-hyperbolic: $K$ has mass $1$, and $d\mu_G = dk\,\frac{dx\,dy}{y^2}$ with $y = e^{-2t}$.

Let $\lVert g \rVert$ be the largest value of $|gv|$ with $|v| = 1$, and let $B_r = \{g : \log\lVert g \rVert \le r\}$. If $g = k_1\exp(H)k_2$ with $H = \operatorname{diag}(t, -t)$ and $t \ge 0$, then $\lVert g \rVert = e^t$. By part 2 the volume of $B_r$ is a constant times $\int_0^r\sinh(2t) \, dt = \sinh^2r$. The set $B_r$ consists of the $g$ that move $i$ by a distance of at most $2r$. Since $g^{-1}(i) = -x + iy$, its volume is the area of the hyperbolic disk of radius $2r$. So
$$ \mu_G(B_r) = 2\pi(\cosh 2r - 1) = 4\pi\sinh^2r . $$ {#eq:ncss-ball}
For $r = 1, 2, 3$ this is $17.36$, $165.30$ and $1261.13$. For large $r$ it grows like $\pi e^{2r}$ (@fig:ncss-volume).
:::

::: figure fig:ncss-volume {fig=g12-ncss-volume width=0.72}
The volume of the ball $B_r$ in $SL(2, \mathbb{R})$, with a logarithmic scale. The dashed line is $\pi e^{2r}$. The dotted curve is the volume $\frac43\pi r^3$ of a ball in $\mathbb{R}^3$.
:::

For a general group with finite center the density behaves like $e^{2\rho(H)}$ far away from the walls of the chamber. So the form $\rho$ gives the rate of the growth.

::: check chk:ncss-haar
1. Find $2\rho$ and both densities for $SL(2, \mathbb{C})$.
2. What does @eq:ncss-haar-kak say for a compact group $G$?
3. Why does part 2 need a finite center?
:::
