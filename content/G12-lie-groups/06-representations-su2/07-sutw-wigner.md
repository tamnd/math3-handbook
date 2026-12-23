---
title: Matrices of rotations
---

::: definition def:sutw-wigner (Wigner matrix) {lean="none: the definition uses the representations V_m of SU(2), which this library has not defined yet"}
The **Wigner matrix** $D^m(g)$ is the matrix of $g \in SU(2)$ on $V_m$ in the basis $p_0, \dots, p_m$ of @eq:sutw-basis, with rows and columns numbered from $0$:
$$ gp_k = \sum_{j=0}^m D^m_{jk}(g) \, p_j . $$ {#eq:sutw-wigner}
:::

So $D^m(gh) = D^m(g)D^m(h)$, and $D^m(g)$ is unitary (@prop:sutw-scalar-product). By @ex:sutw-small $D^1(g) = g$. By @eq:sutw-torus-action $D^m(d(t))$ is diagonal with the entries $e^{i(m-2j)t}$. The product $d(\alpha/2)\,r(\beta)\,d(\gamma/2)$ has $a = e^{i(\alpha+\gamma)/2}\cos\frac\beta2$ and $b = -e^{i(\alpha-\gamma)/2}\sin\frac\beta2$. So each $g$ has this form with $0 \le \beta \le \pi$ and real $\alpha$ and $\gamma$. These are Euler angles of $\rho(g)$ (compare @ex:lhaa-euler). Hence $D^m_{jk}(g) = e^{i(m-2j)\alpha/2}\,D^m_{jk}(r(\beta))\,e^{i(m-2k)\gamma/2}$, and only the turns $r(\beta)$ about the $y$-axis need work.

::: theorem thm:sutw-wigner-formula (The entries) {lean="none: the statement uses Wigner matrices, which this library has not defined yet"}
For $g$ as in @eq:sutw-element
$$ D^m_{jk}(g) = \sqrt{(m-j)!\,j!\,(m-k)!\,k!} \; \sum_s \frac{a^{m-k-s}\,(-\bar b)^s\,\bar a^{\,j-s}\,b^{k-j+s}}{(m-k-s)!\;s!\;(j-s)!\;(k-j+s)!} , $$ {#eq:sutw-wigner-formula}
where $s$ runs over the integers for which no factorial has a negative argument. For $r(\beta)$ put $a = \cos\frac\beta2$ and $b = -\sin\frac\beta2$.
:::

::: proof
Write $u = -z_1$. By @eq:sutw-action $g$ replaces $z_2$ by $az_2 - \bar bu$ and $u$ by $bz_2 + \bar au$. So
$$ gp_k = \frac{(az_2 - \bar bu)^{m-k}(bz_2 + \bar au)^k}{\sqrt{(m-k)!\,k!}} . $$
We take $u$ from $s$ factors of the first power and from $j - s$ factors of the second. So the coefficient of $z_2^{m-j}u^j$ in the numerator is $\sum_s \binom{m-k}{s}\binom{k}{j-s}\,a^{m-k-s}(-\bar b)^s\,b^{k-j+s}\,\bar a^{\,j-s}$. As $z_2^{m-j}u^j = \sqrt{(m-j)!\,j!}\,p_j$, this gives @eq:sutw-wigner-formula.
:::

The matrices $D^m(r(\beta))$ are real, so they are orthogonal. For the turn by $90^\circ$ and $m = 4$
$$ D^4\big( r(\tfrac\pi2) \big) = \begin{pmatrix} \frac14 & -\frac12 & \frac{\sqrt6}4 & -\frac12 & \frac14 \\ \frac12 & -\frac12 & 0 & \frac12 & -\frac12 \\ \frac{\sqrt6}4 & 0 & -\frac12 & 0 & \frac{\sqrt6}4 \\ \frac12 & \frac12 & 0 & -\frac12 & -\frac12 \\ \frac14 & \frac12 & \frac{\sqrt6}4 & \frac12 & \frac14 \end{pmatrix} . $$ {#eq:sutw-ninety}

## The middle entries

The Legendre polynomial of degree $l$ is $P_l(x) = \frac{1}{2^l\,l!}\,\frac{d^l}{dx^l}(x^2 - 1)^l$. So $P_0 = 1$, $P_1 = x$ and $P_2 = \frac12(3x^2 - 1)$.

::: proposition prop:sutw-middle (Middle entries) {lean="none: the statement uses Wigner matrices, which this library has not defined yet"}
1. $D^{2l}_{ll}(r(\beta)) = P_l(\cos\beta)$.
2. The function $P_l(z)$ on $S^2$ is in $\mathcal{H}_l$, and up to a factor it is the only element of $\mathcal{H}_l$ that all turns about the $z$-axis keep.
:::

::: proof
*Part 1.* Let $x = \cos\beta$, so $\cos^2\frac\beta2 = \frac{1+x}2$ and $\sin^2\frac\beta2 = \frac{1-x}2$. For $m = 2l$ and $j = k = l$ the formula is
$$ D^{2l}_{ll}(r(\beta)) = \frac{1}{2^l} \sum_{s=0}^l \binom ls^2 (x+1)^{l-s}(x-1)^s . $$
The product rule for the $l$-th derivative of $(x-1)^l(x+1)^l$ gives the same sum for $P_l(x)$.

*Part 2.* Let $\mathbf{e}_3 = (0, 0, 1)$ and define $f_j(\rho(g)\mathbf{e}_3) = \overline{D^{2l}_{jl}(g)}$ for $j = 0, \dots, 2l$. The rotations that keep $\mathbf{e}_3$ come from the $d(t)$. They act on $p_l$ by $1$, so the column $l$ of $D^{2l}(g\,d(t))$ is that of $D^{2l}(g)$, and $f_j$ is well defined. For $h \in SU(2)$ we have $D^{2l}(h^{-1}g) = D^{2l}(h)^*D^{2l}(g)$, so $hf_j = \sum_k D^{2l}_{kj}(h)f_k$. Hence $p_j \mapsto f_j$ is a $G$-map from $V_{2l}$ to the continuous functions on $S^2$. It is not $0$, because $f_l(\mathbf{e}_3) = 1$. So its image is isomorphic to $V_{2l}$. By @lem:sutw-orthogonal it is orthogonal to $\mathcal{H}_k$ for $k \ne l$, and by @thm:sutw-harmonics it is in $\mathcal{H}_l$. The function $f_l$ corresponds to $p_l$, so the turns about the $z$-axis keep it. At the height $z = \cos\beta$ its value is $P_l(z)$, by part 1, because the angles $\alpha$ and $\gamma$ do not change a middle entry. The weight $0$ occurs once in $V_{2l}$, so it is the only one.
:::

::: example ex:sutw-ninety (The turn by $90^\circ$ on $\mathcal{H}_2$)
The middle entry of the $5 \times 5$ matrix is $P_2(0) = -\frac12$. We check it with polynomials. The turn takes $2z^2 - x^2 - y^2$ to $2x^2 - y^2 - z^2 = -\frac12(2z^2 - x^2 - y^2) + \frac32(x^2 - y^2)$. @fig:sutw-wigner shows the entries for all angles.
:::

::: figure fig:sutw-wigner {fig=g12-sutw-wigner width=1.0}
Entries of $D^4(r(\beta))$ for $0 \le \beta \le \pi$. Left: the row $j = 0$, for $k = 0, \dots, 4$. Right: the middle row $j = 2$. Its entry for $k = 2$ is $P_2(\cos\beta)$, with the value $-\frac12$ at $\beta = 90^\circ$ (dot). The dashed curves belong to $k = 3$ and $k = 4$. On the right the curves for $k = 0$ and $k = 4$ are equal.
:::

::: pitfall pit:sutw-conventions (Tables from other books)
Before you use a printed table, test it on $m = 1$. Books differ in the order and the signs of the basis vectors, and in the direction of the turn. Each change replaces $D^m$ by another matrix, often by its transpose.
:::

::: check chk:sutw-wigner
1. Compute $D^2_{11}(r(\beta))$ from @eq:sutw-wigner-formula and from @prop:sutw-middle.
2. Which entries of $D^m(r(\beta))$ are not $0$ at $\beta = 0$, and which at $\beta = \pi$?
3. What is $\chi_m(g)$ in terms of $D^m(g)$? Test it for $m = 4$ and the turn by $90^\circ$ about the $y$-axis.
:::
