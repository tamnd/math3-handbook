---
title: Exercises
---

::: exercise exr:ochr-powers-of-z {level=1}
Find a relation that generates the sheaf $\mathcal{R}(z, z^2)$ on $\mathbb{C}$. Then find one for $\mathcal{R}(z^2 - z, z^2 - 1)$.
:::

::: exercise exr:ochr-four-sheaves {level=1}
Which of these sheaves of $\mathcal{O}$-modules on $\mathbb{C}$ are of finite type?

1. The sheaf with the stalk $\mathbb{C}$ at $0$ and $0$ elsewhere, where $f$ acts by $f(0)$.
2. The meromorphic functions whose only poles are at $0$, of order at most 2.
3. The meromorphic functions whose only poles are at $0$, of any order.
4. The holomorphic functions $f$ with $f(\frac1m) = 0$ for all integers $m \ge 1$ with $\frac1m$ in the domain of $f$.
:::

::: exercise exr:ochr-line-and-point {level=1}
Let $\mathcal{F} = \mathcal{O}/(z^2, zw)$ on $\mathbb{C}^2$. Find the support of $\mathcal{F}$, the numbers $\dim \mathcal{F}(x)$, the annihilator, and the points where $\mathcal{F}$ is locally free.
:::

::: exercise exr:ochr-row {level=1}
Find $\dim \mathcal{F}(x)$ at all points of $\mathbb{C}^2$ for the cokernel of the row $(z, w) : \mathcal{O}^2 \to \mathcal{O}$, and for the cokernel of the column with the entries $z$ and $w$. Show that the second sheaf is isomorphic to a sheaf of ideals.
:::

::: exercise exr:ochr-one-variable {level=2}
Let $\mathcal{F}$ be a coherent sheaf on an open set in $\mathbb{C}$. Show that near each point $a$ it is isomorphic to a sum $\mathcal{O}^r \oplus \mathcal{O}/((z - a)^{m_1}) \oplus \dots \oplus \mathcal{O}/((z - a)^{m_s})$.
:::

::: exercise exr:ochr-agree {level=2}
Let $\mathcal{F}$ and $\mathcal{G}$ be coherent subsheaves of a coherent sheaf on $X$. Show that $\{x \in X : \mathcal{F}_x \ne \mathcal{G}_x\}$ is an analytic set. In particular, if $\mathcal{F}$ and $\mathcal{G}$ agree at $a$, they agree near $a$.
:::

::: exercise exr:ochr-real-line {level=2}
Find the stalks of the sheaf of the holomorphic functions on open sets of $\mathbb{C}$ that vanish at the real points. Is it coherent? Why does this not contradict @thm:ochr-cartan?
:::

::: exercise exr:ochr-dual {level=2}
Let $\mathcal{I} \subseteq \mathcal{O}$ be the ideal sheaf of the origin in $\mathbb{C}^2$. Show that each homomorphism $\mathcal{I} \to \mathcal{O}$ is the multiplication by one function, so $\mathcal{H}om(\mathcal{I}, \mathcal{O}) \cong \mathcal{O}$. What is different for the origin in $\mathbb{C}$?
:::

::: exercise exr:ochr-closed-bidisc {level=2}
For a compact set $K$ let $\mathcal{O}(K)$ be the ring of the functions that are holomorphic near $K$. Two of them are equal if they agree near $K$.

1. Show that $\mathcal{O}(\bar D)$ is a principal ideal domain for a closed disc $\bar D \subseteq \mathbb{C}$.
2. Let $f_1, \dots, f_q$ be holomorphic near $0 \in \mathbb{C}^2$. Show that there are closed bidiscs $K$ with center $0$, as small as we like, for which the module of all relations $a \in \mathcal{O}(K)^q$ of the $f_i$ is finitely generated. Do not use Chapter 10.
:::

::: exercise exr:ochr-torsion {level=2}
Let $\mathcal{F}$ be coherent on $X$. The *torsion* $\mathcal{T}(\mathcal{F})$ consists of the sections $s$ such that for each $x$ some $h \in \mathcal{O}_x$ with $h \ne 0$ has $hs_x = 0$. Show that $\mathcal{T}(\mathcal{F})$ is the kernel of the homomorphism from $\mathcal{F}$ to $\mathcal{H}om(\mathcal{H}om(\mathcal{F}, \mathcal{O}), \mathcal{O})$ that takes $s$ to $\varphi \mapsto \varphi(s)$. So it is coherent.
:::

::: exercise exr:ochr-no-zeros {level=2}
Let $f_1, \dots, f_m \in \mathcal{O}(X)$ have no common zero.

1. Show that they generate $\mathcal{O}_X$.
2. Are there always $g_i \in \mathcal{O}(X)$ with $\sum_i g_if_i = 1$? Take $z$ and $w$ on $\mathbb{C}^2 \setminus \{0\}$.
:::

::: exercise exr:ochr-double-line {level=2}
Let $L$ be the local model of the ideal sheaf $(z^2)$ on $\mathbb{C}^2$, a *double line*.

1. Show that each germ in $\mathcal{O}_{L, 0}$ is $g(w) + z \, h(w)$ with exactly one pair $g, h \in \mathcal{O}_1$, and write down the product of two such germs.
2. Let $F : L \to \mathbb{C}$ be given by $w$. Find $F_\ast\mathcal{O}_L$ and $\nu$.
3. For which $g, h$ does the function $g(w) + z \, h(w)$ on $L$ have the value $0$ at each point?
:::

::: exercise exr:ochr-fiber-program {level=2 compute=true}
Let $I \subseteq \mathcal{O}_n$ be an ideal, and let $c_N = \dim_{\mathbb{C}} \mathcal{O}_n/(I + \mathfrak{m}_n^N)$.

1. Show that $c_N = c_{N + 1}$ implies $\dim_{\mathbb{C}} \mathcal{O}_n/I = c_N$.
2. Write a program that finds $c_N$ for polynomials with rational coefficients by linear algebra.
3. Find $\nu(0)$ for the maps $(z^2, w^2)$, $(z^2 - w, w^2 - z)$ and $(z^2 - w^3, zw)$ from $\mathbb{C}^2$ to $\mathbb{C}^2$, and $\nu(-\frac14, -\frac14)$ for the second one.
:::

::: exercise exr:ochr-maximal-powers {level=2}
Let $m \ge 1$ and $I = (z^m, z^{m - 1}w, \dots, w^m) \subseteq \mathcal{O}_2$. Find a free resolution of $\mathcal{O}_2/I$ and the numbers $p_i$ of @thm:ochr-syzygies.
:::

::: exercise exr:ochr-real-umbrella {level=3}
Let $\mathcal{A}$ be the sheaf of the real analytic functions on $\mathbb{R}^3$, and $f = x^2 - y^2z$. Let $\mathcal{J} \subseteq \mathcal{A}$ be the sheaf of the functions that vanish on the real umbrella $A = \{f = 0\}$ in @fig:ochr-real.

1. Show that $\mathcal{J}_0 = (f)$. *Hint:* the points $(sy, y, s^2)$ are in $A$.
2. Find $\mathcal{J}_a$ for $a = (0, 0, c)$ with $c < 0$.
3. Show that $\mathcal{J}$ is not of finite type.
:::

::: figure fig:ochr-real {fig=n15-ochr-real width=0.6}
The real umbrella $x^2 = y^2z$. For $z < 0$ only the $z$-axis belongs to it, with points such as $a$.
:::

::: exercise exr:ochr-normalization {level=3}
Let $A = \{w^2 = z^3\} \subseteq \mathbb{C}^2$ and $F : \mathbb{C} \to A$, $F(t) = (t^2, t^3)$. Regard $F_\ast\mathcal{O}_{\mathbb{C}}$ as a sheaf on $\mathbb{C}^2$.

1. Show that $F$ is finite, and that $F_\ast\mathcal{O}_{\mathbb{C}}$ is the cokernel of the matrix $M$ in @eq:ochr-cusp-matrix.
2. Show that the cokernel of $\mathcal{O}_A \to F_\ast\mathcal{O}_{\mathbb{C}}$ has the stalk $\mathbb{C}$ at $0$ and $0$ elsewhere.
:::

::: exercise exr:ochr-noetherian {level=4}
Let $K = \{|z_1| \le r_1, \, |z_2| \le r_2\} \subseteq \mathbb{C}^2$, and let $R = \mathcal{O}(K)$ be as in @exr:ochr-closed-bidisc. Show that the ring $R$ is Noetherian. You can use one result of Chapter 10. *Let sections $s_1, \dots, s_m$ of a coherent sheaf near $K$ generate it at all points of $K$. Then each section near $K$ is $\sum_i c_is_i$ with $c_i \in R$.* The steps are ours.

1. Let $I_1 \subseteq I_2 \subseteq \dots$ be finitely generated ideals of $R$. It is enough to find $k_0$ with $I_k\mathcal{O}_x = I_{k_0}\mathcal{O}_x$ for all $k \ge k_0$ and all $x \in K$.
2. Let $0 \ne f \in I_1$ and $A = \{f = 0\}$. Then $E = K \cap \operatorname{Sing} A$ is finite, and $(A \cap K) \setminus E$ has only finitely many connected components. *Hint:* on a branch of $A$ with a parameter $t$ look at the arcs $|z_i(t)| = r_i$.
3. At $x \in (A \cap K) \setminus E$ let $t = 0$ be a reduced equation of $A$. Then $I_k\mathcal{O}_x = t^{m_k(x)}\mathfrak{a}$, where $\mathfrak{a}$ is $\mathcal{O}_x$ or has finite codimension. The number $m_k(x)$ is constant on each connected component.
4. For large $k$ the ideals $I_k\mathcal{O}_x$ are constant at all points of $K$ but finitely many.
:::

::: exercise exr:ochr-lean {level=2 lean=true}
Let $R$ be a commutative ring. A module $M$ over $R$ is *coherent* if it is finitely generated and if the kernel of each linear map $R^n \to M$ is finitely generated. Prove in Lean that the kernel of a linear map between coherent modules is coherent. Which part of @thm:ochr-serre is this?
:::

## Talk about it

- **Teach.** Explain to a friend the difference between "finitely generated at each point" and "finitely generated near each point". Use the two sides of @fig:ochr-relations.
- **Discuss.** The fiber of $z \mapsto z^2$ over $0$ is one point that counts twice. Where in your work do you count solutions with multiplicities, and what would go wrong without them?
- **Project.** Extend the program of this chapter to modules over $\mathbb{Q}[z_1, z_2, z_3]$ that are given by a matrix, and compute the numbers $p_i$ for the ideals of three or four points in the plane.
