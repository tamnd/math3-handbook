---
title: Lattices up to scaling and the modular group
---

Two lattices $\Lambda$ and $c\Lambda$ with $c \ne 0$ give the same theory: $z \mapsto cz$ maps one torus onto the other and carries elliptic functions to elliptic functions. This section describes the lattices up to such a scaling. The answer is a quotient of the upper half plane by a group of Möbius maps, and the function $j$ on it.

## Scaling

Each term of @eq:ell-wp and @eq:ell-eisenstein scales in a simple way. For $c \ne 0$,
$$ \begin{gathered} \wp(cz; c\Lambda) = c^{-2} \wp(z; \Lambda) , \qquad G_k(c\Lambda) = c^{-k} G_k(\Lambda) , \\ g_2(c\Lambda) = c^{-4} g_2(\Lambda) , \qquad g_3(c\Lambda) = c^{-6} g_3(\Lambda) . \end{gathered} $$ {#eq:ell-scaling}
We call $\Lambda$ and $c\Lambda$ *similar*. Every lattice $\mathbb{Z}\omega_1 + \mathbb{Z}\omega_2$ is similar to $\omega_1^{-1} \Lambda = \mathbb{Z} + \mathbb{Z} \tau$ with $\tau = \omega_2/\omega_1$. If $\operatorname{Im} \tau < 0$, we exchange $\omega_1$ and $\omega_2$. So we may take $\tau$ in the upper half plane $\mathbb{H} = \{ \tau : \operatorname{Im} \tau > 0 \}$, and we write $\Lambda_\tau = \mathbb{Z} + \mathbb{Z}\tau$.

Different $\tau$ can give similar lattices, because a lattice has many bases. For example $\Lambda_{\tau + 1} = \Lambda_\tau$ and $\Lambda_{-1/\tau} = \tau^{-1} \Lambda_\tau$.

::: definition def:ell-modular-group (Modular group)
The **modular group** $\mathrm{SL}_2(\mathbb{Z})$ is the group of $2 \times 2$ matrices $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ with integer entries and $ad - bc = 1$. It acts on $\mathbb{H}$ by the Möbius maps (@def:conf-mobius)
$$ g \tau = \frac{a \tau + b}{c \tau + d} , \qquad \operatorname{Im} (g\tau) = \frac{\operatorname{Im} \tau}{|c\tau + d|^2} . $$ {#eq:ell-modular-action}
:::

::: lean def:ell-modular-group
:::

The formula for the imaginary part follows from $\operatorname{Im} \frac{a\tau + b}{c\tau + d} = \frac{\operatorname{Im}((a\tau + b)(c\bar\tau + d))}{|c\tau + d|^2}$ and $ad - bc = 1$. So $g$ maps $\mathbb{H}$ into itself, and by @thm:conf-mobius-group the action respects products. The matrices $\pm I$ act as the identity. Two elements play a special part:
$$ T = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} , \quad T\tau = \tau + 1 , \qquad S = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} , \quad S\tau = -\frac{1}{\tau} . $$

::: proposition prop:ell-similar-lattices (Similar lattices) {lean="none: needs a change between the bases of two lattices with the sign of the determinant; the proof is long"}
For $\tau, \tau' \in \mathbb{H}$, the lattices $\Lambda_\tau$ and $\Lambda_{\tau'}$ are similar if and only if $\tau' = g\tau$ for some $g \in \mathrm{SL}_2(\mathbb{Z})$.
:::

::: proof
Let $\tau' = g\tau$. Then $(c\tau + d) \Lambda_{\tau'} = \mathbb{Z}(a\tau + b) + \mathbb{Z}(c\tau + d)$. The matrix $g$ is invertible over $\mathbb{Z}$, so this is $\Lambda_\tau$.

Conversely let $\Lambda_{\tau'} = \lambda \Lambda_\tau$. Then $\lambda \tau$ and $\lambda$ are integer combinations of $\tau'$ and $1$, and the reverse holds too. So $\lambda\tau = a \tau' + b$ and $\lambda = c\tau' + d$ with an integer matrix that is invertible over $\mathbb{Z}$, and its determinant is $\pm 1$. Then $\tau = h\tau'$ with $h = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$, and the computation of @eq:ell-modular-action gives $\operatorname{Im} \tau = (ad - bc) \operatorname{Im} \tau' / |c\tau' + d|^2$. Both imaginary parts are positive, so $ad - bc = 1$, and $\tau' = h^{-1} \tau$.
:::

## The fundamental domain

The next result picks one representative of each lattice up to similarity, apart from boundary points.

::: proposition prop:ell-fundamental-domain (Fundamental domain)
Let $F = \{ \tau \in \mathbb{H} : |\operatorname{Re} \tau| \le \frac12, \ |\tau| \ge 1 \}$. Every $\tau \in \mathbb{H}$ is equivalent under $\mathrm{SL}_2(\mathbb{Z})$ to a point of $F$. Two distinct points of $F$ are equivalent only if they lie on the boundary of $F$, and then they are related by $T^{\pm 1}$ or by $S$.
:::

::: proof
We prove the first claim, with $g$ in the subgroup $G$ that $S$ and $T$ generate. Fix $\tau$. For each $y > 0$ only finitely many pairs of integers $(c, d)$ satisfy $|c\tau + d| \le y$, since $\Lambda_\tau$ has finitely many points in each disc. By @eq:ell-modular-action, the values $\operatorname{Im}(g\tau) \ge \operatorname{Im}\tau$ for $g \in G$ come from finitely many pairs $(c, d)$, so they form a finite set. So there is $g \in G$ for which $\operatorname{Im}(g\tau)$ is largest. A power of $T$ does not change the imaginary part, so we may take $\tau' = g\tau$ with $|\operatorname{Re}\tau'| \le \frac12$. If $|\tau'| < 1$, then $\operatorname{Im}(S\tau') = \operatorname{Im}\tau' / |\tau'|^2 > \operatorname{Im}\tau'$, which contradicts the choice of $g$. So $\tau' \in F$.

The proof of the second claim compares $\operatorname{Im}(g\tau)$ and $\operatorname{Im}\tau$ for $\tau$ and $g\tau$ in $F$, and goes through the few possible values of $c$ [@serre1973, Chapter VII].
:::

::: lean prop:ell-fundamental-domain
:::

@fig:ell-fundamental-domain shows $F$ and three of its images. The images of $F$ under the whole group cover $\mathbb{H}$ without overlaps, apart from boundaries. A consequence of the proof of the second claim is that $S$ and $T$ generate $\mathrm{SL}_2(\mathbb{Z})$ up to the sign $\pm I$.

::: figure fig:ell-fundamental-domain {fig=n5-ell-fundamental-domain width=0.75}
The fundamental domain $F$ of the modular group, with its images $T(F) = F + 1$ and $T^{-1}(F) = F - 1$ and the image $S(F)$ inside the unit circle. The marked points are $i$, which $S$ fixes, and $\rho = e^{2\pi i/3}$, which $ST$ fixes.
:::

## The j-invariant

A function of lattices that does not change under scaling is a function on $\mathbb{H}$ that is invariant under the modular group. By @eq:ell-scaling the quotient $g_2^3 / (g_2^3 - 27 g_3^2)$ is such a function, since both terms scale by $c^{-12}$.

::: definition def:ell-j-invariant (The j-invariant)
The **j-invariant** of a lattice $\Lambda$ is
$$ j(\Lambda) = 1728 \, \frac{g_2^3}{g_2^3 - 27 g_3^2} , $$ {#eq:ell-j}
and we write $j(\tau) = j(\Lambda_\tau)$ for $\tau \in \mathbb{H}$.
:::

::: lean def:ell-j-invariant
:::

The denominator is not $0$ by @prop:ell-distinct-roots. So $j(c\Lambda) = j(\Lambda)$, and $j(g\tau) = j(\tau)$ for $g \in \mathrm{SL}_2(\mathbb{Z})$ by @prop:ell-similar-lattices. The function $j$ is holomorphic on $\mathbb{H}$. The series $G_k(\tau) = \sum (m + n\tau)^{-k}$ converge uniformly on each compact set in $\mathbb{H}$, because the height @eq:ell-height of $\Lambda_\tau$ has a positive lower bound there. By @thm:cif-weierstrass the sums are holomorphic.

Two values follow from symmetry. The square lattice satisfies $i \Lambda_i = \Lambda_i$, so $G_6(i) = i^{-6} G_6(i) = -G_6(i)$, and $g_3 = 0$. So $j(i) = 1728$. For $\rho = e^{2\pi i/3}$, $\rho \Lambda_\rho = \Lambda_\rho$, so $G_4(\rho) = \rho^{-4} G_4(\rho)$ with $\rho^{-4} = \rho^2 \ne 1$, and $g_2 = 0$. So $j(\rho) = 0$.

::: theorem thm:ell-uniformization (Every elliptic curve comes from a lattice) {lean="none: the surjectivity of the modular function j is not in Mathlib; the proof is long"}
The function $j$ maps $\mathbb{H}$ onto $\mathbb{C}$, and $j(\tau) = j(\tau')$ if and only if $\tau' = g\tau$ for some $g \in \mathrm{SL}_2(\mathbb{Z})$. For all $g_2, g_3 \in \mathbb{C}$ with $g_2^3 - 27 g_3^2 \ne 0$ there is a lattice with the invariants $g_2$ and $g_3$.
:::

We do not prove that $j$ is onto and has the stated fibres. The proof counts the zeros of $j - w$ in $F$ with the argument principle, along the boundary of $F$ cut at a large height [@serre1973, Chapter VII]. The last claim follows from the first. Take $\tau$ with $j(\tau) = 1728 g_2^3 / (g_2^3 - 27 g_3^2)$. If $g_2 \ne 0$ and $g_3 \ne 0$, choose $c$ with $g_2(c\Lambda_\tau) = g_2$ by @eq:ell-scaling. Equal $j$ then gives $g_3(c\Lambda_\tau)^2 = g_3^2$, and replacing $c$ by $ic$ changes the sign of $g_3$ but not $g_2$. The cases $g_2 = 0$ or $g_3 = 0$ are similar.

So the elliptic curves over $\mathbb{C}$ of @def:ell-elliptic-curve are exactly the tori $\mathbb{C}/\Lambda$, and two of them are isomorphic exactly when their $j$-invariants agree.

::: check chk:ell-modular
(a) Find a point of $F$ equivalent to $\tau = \frac{1 + i}{2}$, and give $j(\frac{1 + i}{2})$. (b) Show that $\Lambda_{\tau + 1} = \Lambda_\tau$ without @prop:ell-similar-lattices. (c) Which point of $F$ is equivalent to $\tau = 5 + 3i$?
:::
