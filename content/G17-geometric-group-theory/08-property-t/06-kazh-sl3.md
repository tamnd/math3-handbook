---
title: The group SL(3, Z)
---

In $SL(3, \mathbb{Z})$ lie copies of $\mathbb{Z}^2$, and each of them is moved by a copy of $SL(2, \mathbb{Z})$. Neither of these two groups has property (T). But together they force each almost invariant vector to be near a vector that $\mathbb{Z}^2$ fixes. Six such copies then control all of $SL(3, \mathbb{Z})$.

## Relative property (T)

::: definition def:kazh-relative (Relative property (T))
Let $N$ be a normal subgroup of $G$. The pair $(G, N)$ has **relative property (T)** if there are a finite set $S \subseteq G$ and an $\varepsilon > 0$ such that each unitary representation of $G$ with an $(S, \varepsilon)$-invariant vector has a vector $\neq 0$ that $N$ fixes. Then $(S, \varepsilon)$ is a *Kazhdan pair of $(G, N)$*.
:::

For $N = G$ this is property (T). @lem:kazh-near holds in this setting too, with the projection $P$ to the space $\mathcal{H}^N$ of the vectors that $N$ fixes, and with $g \in N$ in the second inequality. The proof is the same, since $\pi(g)\mathcal{H}^N = \mathcal{H}^{gNg^{-1}} = \mathcal{H}^N$.

The group $SL(2, \mathbb{Z})$ acts on the column vectors of $\mathbb{Z}^2$. In $\mathbb{Z}^2 \rtimes SL(2, \mathbb{Z})$ the product is $(m, g)(m', g') = (m + gm', gg')$, and $gmg^{-1} = gm$ for $m \in \mathbb{Z}^2$. Let $e_1 = \binom10$, $e_2 = \binom01$ and
$$ u = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} , \qquad l = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix} . $$

::: theorem thm:kazh-relative (The plane lattice and SL(2, Z))
Let $S = \{ e_1, e_2, u, l \}$. Then $(S, \frac15)$ is a Kazhdan pair of $(\mathbb{Z}^2 \rtimes SL(2, \mathbb{Z}), \mathbb{Z}^2)$. So this pair has relative property (T).
:::

Burger proved that the pair has the property, and Shalom gave a proof with the number $\frac1{10}$ [@shalom1999, Theorem 2.1]. Ours is his proof with a change in one estimate.

## A measure on the torus

The characters of $\mathbb{Z}^2$ are the maps $m \mapsto e(m \cdot \theta)$ with $e(x) = e^{2\pi ix}$, for $\theta$ in the torus $\mathbb{T}^2 = \mathbb{R}^2/\mathbb{Z}^2$. A unit vector in a representation gives a probability measure on the set of the characters.

::: lemma lem:kazh-measure (The measure of a vector)
Let $\pi$ be a unitary representation of $\mathbb{Z}^2$ on $\mathcal{H}$, and let $P$ be the projection to its fixed vectors. For each $v \in \mathcal{H}$ there is exactly one finite Borel measure $\mu_v$ on $\mathbb{T}^2$ with
$$ \langle \pi(m)v, v \rangle = \int_{\mathbb{T}^2} e(m \cdot \theta) \, d\mu_v(\theta) \qquad \text{for all } m \in \mathbb{Z}^2 . $$ {#eq:kazh-measure}

1. $\mu_v(\mathbb{T}^2) = \|v\|^2$ and $\mu_v(\{ 0 \}) = \|Pv\|^2$.
2. If $\|v\| = \|w\| = 1$, then $|\mu_v(E) - \mu_w(E)| \leq \|v - w\|$ for each Borel set $E$.
:::

::: proof
*The measure.* Let $\mathcal{A}$ be the closure in norm of the linear combinations of the operators $\pi(m)$. It is a commutative C*-algebra with unit. A character $\chi$ of $\mathcal{A}$ is fixed by the numbers $\chi(\pi(e_1))$ and $\chi(\pi(e_2))$. They have absolute value $1$, since $\chi$ respects adjoints (@thm:gelf-naimark). So we get an injective continuous map from the compact space $\Delta(\mathcal{A})$ (@thm:gelf-compact-space) to $\mathbb{T}^2$, and it is a homeomorphism to a closed set $X \subseteq \mathbb{T}^2$ (@thm:tcpt-homeomorphism). By @thm:gelf-naimark each continuous $f$ on $\mathbb{T}^2$, restricted to $X$, belongs to an operator $\pi(f) \in \mathcal{A}$. The map $f \mapsto \pi(f)$ respects sums, products and conjugation, $\|\pi(f)\| \leq \sup|f|$, and $\theta \mapsto e(m \cdot \theta)$ goes to $\pi(m)$.

If $f \geq 0$, then $f = h^2$ with a real $h$, and $\langle \pi(f)v, v \rangle = \|\pi(h)v\|^2 \geq 0$. So by @thm:rmk-riesz there is a measure $\mu_v$ with
$$ \langle \pi(f)v, v \rangle = \int f \, d\mu_v \qquad \text{for all continuous } f \colon \mathbb{T}^2 \to \mathbb{C} . $$ {#eq:kazh-functional}
It is the only one with @eq:kazh-measure, since the combinations of the functions $e(m \cdot \theta)$ are dense in $C(\mathbb{T}^2)$ (@thm:sw-complex), and a finite Borel measure on $\mathbb{T}^2$ is fixed by the integrals of the continuous functions (@thm:rmk-regular).

*Part 1.* The first formula is $m = 0$. Let $f_n(\theta)$ be the mean of $e(m \cdot \theta)$ over the $n^2$ points $m$ of the box $\{ 0, \dots, n-1 \}^2$. By the formula for a geometric sum, $f_n(\theta) \to 0$ for $\theta \neq 0$, and $f_n(0) = 1$. Also $|f_n| \leq 1$. Let $v_n = \pi(f_n)v$, the mean of the vectors $\pi(m)v$ over the box. By @eq:kazh-functional and @thm:mct-dominated
$$ \|v_n - v_k\|^2 = \int |f_n - f_k|^2 \, d\mu_v \to 0 , \qquad \|v_n\|^2 = \int |f_n|^2 \, d\mu_v \to \mu_v(\{ 0 \}) . $$
So $v_n$ has a limit $z$. A shift of the box by $e_j$ changes $n$ of its points, so $\|\pi(e_j)v_n - v_n\| \leq \frac2n\|v\|$, and $z$ is fixed. The projection $P$ commutes with all $\pi(m)$, so $Pv_n = Pv$, and $z = Pz = Pv$.

*Part 2.* Let $f$ be continuous with $0 \leq f \leq 1$, and let $B = \pi(f - \frac12)$. Then $B$ is self-adjoint and $\|B\| \leq \frac12$. Since $\|v\| = \|w\|$, the constant $\frac12$ cancels, and
$$ \int f \, d\mu_v - \int f \, d\mu_w = \langle Bv, v \rangle - \langle Bw, w \rangle = \operatorname{Re}\langle B(v - w), v + w \rangle . $$
The absolute value is at most $\frac12\|v - w\| \cdot \|v + w\| \leq \|v - w\|$. The indicator function of $E$ is a limit of such functions $f$ in $L^1(\mu_v + \mu_w)$ (@thm:rmk-cc-dense, and cut off at $0$ and $1$).
:::

Now let $\pi$ be a representation of $\mathbb{Z}^2 \rtimes SL(2, \mathbb{Z})$. For $g \in SL(2, \mathbb{Z})$
$$ \langle \pi(m)\pi(g)v, \pi(g)v \rangle = \langle \pi(g^{-1}m)v, v \rangle = \int e\big( m \cdot (g^{-1})^{\mathsf T}\theta \big) \, d\mu_v(\theta) , $$
and $(g^{-1})^{\mathsf T}\theta \in E$ means $\theta \in g^{\mathsf T}E$. So the group moves the measure by the transposed matrices:
$$ \mu_{\pi(g)v}(E) = \mu_v(g^{\mathsf T}E) . $$ {#eq:kazh-transpose}
Note that $u^{\mathsf T} = l$ and $l^{\mathsf T} = u$. If $v$ is almost invariant, then $\mu_v$ is almost invariant under $u$ and $l$. But near $0$ these two matrices push the points of the plane apart.

::: proof
(of @thm:kazh-relative) Suppose that a representation has a unit vector $v$ that each element of $S$ moves by less than $\varepsilon = \frac15$, and that $\mathbb{Z}^2$ fixes no vector $\neq 0$. Let $\mu = \mu_v$. Then $\mu(\mathbb{T}^2) = 1$ and $\mu(\{ 0 \}) = 0$.

*Most of the measure is near $0$.* We represent the points of $\mathbb{T}^2$ by $\theta = (x, y)$ with $x, y \in (-\frac12, \frac12]$. By @eq:kazh-functional
$$ \int |e(x) - 1|^2 \, d\mu = \|\pi(e_1)v - v\|^2 < \varepsilon^2 . $$
Here $|e(x) - 1|^2 = 4\sin^2\pi x \geq 2$ if $|x| \geq \frac14$. So $\mu(|x| \geq \frac14) \leq \frac12\varepsilon^2$, and the same holds for $y$. Let $Q$ be the square $|x|, |y| < \frac14$. The measure of its complement is at most $\varepsilon^2$.

*Four sectors.* We divide the plane without $0$ into two double sectors (@fig:kazh-torus):
$$ \begin{aligned} W_+ &= \{ x > 0,\ y \geq 0 \} \cup \{ x < 0,\ y \leq 0 \} , \\ W_- &= \{ x \leq 0,\ y > 0 \} \cup \{ x \geq 0,\ y < 0 \} . \end{aligned} $$
Let $E_\pm = W_\pm \cap Q$. On $Q$ the matrices $u$ and $l$ and their inverses have values with coordinates less than $\frac12$ in absolute value. So here we can compute in the plane. For $(x, y) \in E_+$ with $x > 0$, $y \geq 0$ the image $u(x, y) = (x + y, y)$ has a first coordinate that is larger than the second one, and $l(x, y) = (x, x + y)$ has a second coordinate that is at least as large as the first one. Both lie in $W_+$, and the other half of $E_+$ is the image under $-1$. So $uE_+$ and $lE_+$ are disjoint subsets of $W_+$. Let $r_\pm$ be the measure of the part of $W_\pm$ that lies outside $Q$. Then
$$ \mu(uE_+) + \mu(lE_+) \leq \mu(E_+) + r_+ . $$
By @eq:kazh-transpose $\mu(uE_+) = \mu_{\pi(l)v}(E_+)$, and this is at least $\mu(E_+) - \varepsilon$ by @lem:kazh-measure. The same holds for $lE_+$. Together
$$ 2\mu(E_+) - 2\varepsilon \leq \mu(E_+) + r_+ , \qquad \text{so} \qquad \mu(E_+) \leq 2\varepsilon + r_+ . $$
On $E_-$ we use $u^{-1}(x, y) = (x - y, y)$ and $l^{-1}(x, y) = (x, y - x)$. For $x \leq 0$, $y > 0$ the first image has $|x - y| \geq |y|$, and the second one has $|y - x| > |x|$. So the images are disjoint subsets of $W_-$, and $\mu(E_-) \leq 2\varepsilon + r_-$.

*The contradiction.* The torus without $0$ is the union of $E_+$, $E_-$ and the complement of $Q$, and $r_+ + r_- \leq \varepsilon^2$. So
$$ 1 = \mu(\mathbb{T}^2 \setminus \{ 0 \}) \leq (2\varepsilon + r_+) + (2\varepsilon + r_-) + \varepsilon^2 \leq 4\varepsilon + 2\varepsilon^2 . $$
But for $\varepsilon = \frac15$ the right side is $0.88$.
:::

::: figure fig:kazh-torus {fig=g17-kazh-torus width=1.0}
Left: the two double sectors in the square $Q$. Middle: the images of $E_+$ under $u$ and $l$ are disjoint and stay in $W_+$. Right: the images of $E_-$ under $u^{-1}$ and $l^{-1}$ are disjoint and stay in $W_-$. The dashed square has the side $1$.
:::

The largest $\varepsilon$ for which this argument works is the root $\frac{\sqrt6}{2} - 1 = 0.2247$ of $4\varepsilon + 2\varepsilon^2 = 1$. @exr:kazh-explicit improves the number to $\sin 15^\circ = 0.2588$.

## Six copies

The *elementary matrix* $e_{ij}$ with $i \neq j$ has the entry $1$ on the diagonal and at the place $(i, j)$, and $0$ elsewhere. The power $e_{ij}^k$ has the entry $k$ at this place.

For each column $j$ the two matrices $e_{ij}$ with $i \neq j$ generate a group $N_j \cong \mathbb{Z}^2$. The matrices of $SL(3, \mathbb{Z})$ that change only the other two coordinates form a group $H_j \cong SL(2, \mathbb{Z})$. For $j = 3$ the products are
$$ \begin{pmatrix} g & m \\ 0 & 1 \end{pmatrix} \begin{pmatrix} g' & m' \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} gg' & m + gm' \\ 0 & 1 \end{pmatrix} . $$
So $N_3H_3 \cong \mathbb{Z}^2 \rtimes SL(2, \mathbb{Z})$, and $e_{13}, e_{23}, e_{12}, e_{21}$ correspond to $e_1, e_2, u, l$. With another order of the coordinates we get the same for the columns $1$ and $2$ (@fig:kazh-matrices). Each of the six elementary matrices lies in one group $N_j$, and all generators of the three copies are among these six matrices.

::: figure fig:kazh-matrices {fig=g17-kazh-matrices width=0.95}
The three copies of $\mathbb{Z}^2 \rtimes SL(2, \mathbb{Z})$ in $SL(3, \mathbb{Z})$. The dark places in the column $j$ belong to $N_j$, the light places to $H_j$.
:::

::: definition def:kazh-bounded-generation (Bounded generation)
A group $G$ has **bounded generation** if there are cyclic subgroups $C_1, \dots, C_k$ of $G$, not necessarily different, with $G = C_1C_2 \cdots C_k$.
:::

For example $\mathbb{Z}^n$ has the property. The free group $F_2$ and $SL(2, \mathbb{Z})$ do not have it [@bekka2008, Section 4.1]. For larger matrices there is a theorem of Carter and Keller, which we state without proof.

::: theorem thm:kazh-carter-keller (Carter and Keller, stated)
Each matrix in $SL(3, \mathbb{Z})$ is a product of at most $48$ powers $e_{ij}^k$ of elementary matrices.
:::

A proof with this number is in [@bekka2008, Theorem 4.1.3]. It uses the theorem of Dirichlet on primes in arithmetic progressions. Row operations alone do not give it: the number of the steps of the algorithm of Euclid has no bound.

::: theorem thm:kazh-sl3 (SL(3, Z) has property (T))
Let $S$ be the set of the six elementary matrices. Then $(S, \frac{1}{480})$ is a Kazhdan pair of $SL(3, \mathbb{Z})$.
:::

::: proof
Let $\pi$ be a unitary representation with a unit vector $v$ that each $e_{ij}$ moves by less than $\frac{1}{480}$. Choose $\delta < \frac{1}{96}$ such that they all move $v$ by at most $\delta \cdot \frac15$. We restrict $\pi$ to $N_jH_j$. By @thm:kazh-relative and @lem:kazh-near for the pair $(N_jH_j, N_j)$, each element of $N_j$ moves $v$ by at most $2\delta$. So for all $i \neq j$ and *all* $k \in \mathbb{Z}$
$$ \| \pi(e_{ij}^k)v - v \| \leq 2\delta < \frac{1}{48} . $$
For a product, $\|\pi(gh)v - v\| \leq \|\pi(g)v - v\| + \|\pi(h)v - v\|$. By @thm:kazh-carter-keller each $g \in SL(3, \mathbb{Z})$ moves $v$ by at most $96\delta < 1$. So $\pi$ has a fixed vector $\neq 0$ by @cor:kazh-bounded.
:::

This is the method of Shalom. The number $\frac{1}{480} = 0.0021$ is far from the truth. A computer proof gives $0.3001$ for the same six matrices [@kalubanowak2018], and no number above $\sqrt{2/3} = 0.8165$ is possible [@bekka2008, Section 4.2]. With the same steps $SL(n, \mathbb{Z})$ has property (T) for each $n \geq 3$.

::: check chk:kazh-sl3
1. Which measure $\mu_v$ belongs to a vector $v$ that $\mathbb{Z}^2$ fixes? And to an eigenvector with $\pi(m)v = e(m \cdot \theta_0)v$?
2. Where does the proof of @thm:kazh-relative fail if we leave out $l$?
3. Write the matrix $\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ as a product of $u$ and $l$. Into which double sector does it send $E_+$?
:::
