---
title: Quaternion algebras
---

The one anisotropic form of rank $4$ is the norm of an algebra. We write $\mathsf A_{a, b}$ for the [[quaternion-algebra|quaternion algebra]] of @def:csa-quaternion-algebra, since $(a, b)$ is the symbol in this chapter. It has the basis $1, i, j, ij$ with $i^2 = a$, $j^2 = b$ and $ji = -ij$. By @eq:csa-norm its norm is the quadratic form
$$ N(x_0 + x_1i + x_2j + x_3ij) = x_0^2 - ax_1^2 - bx_2^2 + abx_3^2 , \qquad N \cong \langle 1, -a, -b, ab \rangle . $$ {#eq:lqfm-quaternion-norm}
The norm is multiplicative, $N(xy) = N(x)N(y)$ (@prop:csa-quaternion-norm). By @prop:csa-quaternion-simple there are two cases. If $N$ is isotropic, then $\mathsf A_{a, b} \cong M_2(K)$, the algebra of matrices. If $N$ is anisotropic, then $\mathsf A_{a, b}$ is a division algebra.

A quaternion $x_0 + v$ with $v = x_1i + x_2j + x_3ij$ has the *pure part* $v$. A quaternion is *pure* if $x_0 = 0$. For pure $v$ we have $N(v) = -v^2$.

::: lemma lem:lqfm-quaternion-norm (The norm decides the algebra) {lean="none: Mathlib has quaternion algebras, but not the link between their isomorphism and their norm forms"}
Let $K$ be a field of characteristic not $2$. Two quaternion algebras over $K$ are isomorphic if and only if their norms are equivalent quadratic forms.
:::

::: proof
*From the algebra to the norm.* The pure quaternions can be described without the basis. From $(x_0 + v)^2 = x_0^2 + v^2 + 2x_0v$ and $v^2 = -N(v) \in K$ we see that $x^2 \in K$ if and only if $x_0 = 0$ or $v = 0$. So $x \neq 0$ is pure if and only if $x^2 \in K$ and $x \notin K$. Hence an isomorphism $\varphi : \mathsf A \to \mathsf A'$ of algebras maps pure quaternions to pure quaternions. It is the identity on $K$. So $N(\varphi(x_0 + v)) = x_0^2 - \varphi(v)^2 = x_0^2 - v^2 = N(x_0 + v)$, and the norms are equivalent.

*From the norm to the algebra.* Let $\mathsf A = \mathsf A_{a, b}$ and $\mathsf A'$ have equivalent norms. Let $N_0$ and $N_0'$ be the norms on the spaces $V$ and $V'$ of pure quaternions. Then $N \cong \langle 1 \rangle \perp N_0$ and $N' \cong \langle 1 \rangle \perp N_0'$. By @thm:lqfm-cancellation $N_0 \cong N_0'$. So there is a linear bijection $f : V \to V'$ with $N_0'(f(v)) = N_0(v)$. Put $u = f(i)$ and $w = f(j)$. Then $u^2 = -N_0'(u) = -N_0(i) = a$, and in the same way $w^2 = b$. Now $i$ and $j$ are orthogonal for $N_0$, so $u$ and $w$ are orthogonal for $N_0'$. So $N_0'(u + w) = N_0'(u) + N_0'(w)$, that is, $(u + w)^2 = u^2 + w^2$. This says $uw + wu = 0$. By @lem:csa-quaternion-maps there is a homomorphism $\varphi : \mathsf A_{a, b} \to \mathsf A'$ with $\varphi(i) = u$ and $\varphi(j) = w$. Its kernel is an ideal and does not contain $1$. Since $\mathsf A_{a, b}$ is simple, $\varphi$ is injective. Both algebras have dimension $4$, so $\varphi$ is an isomorphism.
:::

::: theorem thm:lqfm-quaternion (Quaternion algebras over a local field) {lean="none: the proof needs the Hilbert symbol as a norm condition and the norm forms of quaternion algebras, which this library has not stated yet"}
Let $K$ be a local field of characteristic not $2$.

1. For $a, b \in K^\times$ we have $\mathsf A_{a, b} \cong M_2(K)$ if and only if $(a, b) = 1$.
2. Up to isomorphism there is exactly one quaternion algebra $D$ over $K$ that is a division algebra. So $\mathsf A_{a, b} \cong D$ if and only if $(a, b) = -1$.
3. Up to equivalence, the norm of $D$ is the only anisotropic quadratic form of rank $4$ over $K$.
:::

::: proof
1. We show that $N$ is isotropic if and only if $(a, b) = 1$. Let $(a, b) = 1$ and $z^2 = ax^2 + by^2$ with $(x, y, z) \neq 0$. Then $z + xi + yj \neq 0$ has the norm $z^2 - ax^2 - by^2 = 0$. For the converse let $N(x) = 0$ with $x \neq 0$. This means $x_0^2 - ax_1^2 = b\,(x_2^2 - ax_3^2)$. If $a$ is a square, then $(a, b) = 1$. If not, the two sides are the norm of $\alpha = x_0 + x_1\sqrt a$ and $b$ times the norm of $\beta = x_2 + x_3\sqrt a$. If one of $\alpha$ and $\beta$ is $0$, then so is the other one, and $x = 0$. So both are not $0$, and $b = N(\alpha/\beta)$. By @prop:lqfm-norm $(a, b) = 1$.

2. By @thm:lqfm-symbol there are $a, b$ with $(a, b) = -1$, so there is a division algebra. Its norm is anisotropic of rank $4$. By @cor:lqfm-anisotropic all anisotropic forms of rank $4$ are equivalent. So the norms of two such division algebras are equivalent, and the algebras are isomorphic by @lem:lqfm-quaternion-norm.

3. This is the same corollary again.
:::

The first part is valid over each field, if we read $(a, b) = 1$ as the condition of @prop:lqfm-norm. The other two parts are special. Over $\mathbb{Q}$ there are infinitely many quaternion division algebras. Over $\mathbb{R}$ the theorem is true, and $D$ is the algebra of Hamilton. For part 3 over $\mathbb{R}$ we must add "up to sign", because the form $-N$ is anisotropic too.

The theorem explains the discriminant. The norm $\langle 1, -a, -b, ab \rangle$ always has the discriminant $1$, and $\varepsilon = (-1, -1)(a, b)$ by a short computation with @eq:lqfm-rules. So the condition $\varepsilon = (-1, -1)$ for a zero in @thm:lqfm-isotropy is the condition $(a, b) = 1$.

::: example ex:lqfm-hamilton (Hamilton's quaternions at each place)
Let $a = b = -1$. The symbol $(-1, -1)_v$ is $-1$ for $v = 2$ and $v = \infty$, and it is $1$ for odd $p$. So the quaternions with coefficients in $\mathbb{Q}_p$ are the algebra $M_2(\mathbb{Q}_p)$ for odd $p$, and a division algebra for $p = 2$. This is @ex:lqfm-sums-of-squares for $n = 4$ again.

Over $\mathbb{Q}_2$ also $(5, 2) = -1$. So $\mathsf A_{5, 2} \cong \mathsf A_{-1, -1}$. To see this, we look in $\mathsf A_{-1, -1}$ for a pure $u = xi + yj + zij$ with $u^2 = 5$, that is, $x^2 + y^2 + z^2 = -5$. One solution is $u = i + j + \sqrt{-7}\,ij$, since $1 + 1 - 7 = -5$.
:::

## The division algebra from inside

The division algebra $D$ has a valuation, like a field extension of degree $4$. To see it we take a good basis. Let $L = K(\sqrt\eta)$ be the unramified quadratic extension, for a suitable unit $\eta$. For $K = \mathbb{Q}_2$ we take $\eta = 5$. By @prop:lunr-norm-units $(\eta, \pi) = -1$. So $D \cong \mathsf A_{\eta, \pi}$. The elements $x_0 + x_1i$ form a copy of $L$, and each $x \in D$ is $x = \alpha + \beta j$ with $\alpha, \beta \in L$. Here $j\alpha = \bar\alpha j$, where $\bar\alpha$ is the conjugate, and $j^2 = \pi$. Then @eq:lqfm-quaternion-norm reads
$$ N(\alpha + \beta j) = N_{L/K}(\alpha) - \pi N_{L/K}(\beta) . $$ {#eq:lqfm-norm-pair}

::: proposition prop:lqfm-quaternion-valuation (The valuation of the division algebra) {lean="none: the proof is long and is left to a later pass"}
Let $D = \mathsf A_{\eta, \pi}$ be as above, and let $w(x) = v_K(N(x))$ for $x \in D$, with $w(0) = \infty$. Then
$$ w(\alpha + \beta j) = \min\bigl( 2v_L(\alpha),\ 2v_L(\beta) + 1 \bigr) , $$ {#eq:lqfm-quaternion-valuation}
and $w(xy) = w(x) + w(y)$ and $w(x + y) \geq \min( w(x), w(y) )$ for all $x, y \in D$. The set $\mathcal{O}_D = \{ x : w(x) \geq 0 \}$ is the ring $\mathcal{O}_L \oplus \mathcal{O}_Lj$. The elements with $w(x) \geq 1$ are the ideal $j\mathcal{O}_D$, and $\mathcal{O}_D/j\mathcal{O}_D$ is the field with $q^2$ elements.
:::

::: proof
As $L/K$ is unramified, $v_K(N_{L/K}(\alpha)) = 2v_L(\alpha)$. So the first term in @eq:lqfm-norm-pair has an even valuation and the second one an odd valuation. They are different, so the valuation of the sum is the smaller one. This is @eq:lqfm-quaternion-valuation. The rule for products holds because $N$ is multiplicative. The rule for sums follows from @eq:lqfm-quaternion-valuation, because $v_L$ has this property for the coordinates $\alpha$ and $\beta$.

By @eq:lqfm-quaternion-valuation $w(x) \geq 0$ means $v_L(\alpha) \geq 0$ and $v_L(\beta) \geq 0$. The two rules show that $\mathcal{O}_D$ is a ring. The elements with $w(x) \geq 1$ are those with $v_L(\alpha) \geq 1$. Since $w(j) = 1$, they are the elements $jy$ with $w(y) \geq 0$. The quotient is $\mathcal{O}_L/\pi\mathcal{O}_L$, the residue field of $L$.
:::

@fig:lqfm-quaternion shows the levels of the basis vectors for $K = \mathbb{Q}_2$.

::: figure fig:lqfm-quaternion {fig=t5-lqfm-quaternion width=0.8}
The basis $1, i, j, ij$ of the division algebra $\mathsf A_{5, 2}$ over $\mathbb{Q}_2$, with $i^2 = 5$ and $j^2 = 2$, and its multiples by powers of $2$. The height is the valuation $w$ of the norm. Multiplication by $j$ goes up by one level, and multiplication by $2$ goes up by two levels.
:::

::: example ex:lqfm-quaternion-levels (Levels over $\mathbb{Q}_2$)
In $\mathsf A_{5, 2}$ the norms of $1, i, j, ij$ are $1, -5, -2, 10$. So their levels are $0, 0, 1, 1$, as in the figure. The levels in an orthogonal basis do not show all of $\mathcal{O}_D$. The element $1 + i$ has the norm $1 - 5 = -4$ and the level $2$, although $1$ and $i$ have the level $0$. So $\frac{1 + i}2$ has the level $0$ and is in $\mathcal{O}_D$. In $L$ it is $\frac{1 + \sqrt5}2$, a root of $x^2 - x - 1$.
:::

In the language of Chapter 6, $D$ has the residue degree $2$ and the ramification index $2$ over $K$, and $2 \cdot 2 = 4$ is its dimension. What is new in $D$ is the relation $j\alpha = \bar\alpha j$: conjugation by $j$ acts on the residue field as the Frobenius map $c \mapsto c^q$. In a field it is the identity.

::: corollary cor:lqfm-quaternion-fields (All quadratic extensions in one algebra) {lean="none: the proof needs the uniqueness of the quaternion division algebra, which this library has not stated yet"}
Let $K$ be a local field of characteristic not $2$, let $D$ be its quaternion division algebra, and let $c \in K^\times$ be not a square. Then there is a $u \in D$ with $u^2 = c$. So $D$ contains a copy of each quadratic extension of $K$.
:::

::: proof
Let $D \cong \mathsf A_{a, b}$. For a pure quaternion $u$ we have $u^2 = ax_1^2 + bx_2^2 - abx_3^2$. This form of rank $3$ has the discriminant $-1$. By @cor:lqfm-values it represents each class except possibly $-(-1) = 1$. So it represents $c$. The elements $x + yu$ with $x, y \in K$ form a field isomorphic to $K(\sqrt c)$.
:::

Over $\mathbb{Q}_2$ one algebra of dimension $4$ contains all seven quadratic fields. In T6 the classes of central division algebras over $K$ become a group, the Brauer group. For a local field it is $\mathbb{Q}/\mathbb{Z}$, and the class of $D$ is its only element of order $2$.

::: check chk:lqfm-quaternion
1. For which places $v$ of $\mathbb{Q}$ is $\mathsf A_{-1, 3}$ over $\mathbb{Q}_v$ a division algebra?
2. Find the level $w(x)$ of $x = 2 + i + 3j$ and of $x = 3 + i + 2j$ in $\mathsf A_{5, 2}$ over $\mathbb{Q}_2$.
3. Let $D$ be the quaternion division algebra over a local field $K$. Show that each $c \in K^\times$ is the norm of an element of $D$.
:::
