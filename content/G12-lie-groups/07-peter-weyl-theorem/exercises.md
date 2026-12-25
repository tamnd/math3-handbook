---
title: Exercises
---

::: exercise exr:pewe-circle {level=1}
Write @thm:pewe-peter-weyl, @thm:pewe-plancherel and @cor:pewe-class-functions for $G = U(1)$ as statements about functions of period $2\pi$.
:::

::: exercise exr:pewe-su2-entries {level=1}
On $SU(2)$ write $a = \cos\eta \, e^{i\xi}$ and $b = \sin\eta \, e^{i\zeta}$ with $0 \le \eta \le \frac\pi2$. Then $\mu_G$ is $\frac1{4\pi^2}\sin 2\eta \, d\eta \, d\xi \, d\zeta$. Check @eq:pewe-orthogonality for the four entries $a$, $-\bar b$, $b$, $\bar a$ by these integrals.
:::

::: exercise exr:pewe-tensor {level=1}
Show that $\mathcal{M}(V \otimes W)$ is the span of the products $\varphi\psi$ with $\varphi \in \mathcal{M}(V)$ and $\psi \in \mathcal{M}(W)$. Find a basis of $\mathcal{M}(\mathbb{C}^2 \otimes \mathbb{C}^2)$ for $SU(2)$.
:::

::: exercise exr:pewe-character-convolution {level=1}
Let $V, V' \in \widehat G$. Compute $\chi_V * \chi_{V'}$. Find all $f$ in the span of the characters with $f * f = f$.
:::

::: exercise exr:pewe-abelian {level=2}
Let all irreducible representations of the compact group $G$ have dimension $1$. Show that $G$ is abelian.
:::

::: exercise exr:pewe-finite {level=2}
Let $G$ be a finite group with $N$ elements and $c$ conjugacy classes. Show that $\sum_{V \in \widehat G} d_V^2 = N$ and that $\widehat G$ has $c$ elements. Find the $d_V$ for the permutations of three things.
:::

::: exercise exr:pewe-cp2 {level=2}
Let $H \cong U(2)$ be the subgroup of $SU(3)$ that keeps the line $\mathbb{C}\mathbf{e}_3$, so that $\mathbb{CP}^2 = SU(3)/H$. Let $\mathcal{P}_k$ be the space of the polynomials on $\mathbb{C}^3$ that are homogeneous of degree $k$ in $z$ and of degree $k$ in $\bar z$, and $\mathcal{H}_k$ the subspace of the $p \in \mathcal{P}_k$ with $\sum_i \frac{\partial^2p}{\partial z_i\partial\bar z_i} = 0$.

1. Show that $\mathcal{P}_k = \mathcal{H}_k \oplus |z|^2\mathcal{P}_{k-1}$ and $\dim\mathcal{H}_k = (k + 1)^3$.
2. Show that $\dim\mathcal{P}_k^H = k + 1$.
3. Conclude that $L^2(\mathbb{CP}^2)$ is the orthogonal sum of the spaces $\mathcal{H}_k$, and that each is irreducible.
:::

::: exercise exr:pewe-random-angle {level=2}
In each step the axis is uniform, and the angle is independent of it with the density $w$ on $[0, \pi]$. Find the factors $r_l$. What are they for a uniform angle? Compare the bound with @ex:pewe-quarter. For which $w$ are all $r_l$ with $l \ge 1$ equal to $0$?
:::

::: exercise exr:pewe-countable {level=2}
Let $G$ be a compact Lie group. Use a faithful representation to find a countable set of functions that is dense in $C(G)$. Conclude that $L^2(G)$ has a countable complete orthonormal system.
:::

::: exercise exr:pewe-infinite-torus {level=2}
Let $G$ be the product of countably infinitely many circles. Find $\widehat G$, and show that $G$ has no faithful representation.
:::

::: exercise exr:pewe-even {level=2}
Let $\rho \colon SU(2) \to SO(3)$ be the double cover. Show that $\varphi \mapsto \varphi \circ \rho$ is a bijection from $\mathcal{R}(SO(3))$ to the set of all $\psi \in \mathcal{R}(SU(2))$ with $\psi(-g) = \psi(g)$, the even functions on $S^3$. Which $V_m$ occur in the odd ones?
:::

::: exercise exr:pewe-limit {level=3}
Let $G$ be a compact group. Show that there are closed normal subgroups $N_1 \supseteq N_2 \supseteq \cdots$ such that each $G/N_j$ is isomorphic to a compact Lie group and $\bigcap_j N_j = \{e\}$. Show that $g \mapsto (gN_1, gN_2, \dots)$ is an isomorphism of $G$ onto the group of all sequences $(x_j)$ with $x_j \in G/N_j$ for which $x_{j+1}$ goes to $x_j$ for all $j$.
:::

::: exercise exr:pewe-uniform {level=3}
A sequence $x_1, x_2, \dots$ in a compact group $G$ is uniformly distributed if $\frac1N\sum_{n \le N} f(x_n) \to \int_G f \, dg$ for each $f \in C(G)$. Show that this holds exactly if $\frac1N\sum_{n \le N} \varphi(x_n) \to 0$ for each matrix coefficient $\varphi$ of each nontrivial irreducible representation. For which $x \in U(1)$ is $x, x^2, x^3, \dots$ uniformly distributed?
:::

::: exercise exr:pewe-dense {level=3}
1. Show that the powers of one element of $SU(2)$ are never dense in $SU(2)$.
2. Let $a = \frac15(3 + 4i)$ and $b = \frac15(3 + 4j)$ as unit quaternions. Show that $(3 + 4i)^n - (3 + 4i)$ has coordinates divisible by $5$ for $n \ge 1$, so $a^n \ne 1$. Show that the products of powers of $a$ and $b$ are dense in $SU(2)$.
:::

::: exercise exr:pewe-tannaka {level=4 source=tannaka1939}
The representations of a compact group $G$ determine $G$. For each representation $V$ of $G$ let a linear map $u_V \colon V \to V$ be given such that

- $Su_V = u_{V'}S$ for each $G$-map $S \colon V \to V'$,
- $u_{V \otimes V'} = u_V \otimes u_{V'}$, $u_{\overline V} = \overline{u_V}$, and $u_{\mathbb{C}} = 1$ for the trivial representation.

Show that there is exactly one $g \in G$ with $u_V = g|_V$ for all $V$. Begin with one $V$: if $u_V$ is not in the image $\rho(G)$ of $G$, separate $\rho(G)$ from $\rho(G)u_V$ by a polynomial in the entries and their conjugates.
:::

::: exercise exr:pewe-planes {level=4 source=rosenthal1994}
In $\mathbb{R}^n$ choose a uniform random plane and turn by a fixed angle $\theta \in (0, \pi]$ in this plane, with probability $\frac12$ in each direction. Repeat this independently. Let $T_m$ be the trace of the product after $m$ steps, and $a = 1 - \cos\theta$.

1. Show that the mean of $T_m$ is $n(1 - \frac{2a}n)^m$.
2. Find the mean of $T_m^2$ from the parts $\mathbb{C}$, $\Lambda^2$ and the symmetric matrices of trace $0$ of $\mathbb{C}^n \otimes \mathbb{C}^n$.
3. Let $c > 0$ and let $m$ be the integer part of $\frac{n(\log n - c)}{2a}$. Show for $n \to \infty$ that the lower limit of the distance $d_{TV}$ of the law from $\mu_{SO(n)}$ is at least $1 - 8e^{-2c}$. So about $\frac{n\log n}{2(1 - \cos\theta)}$ steps are necessary.
:::

::: exercise exr:pewe-sixty {level=2 compute=true}
Let each turn have the angle $60^\circ$. Compute the first $12$ factors $r_l$, and the bound $\frac12\sqrt{B_n}$ for $n = 1, \dots, 10$. After how many turns is the distance at most $0.05$ by the bound? Compare with turns by $90^\circ$.
:::

::: exercise exr:pewe-lean {level=1 lean=true}
Let $G$ be a finite group with a representation $\rho$ on a complex space $V$ in which only $0$ is fixed by all $g$. Prove in Lean that $\sum_g f(\rho(g)v) = 0$ for each linear form $f$ and each $v \in V$.
:::

::: lean exr:pewe-lean
:::
