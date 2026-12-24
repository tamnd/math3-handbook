---
title: Actions on Hilbert spaces
---

A unitary representation always fixes the vector $0$. An action by isometries that are not linear need not fix a point: $\mathbb{Z}$ acts on $\mathbb{R}$ by $x \mapsto x + k$. In this section we prove that property (T) is a statement about fixed points.

## Affine actions

In this section $\mathcal{H}$ is a *real* Hilbert space. A complex one is also real, with the inner product $\operatorname{Re}\langle x, y \rangle$ and the same norm, and its unitary operators are then orthogonal. The maps $x \mapsto Ux + b$ with an orthogonal operator $U$ and a vector $b$ form a group of isometries of $\mathcal{H}$.

::: definition def:kazh-affine-action (Affine isometric action)
An **affine isometric action** of $G$ on $\mathcal{H}$ is a homomorphism $\alpha$ from $G$ to the group of the maps $x \mapsto Ux + b$. We write
$$ \alpha(g)x = \pi(g)x + b(g) . $$
Then $\pi$ is a homomorphism to the orthogonal operators, the *linear part* of $\alpha$. The function $b \colon G \to \mathcal{H}$ is its *cocycle*.
:::

From $\alpha(gh)x = \alpha(g)\alpha(h)x$ we see that the maps $\alpha(g)$ form an action exactly if $\pi$ is a homomorphism and
$$ b(gh) = b(g) + \pi(g)b(h) \qquad \text{for all } g, h \in G . $$ {#eq:kazh-cocycle}
In particular $b(1) = 0$. Since $\pi(g)$ keeps lengths, $\|b(gh)\| \leq \|b(g)\| + \|b(h)\|$. So if $b$ has at most the length $r$ on a finite symmetric set $S$ of generators, then
$$ \| b(g) \| \leq r\,|g|_S . $$ {#eq:kazh-cocycle-growth}
The vector $b(g)$ is $\alpha(g)0$, the place to which $g$ moves the origin. If $x$ is a fixed point of $\alpha$, then $b(g) = x - \pi(g)x$, so $\|b(g)\| \leq 2\|x\|$.

::: definition def:kazh-fh (Property (FH))
A group $G$ has **property (FH)** if each affine isometric action of $G$ on a real Hilbert space has a fixed point.
:::

The action of $\mathbb{Z}$ on $\mathbb{R}$ shows that $\mathbb{Z}$ does not have property (FH).

## The centre of a bounded set

::: lemma lem:kazh-centre (Centre of a bounded set)
Let $A \neq \emptyset$ be a bounded subset of $\mathcal{H}$, and let $r(z) = \sup_{x \in A} \|x - z\|$. There is exactly one point $z$ at which $r$ has its least value. Each isometry $\varphi$ of $\mathcal{H}$ onto itself with $\varphi(A) = A$ fixes $z$.
:::

::: proof
Let $\varrho$ be the infimum of $r$. For $y, z \in \mathcal{H}$ with the midpoint $m = \frac12(y + z)$ and for $x \in A$, the parallelogram law (@def:hilb-parallelogram-law) for $x - y$ and $x - z$ says
$$ \|x - m\|^2 = \tfrac12\|x - y\|^2 + \tfrac12\|x - z\|^2 - \tfrac14\|y - z\|^2 . $$
We take the supremum over $x$ and use $\varrho \leq r(m)$. This gives
$$ \|y - z\|^2 \leq 2r(y)^2 + 2r(z)^2 - 4\varrho^2 . $$ {#eq:kazh-two-centres}
If $r(y) = r(z) = \varrho$, then $y = z$. So there is at most one such point. Now let $r(z_n) \to \varrho$. By @eq:kazh-two-centres the $z_n$ form a Cauchy sequence. Let $z$ be its limit. Then $r(z) \leq r(z_n) + \|z_n - z\|$ for each $n$, so $r(z) = \varrho$. Last, $r(\varphi(z)) = r(z)$ if $\varphi(A) = A$, and hence $\varphi(z) = z$.
:::

Chapter 9 proves this for all complete spaces of curvature at most $0$ (@prop:catz-centre). @fig:kazh-centre shows the point $z$ for an orbit in the plane.

::: figure fig:kazh-centre {fig=g17-kazh-centre width=0.95}
Left: an orbit of six points under a group of isometries of the plane, and its centre, which the group fixes. Right: if two discs of the same radius with the centres $y$ and $z$ contain a set, then a smaller disc around the midpoint $m$ contains it too.
:::

::: corollary cor:kazh-bounded (Bounded orbits)
Let $G$ be a group.

1. An affine isometric action of $G$ has a fixed point exactly if its cocycle $b$ is bounded.
2. Let $\pi$ be a unitary representation of $G$, let $v \neq 0$ and $c < 1$. If $\|\pi(g)v - v\| \leq c\|v\|$ for all $g \in G$, then $\pi$ has a fixed vector $\neq 0$.
:::

::: proof
1. A fixed point makes $b$ bounded. If $b$ is bounded, then the orbit $\{ b(g) : g \in G \}$ of $0$ is a bounded set that $G$ keeps. So $G$ fixes its centre.

2. The orbit $A = \{ \pi(g)v \}$ is bounded, and $G$ fixes its centre $z$. All points of $A$ have the length $\|v\|$, so $r(0) = \|v\|$. But $r(v) \leq c\|v\| < \|v\|$. Hence $0$ is not the centre, and $z \neq 0$.
:::

## The exponential of a Hilbert space

To use property (T) for an affine action we need a unitary representation. We get it from a map of $\mathcal{H}$ to a much larger space on which these isometries become linear.

::: lemma lem:kazh-exponential (Exponential of a Hilbert space)
Let $\mathcal{H}$ be a real Hilbert space. There are a complex Hilbert space $\mathcal{E}$ and a map $u \colon \mathcal{H} \to \mathcal{E}$ such that the finite linear combinations of the vectors $u(x)$ are dense in $\mathcal{E}$ and
$$ \langle u(x), u(y) \rangle = e^{-\|x - y\|^2/2} \qquad \text{for all } x, y \in \mathcal{H} . $$ {#eq:kazh-gauss}
For each map $\varphi(x) = Ux + b$ with $U$ orthogonal there is exactly one unitary operator $U_\varphi$ of $\mathcal{E}$ with $U_\varphi u(x) = u(\varphi(x))$ for all $x$. For two such maps, $U_{\varphi\psi} = U_\varphi U_\psi$.
:::

::: proof
*The map $u$.* By @prop:hilb-zorn and @thm:hilb-parseval we may take $\mathcal{H} = \ell^2(I)$, the space of the real families $x = (x_i)_{i \in I}$ with $\sum x_i^2 < \infty$. For $k \geq 0$ let $x^{\otimes k} \in \ell^2(I^k)$ be the family with the entry $x_{i_1}x_{i_2} \cdots x_{i_k}$ at the place $(i_1, \dots, i_k)$. For $k = 0$ it is the number $1$. We multiply out the $k$-th power of the absolutely convergent sum $\langle x, y \rangle = \sum_i x_iy_i$ and get
$$ \langle x^{\otimes k}, y^{\otimes k} \rangle = \langle x, y \rangle^k . $$
So $\operatorname{EXP}(x) = \big( x^{\otimes k}/\sqrt{k!} \big)_{k \geq 0}$ is a vector of the complex Hilbert space $\bigoplus_{k \geq 0} \ell^2(I^k)$, and $\langle \operatorname{EXP}(x), \operatorname{EXP}(y) \rangle = \sum_k \langle x, y \rangle^k/k! = e^{\langle x, y \rangle}$. Let $u(x) = e^{-\|x\|^2/2}\operatorname{EXP}(x)$. Then $\langle u(x), u(y) \rangle$ is $e$ to the power $\langle x, y \rangle - \frac12\|x\|^2 - \frac12\|y\|^2 = -\frac12\|x - y\|^2$. Let $\mathcal{E}$ be the closure of the span of all $u(x)$.

*The operators.* Let $c_1, \dots, c_n$ be complex numbers and $x_1, \dots, x_n \in \mathcal{H}$. Since $\varphi$ keeps distances,
$$ \Big\| \sum_j c_j\,u(\varphi(x_j)) \Big\|^2 = \sum_{j,k} c_j\bar c_k\,e^{-\|x_j - x_k\|^2/2} = \Big\| \sum_j c_j\,u(x_j) \Big\|^2 . $$
So a combination that is $0$ goes to $0$, and $\sum c_ju(x_j) \mapsto \sum c_ju(\varphi(x_j))$ is a well defined linear isometry on a dense subspace of $\mathcal{E}$. The map of $\varphi^{-1}$ is its inverse, so it extends to a unitary operator $U_\varphi$. The values on the vectors $u(x)$ fix a bounded operator. So there is only one $U_\varphi$, and $U_\varphi U_\psi = U_{\varphi\psi}$.
:::

## The theorem of Delorme and Guichardet

::: theorem thm:kazh-delorme-guichardet (Delorme, Guichardet)
A finitely generated group has property (T) exactly if it has property (FH).
:::

::: proof
*Property (T) gives a fixed point.* Let $(S, \varepsilon)$ be a Kazhdan pair, and let $\alpha(g)x = \pi(g)x + b(g)$ be an affine isometric action. For each $t > 0$ the maps $\alpha_t(g)x = \pi(g)x + t\,b(g)$ form an action too, since $tb$ satisfies @eq:kazh-cocycle. By @lem:kazh-exponential the operators $\pi_t(g) = U_{\alpha_t(g)}$ form a unitary representation of $G$ on $\mathcal{E}$. It moves the unit vector $u(0)$ to $u(tb(g))$, so
$$ \| \pi_t(g)u(0) - u(0) \|^2 = 2 - 2e^{-t^2\|b(g)\|^2/2} . $$
As $t \to 0$, this goes to $0$ for each of the finitely many $g \in S$. We fix a $t > 0$ such that each $s \in S$ moves $u(0)$ by at most $\frac12\varepsilon$. By @lem:kazh-near with $\delta = \frac12$ every $g \in G$ moves $u(0)$ by at most $1$. This means $e^{-t^2\|b(g)\|^2/2} \geq \frac12$, so
$$ \| b(g) \|^2 \leq \frac{2 \ln 2}{t^2} \qquad \text{for all } g \in G . $$
Hence $b$ is bounded, and $\alpha$ has a fixed point by @cor:kazh-bounded.

*A group without property (T).* Let $S$ be a finite symmetric set that generates $G$, and suppose that $G$ has no Kazhdan pair. Let $n \geq 1$. Since $(S, \frac{1}{n2^n})$ is not a Kazhdan pair, there are a representation $\pi_n$ on a space $\mathcal{H}_n$ without a fixed vector $\neq 0$ and a unit vector $v_n$ that each $s \in S$ moves by less than $\frac{1}{n2^n}$. Let
$$ b_n(g) = n\,(\pi_n(g)v_n - v_n) . $$
Then $b_n(gh) = n(\pi_n(g)\pi_n(h)v_n - \pi_n(g)v_n) + n(\pi_n(g)v_n - v_n) = \pi_n(g)b_n(h) + b_n(g)$, so $b_n$ satisfies @eq:kazh-cocycle. On $S$ it is less than $2^{-n}$, and by @eq:kazh-cocycle-growth $\|b_n(g)\| \leq 2^{-n}|g|_S$ for all $g$. So $\sum_n \|b_n(g)\|^2 < \infty$, and $b(g) = (b_n(g))_n$ is a vector of the orthogonal sum $\mathcal{H}$ of the spaces $\mathcal{H}_n$. Together with the sum $\pi$ of the $\pi_n$ we get an affine isometric action of $G$ on $\mathcal{H}$, as a real space.

Suppose that it has a fixed point $x = (x_n)_n$. Then $b_n(g) = x_n - \pi_n(g)x_n$ and $\| \pi_n(g)v_n - v_n \| = \frac1n\|b_n(g)\| \leq \frac{2\|x\|}{n}$ for all $n$ and $g$. So for $n > 2\|x\|$ all $g \in G$ move the unit vector $v_n$ by at most a number $c < 1$. By @cor:kazh-bounded the representation $\pi_n$ has a fixed vector $\neq 0$, a contradiction. So $G$ does not have property (FH).
:::

The first half of the proof uses only a Kazhdan pair. The second half needs a finite set of generators: there are uncountable groups with property (FH), and by @thm:kazh-generated they do not have property (T) [@bekka2008, Section 2.12].

## Trees

A group has property FA if each of its actions on a tree without inversions fixes a vertex (@def:bsth-fa). The next result is due to Watatani [@bekka2008, Section 2.3].

::: corollary cor:kazh-fa (Property (T) implies property FA)
A group with property (FH) has property FA. In particular, a group with property (T) has property FA.
:::

::: proof
Let $G$ act without inversions on a tree with the set $E$ of directed edges. We write $\bar e$ for the edge $e$ in the other direction. Let $\mathcal{H}$ be the real Hilbert space of the functions $f \colon E \to \mathbb{R}$ with $f(\bar e) = -f(e)$ and $\|f\|^2 = \frac12\sum_e f(e)^2 < \infty$. The group acts on it by $(\pi(g)f)(e) = f(g^{-1}e)$.

For two vertices $x$ and $y$ let $c(x, y) \in \mathcal{H}$ have the value $1$ on the directed edges of the path from $x$ to $y$, the value $-1$ on their opposites, and the value $0$ elsewhere. Then
$$ \| c(x, y) \|^2 = d(x, y) , \qquad \pi(g)c(x, y) = c(gx, gy) , \qquad c(x, y) + c(y, z) = c(x, z) . $$
For the last equation follow the paths from $x$ to $y$ and from $y$ to $z$. The edges that we use twice cancel, since we use them in the two directions.

Fix a vertex $x$ and let $b(g) = c(x, gx)$. Then $b(gh) = c(x, gx) + c(gx, ghx) = b(g) + \pi(g)b(h)$, so $b$ is a cocycle. By property (FH) it is bounded, and $d(x, gx) = \|b(g)\|^2$ is bounded. So the paths between the points of the orbit of $x$ form a subtree $X$ of finite diameter that $G$ keeps.

If the diameter of $X$ is at least $2$, then we remove all vertices of valence $1$ and their edges. The rest is a subtree that $G$ keeps, with a diameter that is smaller by $2$. After finitely many steps we have one vertex or one edge. There are no inversions, so $G$ fixes a vertex. The last sentence follows from @thm:kazh-delorme-guichardet, since its first half needs no more than a Kazhdan pair.
:::

::: example ex:kazh-sl2 (The group SL(2, Z))
$SL(2, \mathbb{Z})$ is an amalgam of $\mathbb{Z}/4$ and $\mathbb{Z}/6$ over $\mathbb{Z}/2$ (@thm:bsth-sl2). By @thm:bsth-fa it does not have property FA, so it does not have property (T). Its abelianization is finite, so @cor:kazh-abelian does not show this.
:::

The converse of the corollary is false. By Section 6.8 the infinite group $\langle a, b \mid a^3, b^3, (ab)^3 \rangle$ has property FA. It has a subgroup $\mathbb{Z}^2$ of finite index, so it is amenable (@cor:amen-solvable) and does not have property (T).

::: pitfall
A bounded orbit gives a fixed point in a Hilbert space or in a tree, but not in each metric space. The rotations of a circle by the multiples of an angle have bounded orbits and no fixed point.
:::

::: check chk:kazh-affine
1. Let $\alpha$ be an action of $\mathbb{Z}$ on $\mathcal{H}$ with $b(1) = w$ and the linear part $\pi = 1$. Find $b(k)$. When is there a fixed point?
2. Let $a, b \in \mathcal{H}$ have the distance $2$. Find the centre of the set $\{ a, b \}$ and the number $r$ at $a$, and test @eq:kazh-two-centres for these two points.
3. Which distance do $u(x)$ and $u(y)$ have for $\|x - y\|^2 = 2 \ln 2$? What happens to $\langle u(x), u(y) \rangle$ as $\|x - y\| \to \infty$?
:::
