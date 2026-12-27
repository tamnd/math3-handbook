---
title: Exercises
---

::: exercise exr:aset-regular-points {level=1}
Find the singular points of these sets.

1. $z^2 + w^2 = 1$ in $\mathbb{C}^2$
2. $zw(z - w) = 0$ in $\mathbb{C}^2$
3. $z^2 = w^5$ in $\mathbb{C}^2$
4. $xyz = 0$ in $\mathbb{C}^3$
5. $xy = z^3$ in $\mathbb{C}^3$
:::

::: exercise exr:aset-dimension-point {level=1}
Let $A \subseteq \mathbb{C}^4$ be given by $zw = zv = 0$, with the coordinates $(z, w, v, u)$. Find the irreducible components, the dimension $\dim_x A$ for each $x \in A$, and the singular points. Compare the dimensions with part 2 of @cor:aset-cut.
:::

::: exercise exr:aset-three-lines {level=1}
Let $A = \{z^2w = w^3\} \subseteq \mathbb{C}^2$. Find the irreducible components of $A$, those of the germs of $A$ at $(0, 0)$ and at $(1, 1)$, and those of $A \setminus \{0\}$ in $\mathbb{C}^2 \setminus \{0\}$.
:::

::: exercise exr:aset-conjugate {level=1}
Is $\{(z, w) : w = \bar z\}$ an analytic set in $\mathbb{C}^2$? Find all $f \in \mathcal{O}_2$ that vanish on it near $0$.
:::

::: exercise exr:aset-axis-ideal {level=1}
Let $Z \subseteq \mathbb{C}^3$ be the $z$-axis, with the coordinates $(z, w, v)$. Find $\mathcal{I}(Z_0)$. For which of the ideals $(w + zv, v)$, $(w, zv)$ and $(w^2, v)$ is $\mathcal{V}(I) = Z_0$? Which of them are equal to $\mathcal{I}(Z_0)$?
:::

::: exercise exr:aset-intersection {level=2}
Let $A_j$ for $j \in J$ be analytic sets in an open set $\Omega \subseteq \mathbb{C}^n$.

1. Show that the union of finitely many of them is analytic. Give an infinite union that is closed and not analytic.
2. Show that $\bigcap_{j \in J} A_j$ is analytic, also for infinite $J$. The equations of $A_j$ near a point $a$ may hold only in a neighborhood that depends on $j$.
:::

::: exercise exr:aset-nonseparation {level=2}
Let $\Omega$ be a domain in $\mathbb{C}^n$ and $A \ne \Omega$ an analytic set in $\Omega$. Show that $\Omega \setminus A$ is connected and dense in $\Omega$. Conclude that the group $GL_m(\mathbb{C})$ of the invertible matrices is connected.
:::

::: exercise exr:aset-two-generators {level=2}
Let $\mathfrak{p}$ be the ideal of the curve $t \mapsto (t^3, t^4, t^5)$ at $0$, as in @ex:aset-space-curve.

1. Show that no two elements generate $\mathfrak{p}$. *Hint:* look at the terms of degree 2.
2. Let $h = z_3^3 - 2z_1^2z_2z_3 + z_1^5$. Show that the curve is the zero set of the two functions $z_2^2 - z_1z_3$ and $h$. *Hint:* write the points with $z_2^2 = z_1z_3$ as $(a^2, ab, b^2)$.
:::

::: exercise exr:aset-polynomial-map {level=2}
1. Let $F : \mathbb{C}^2 \to \mathbb{C}^2$ be injective, with polynomials as components. Show that $\det F'$ is constant and not $0$.
2. Give an injective holomorphic map $\mathbb{C}^2 \to \mathbb{C}^2$ whose determinant is not constant.
3. Give a holomorphic map $\mathbb{C}^2 \to \mathbb{C}^2$ that is not injective, although its determinant has no zeros.
:::

::: exercise exr:aset-plane-curves {level=2}
For $V \subseteq \mathbb{P}^n$ the dimension at a point is taken in one of the copies of $\mathbb{C}^n$.

1. Let $V, W \subseteq \mathbb{P}^2$ be analytic sets, each with a point of dimension at least 1. Show that $V \cap W \ne \emptyset$.
2. Let $V, W \subseteq \mathbb{P}^n$ be analytic sets with $\dim V + \dim W \ge n$. Show that $V \cap W \ne \emptyset$. Is this true in $\mathbb{C}^n$?
:::

::: exercise exr:aset-balls {level=2}
Let $F : B_n \to B_m$ be a proper holomorphic map between unit balls. Show that $n \le m$, and that $F$ is onto if $n = m$. Give an example with $m = n + 1$ that is not onto, and for $n = m = 1$ an example that is not injective.
:::

::: exercise exr:aset-milnor {level=2}
Let $f \in \mathcal{O}_n$ with $f(0) = 0$, and let $J = (\partial_1f, \dots, \partial_nf)$. We say that $f$ has an *isolated singularity* at $0$ if $0$ is a zero of all $\partial_jf$, and the functions $f, \partial_1f, \dots, \partial_nf$ have near $0$ no other common zero.

1. Let $f$ have an isolated singularity at $0$. Show that $\dim_{\mathbb{C}} \mathcal{O}_n/J$ is finite.
2. Compute this dimension for $z^2 + w^3$ and $z^3 + w^4$, and show that it is infinite for the umbrella $x^2 - y^2z$.
:::

::: exercise exr:aset-weakly-holomorphic {level=2}
Let $A$ be the cusp $w^2 = z^3$ and $F(t) = (t^2, t^3)$. Let $g : A \to \mathbb{C}$ be continuous on $A$, and holomorphic on the submanifold $A \setminus \{0\}$.

1. Show that $h = g \circ F$ is an entire function, and that each entire function $h$ comes from exactly one $g$.
2. Show that $g$ is near $0$ the restriction of a holomorphic function of $(z, w)$ exactly if $h'(0) = 0$.
3. Find a monic polynomial over $\mathcal{O}_1$, the germs in $z$, that has the function $g = w/z$, $g(0) = 0$, as a zero.
:::

::: exercise exr:aset-sheets-program {level=2 compute=true}
Let $f \in \mathbb{Q}[z, w]$ have $f(0) = 0$ and no multiple factor in $\mathcal{O}_2$. We project the curve $f = 0$ near $0$ along the lines with the direction $(u, v)$.

1. Show that the number of sheets is the order of $s \mapsto f(su, sv)$ at $s = 0$, if this function is not $0$.
2. Write a program for this number. Test it with $w^2 = z^3$ and $w^2 = z^2 + z^3$ and the directions $(0, 1)$, $(1, 0)$ and $(1, 1)$.
3. For which directions is the number larger than the order of $f$ at $0$?
:::

::: exercise exr:aset-meromorphic {level=3}
A *meromorphic function* on $\mathbb{P}^n$ is given by an open cover $(U_i)$ and functions $p_i, q_i \in \mathcal{O}(U_i)$, where $q_i$ is $0$ on no non-empty open set, with $p_iq_j = p_jq_i$ on $U_i \cap U_j$. Show that it is rational: there are homogeneous polynomials $p$ and $q$ of the same degree, $q \ne 0$, with $p_i/q_i = p/q$ where $q_i \ne 0$ and $q \ne 0$. Use these steps.

1. Let $P$ be the set of the points that have no neighborhood on which the function is holomorphic. Take $p_i$ and $q_i$ without a common factor near a point $a$, and show that $P$ is there the zero set of $q_i$.
2. Let $Q \ne 0$ be a homogeneous polynomial that vanishes on $P$. Show that for some $N$ the product of $Q^N$ and the function is holomorphic on $\mathbb{C}^{n + 1} \setminus \{0\}$.
:::

::: exercise exr:aset-rank {level=3}
Let $M_r$ be the set of the complex $p \times q$ matrices of rank at most $r$, where $0 \le r < \min(p, q)$.

1. Show that $M_r$ is analytic in $\mathbb{C}^{pq}$, and that $M_r \setminus M_{r - 1}$ is a connected submanifold of dimension $r(p + q - r)$. Here $M_{-1} = \emptyset$.
2. Show that $M_r$ is irreducible, of pure dimension $r(p + q - r)$.
3. Show that for $r \ge 1$ the singular points of $M_r$ are the points of $M_{r - 1}$. *Hint:* which vectors are tangent to $M_r$ at $B \in M_{r - 1}$?
:::

::: exercise exr:aset-growth {level=4 source=demailly2012}
Let $1 \le d < n$, and write $z = (z', z'')$ with $z' \in \mathbb{C}^d$. Let $A \ne \emptyset$ be an analytic set in $\mathbb{C}^n$ of pure dimension $d$ with
$$ |z''| \le C(1 + |z'|)^N \text{ for all } z \in A $$
and constants $C$ and $N$. Show that $A$ is the set of common zeros of finitely many polynomials. Use these steps.

1. The projection $A \to \mathbb{C}^d$ is a finite map, and it is onto.
2. For each linear form $\ell$ in $z''$ there is a monic polynomial $H_\ell \in \mathcal{O}(\mathbb{C}^d)[t]$ with $H_\ell(z', \ell(z'')) = 0$ on $A$, whose zeros over $z'$ are the values of $\ell$ on $A$ over $z'$.
3. The coefficients of $H_\ell$ are polynomials.
4. The functions $H_\ell(z', \ell(z''))$ have no other common zeros.

Which graphs $\{(z, g(z))\}$ with an entire function $g : \mathbb{C} \to \mathbb{C}$ are the zero set of polynomials?
:::

::: exercise exr:aset-lean {level=2 lean=true}
Let $K \subseteq \mathbb{C}^n$ be compact and connected. Suppose that each coordinate satisfies the maximum principle on $K$: if $|z_j|$ has its maximum over $K$ at $x \in K$, then $z_j$ is constant on $K$ near $x$. Prove in Lean that $K$ has at most one point. Which steps of the proof of @prop:aset-compact can this replace?
:::

## Talk about it

- **Teach.** Explain to a friend why the complex umbrella $x^2 = y^2z$ has no "handle", although its real picture has one. Use @fig:aset-three and @fig:aset-sheets.
- **Discuss.** A curve in space can be the zero set of two functions, while its ideal needs three generators. When does the set matter in your work, and when does the ideal?
- **Project.** Extend the program of this chapter to curves $t \mapsto (p_1(t), p_2(t), p_3(t))$ with any polynomials, by a resultant in $t$. Then find equations for the curve $(t^2, t^3 + t, t^4)$.
