---
title: Counting
---

Now we return to forms. Over a finite field we count the singular points and the maximal totally singular subspaces. The method is induction. We split off a plane spanned by two singular vectors, and the rest of the space carries a form of the same kind with a rank that is one less. In this section $V$, $F$ and the form are as in one of the cases (a), (b), (c) of @sec:shlt-forms. But we allow every value of $r$, also $r = 0$ and $r = 1$.

## Splitting off a plane

::: lemma lem:shlt-split (Splitting off a hyperbolic plane) {lean="none: this library has not stated it yet"}
Let $x \ne 0$ be a singular vector. Then there is a singular vector $y$ with $B(x, y) = 1$. For each such $y$ let $P = \langle x, y \rangle$ and $W = P^\perp$. Then:

1. $V = P \oplus W$, and $x^\perp = \langle x \rangle \oplus W$;
2. the restriction of the form to $W$ is of the same kind as on $V$, and it satisfies the same condition (a), (b) or (c);
3. the largest dimension of a totally singular subspace of $W$ is $r - 1$.
:::

::: proof
The vector $y$ comes from the proof of P3 in @thm:shlt-forms, which does not use $r \ge 2$. Let $\varepsilon = B(y, x)$. Then $\varepsilon = -1$ in case (a) and $\varepsilon = 1$ in the cases (b) and (c). Also $B(x, x) = B(y, y) = 0$.

1. For $v \in V$ let $\beta = B(x, v)$ and $\alpha = B(y, v) / \varepsilon$. Then $w = v - \alpha x - \beta y$ has $B(x, w) = \beta - \beta = 0$ and $B(y, w) = B(y, v) - \alpha \varepsilon = 0$. So $w \in W$ and $V = P + W$. If $\alpha x + \beta y \in W$, then $B(x, \alpha x + \beta y) = \beta = 0$ and $B(y, \alpha x) = \alpha \varepsilon = 0$. So $P \cap W = 0$. A vector $\alpha x + \beta y + w$ lies in $x^\perp$ if and only if $\beta = 0$.
2. If $w \in W$ has $B(w, W) = 0$, then also $B(w, P) = 0$, so $B(w, V) = 0$. In the cases (a) and (b) this gives $w = 0$. In case (c) a vector $w \ne 0$ with $B(w, V) = 0$ has $Q(w) \ne 0$. So the condition holds on $W$.
3. Let $U'$ be a totally singular subspace of $W$. Then $\langle x \rangle \oplus U'$ is totally singular, since $x \perp W$ and, in case (c), $Q(\alpha x + u) = \alpha^2 Q(x) + \alpha B(x, u) + Q(u) = Q(u)$. Conversely, let $U$ be totally singular of dimension $r$. The vectors $u \in U$ with $B(x, u) = 0$ form a subspace of dimension at least $r - 1$, and together with $x$ they span a totally singular subspace $U_1$. If $x \in U$, then $U_1 = U$. If $x \notin U$, then $\dim U_1 \ge (r - 1) + 1$. In both cases $\dim U_1 = r$, since $r$ is the largest dimension. Let $\pi : x^\perp \to W$ be the projection along $\langle x \rangle$. For $u = \alpha x + w$ in $x^\perp$ we have $Q(u) = Q(w)$ in case (c) and $B(u, u') = B(w, w')$ for $u' = \alpha' x + w'$. So $\pi(U_1)$ is totally singular. Its dimension is $r - 1$, since $x \in U_1$ spans the kernel of $\pi$ on $U_1$.
:::

The subspace $P$ is a hyperbolic plane: in the basis $x, y$ the form is $x_1 y_1$ in case (c). We apply the lemma $r$ times. This gives
$$ V = P_1 \oplus P_2 \oplus \dots \oplus P_r \oplus W_0, $$
where the summands are orthogonal, each $P_i$ is a hyperbolic plane, and $W_0$ carries a form of the same kind without singular vectors other than $0$. So $m = 2r + \dim W_0$. The lines through the point $\langle x \rangle$ correspond to the singular points $\langle w \rangle$ of $W$, by $\langle w \rangle \mapsto \langle x, w \rangle$. So $W$ is a model of the residue of $\langle x \rangle$ in @prop:shlt-residue, and the induction below is an induction over residues.

## The anisotropic part over a finite field

Over $\mathbb{F}_q$ the space $W_0$ is small. For alternating forms $W_0 = 0$, since each vector is singular. For quadratic forms we need a lemma. It uses two facts on $\mathbb{F}_q$. For $a \in \mathbb{F}_q$ we have $a^{q - 1} = 1$ if $a \ne 0$, since the group $\mathbb{F}_q^\times$ has order $q - 1$. And for $0 \le k < q - 1$ we have
$$ \sum_{t \in \mathbb{F}_q} t^k = 0, $$ {#eq:shlt-power-sum}
with $0^0 = 1$. For $k = 0$ the sum is $q = 0$. For $0 < k < q - 1$ the term for $t = 0$ is $0$, so the sum is the sum $S$ over $\mathbb{F}_q^\times$. Let $g$ generate the cyclic group $\mathbb{F}_q^\times$ (@prop:ffld-generators). Then $g^k \ne 1$. Multiplication by $g$ permutes $\mathbb{F}_q^\times$, so $S$ satisfies $g^k S = S$, and $S = 0$.

::: lemma lem:shlt-three-variables (Three variables have a zero) {lean="none: this library has not stated it yet"}
Each quadratic form on $\mathbb{F}_q^3$ has a zero $x \ne 0$.
:::

::: proof
Let $N$ be the number of $x \in \mathbb{F}_q^3$ with $Q(x) = 0$, and let $p$ be the characteristic. By the first fact, $1 - Q(x)^{q - 1}$ is $1$ if $Q(x) = 0$ and $0$ otherwise. So in $\mathbb{F}_q$
$$ N \cdot 1 = \sum_{x} \big( 1 - Q(x)^{q - 1} \big) = q^3 - \sum_x Q(x)^{q - 1}. $$
The first term is $0$ in $\mathbb{F}_q$. The polynomial $Q^{q - 1}$ has degree at most $2(q - 1)$. It is a sum of monomials $c \, x_1^{k_1} x_2^{k_2} x_3^{k_3}$ with $k_1 + k_2 + k_3 \le 2 (q - 1) < 3 (q - 1)$, so some $k_i < q - 1$. The sum of such a monomial over all $x$ is $c \prod_{i} \sum_{t} t^{k_i}$, and this is $0$ by @eq:shlt-power-sum. So $N \cdot 1 = 0$ in $\mathbb{F}_q$, and $p$ divides $N$. Since $Q(0) = 0$, we have $N \ge 1$, so $N \ge p \ge 2$.
:::

So for a quadratic form $\dim W_0 \le 2$. For a Hermitian form, $\sigma$ has order $2$ in the group of the automorphisms of $\mathbb{F}_q$. If $q = p^k$, this group is cyclic of order $k$, generated by $t \mapsto t^p$ (@thm:ffld-galois-cyclic). A cyclic group has at most one element of order $2$, and it has one only for even $k$. So $q = s^2$ with $s = p^{k/2}$, and $\sigma(t) = t^s$. The elements fixed by $\sigma$ form the subfield $\mathbb{F}_s$, and $B(w, w) \in \mathbb{F}_s$ for each $w$. The norm $N(t) = \sigma(t) t = t^{s + 1}$ maps $\mathbb{F}_q^\times$ onto $\mathbb{F}_s^\times$. Indeed $N(t)^{s - 1} = t^{q - 1} = 1$, so $N(t) \in \mathbb{F}_s$. If $g$ generates $\mathbb{F}_q^\times$, then $N(g) = g^{s + 1}$ has the order $s - 1$, so it generates $\mathbb{F}_s^\times$.

Let $w_1, w_2 \in W_0$ be independent in the Hermitian case. Then $a = B(w_1, w_1) \ne 0$. We replace $w_2$ by $w_2 - (B(w_1, w_2)/a) w_1$, so that $B(w_1, w_2) = 0$. Let $b = B(w_2, w_2) \ne 0$. Then
$$ B(t w_1 + w_2, t w_1 + w_2) = N(t) a + b . $$
Here $a, b \in \mathbb{F}_s^\times$, so $-b/a \in \mathbb{F}_s^\times$, and there is a $t$ with $N(t) = -b / a$. This is a singular vector $t w_1 + w_2 \ne 0$. So $\dim W_0 \le 1$ for a Hermitian form.

## The numbers

Let $n = r$ and $d = m - 2n$, so $d = \dim W_0$. Let $c = 1$ for alternating forms, $c = 0$ for quadratic forms and $c = \frac{1}{2}$ for Hermitian forms, and put $e = d + c$. So we have six families, as in @fig:shlt-counts. For a Hermitian form $q = s^2$, and $q^{1/2} = s$.

- Alternating form on $\mathbb{F}_q^{2n}$: $e = 1$.
- Quadratic form on $\mathbb{F}_q^{m}$: $e = 0, 1, 2$ for $m = 2n, 2n + 1, 2n + 2$. They are called hyperbolic, parabolic and elliptic.
- Hermitian form on $\mathbb{F}_q^{m}$: $e = \frac{1}{2}, \frac{3}{2}$ for $m = 2n, 2n + 1$.

::: figure fig:shlt-counts {fig=g25-shlt-counts width=0.95}
The six families of finite polar spaces of rank $n$. For each family the table gives the dimension $m$ of $V$, the form on $W_0$ and the number $e$. It also gives the numbers of points and of maximal singular subspaces ("max.") in rank $2$ and in rank $3$. These numbers are for $q = 4$ in the Hermitian families and for $q = 2$ in the others. "Even" and "odd" refer to $m$, and $s = q^{1/2}$.
:::

All six families occur, for each $n \ge 1$. The program uses the following forms. The quadratic forms are $x_1 y_1 + \dots + x_n y_n$ plus $0$, plus $x_0^2$, or plus $x_0^2 + a x_0 y_0 + b y_0^2$ with $t^2 + a t + b$ irreducible. The alternating form is $\sum_i (x_i y_i' - x_i' y_i)$. In these cases the coordinates give the splitting into $n$ hyperbolic planes and a space $W_0$ without singular vectors, so by part 3 of @lem:shlt-split the rank is $n$. The Hermitian forms are $\sum_i \sigma(x_i) y_i$ on $\mathbb{F}_q^{2n}$ and on $\mathbb{F}_q^{2n + 1}$. Here $m = 2r + d$ with $d \le 1$ gives $r = n$.

::: theorem thm:shlt-counts (Points and maximal subspaces) {lean="none: this library has not stated it yet"}
Let the form be as in (a), (b) or (c) over $\mathbb{F}_q$, with $r = n \ge 0$ and with $e$ as above. Then the number of singular points is
$$ \frac{(q^n - 1)(q^{n + e - 1} + 1)}{q - 1}, $$
and the number of totally singular subspaces of dimension $n$ is
$$ \prod_{i = 0}^{n - 1} (q^{i + e} + 1). $$
:::

::: proof
We use induction on $n$. For $n = 0$ there is no singular point, and the zero subspace is the only totally singular subspace of dimension $0$. Both formulas give this. Let $n \ge 1$. Then $V$ has a singular vector $x \ne 0$. We take $y$, $P$ and $W$ as in @lem:shlt-split. The form on $W$ has rank $n - 1$ and the same $d$ and $c$, so the same $e$. By induction, $W$ has $P_{n - 1} = (q^{n - 1} - 1)(q^{n + e - 2} + 1)/(q - 1)$ singular points and $M_{n - 1}$ maximal totally singular subspaces, with the formulas of the theorem.

We count the singular points of $V$ in three kinds. The first kind is $\langle x \rangle$ itself. The second kind are the singular points $\ne \langle x \rangle$ in $x^\perp = \langle x \rangle \oplus W$. A vector $\alpha x + w$ is singular if and only if $w$ is singular. So these points are the points $\langle \alpha x + w \rangle$ with $\langle w \rangle$ a singular point of $W$ and $\alpha \in \mathbb{F}_q$. There are $q P_{n - 1}$ of them.

The third kind are the singular points outside $x^\perp$. Each of them has exactly one vector $v$ with $B(x, v) = 1$, and this vector is $v = \alpha x + y + w$ with $w \in W$. For each $w$ we count the $\alpha$ such that $v$ is singular.

- In case (a) each $\alpha$ works, so there are $q$ of them.
- In case (c), $Q(v) = \alpha + Q(w)$, so only $\alpha = -Q(w)$ works.
- In case (b), $B(v, v) = \alpha + \sigma(\alpha) + B(w, w)$. The trace $\alpha \mapsto \alpha + \sigma(\alpha)$ is a linear map from $\mathbb{F}_q$ onto $\mathbb{F}_s$ by the proof of @thm:shlt-forms, with a kernel of $q / s = s$ elements. So $s$ values of $\alpha$ work.

In all cases this is $q^c$ values, and there are $q^{m - 2}$ vectors $w$. Since $m - 2 = 2n - 2 + d$, the number of singular points is
$$ P_n = 1 + q P_{n - 1} + q^{2n - 2 + e}. $$ {#eq:shlt-point-recursion}
We put the formula for $P_{n - 1}$ into the right side and multiply by $q - 1$:
$$ (q - 1) + (q^n - q)(q^{n + e - 2} + 1) + (q - 1) q^{2n - 2 + e} = q^{2n + e - 1} + q^n - q^{n + e - 1} - 1. $$
This is $(q^n - 1)(q^{n + e - 1} + 1)$, as claimed.

For the maximal subspaces, let $\pi$ be the projection of $x^\perp = \langle x \rangle \oplus W$ onto $W$ along $\langle x \rangle$. We show first that $U \mapsto \pi(U)$ is a bijection from the totally singular subspaces $U$ of dimension $n$ with $x \in U$ to the totally singular subspaces of dimension $n - 1$ of $W$. Such a $U$ lies in $x^\perp$, and $\pi(U)$ is totally singular of dimension $n - 1$, as in the proof of @lem:shlt-split. For $u = \alpha x + w \in U$ we have $w = u - \alpha x \in U$, so $U = \langle x \rangle \oplus \pi(U)$. Conversely, for each totally singular $U'$ of dimension $n - 1$ in $W$, the subspace $\langle x \rangle \oplus U'$ is totally singular of dimension $n$, with $\pi(\langle x \rangle \oplus U') = U'$. So there are $M_{n - 1}$ such $U$, for each singular point.

Now we count the pairs of a singular point and a totally singular subspace of dimension $n$ that contains it. Each such subspace has $(q^n - 1)/(q - 1)$ points. So $M_n (q^n - 1)/(q - 1) = P_n M_{n - 1}$, and
$$ M_n = (q^{n + e - 1} + 1) \, M_{n - 1}. $$
With $M_0 = 1$ this gives the product.
:::

In rank $1$ there are $q^e + 1$ singular points. So the number $e$ measures the size of the polar space of rank $1$ at the bottom of the induction.

## Examples

The program makes the singular points and the totally singular subspaces of all six families for $n = 2, 3$ and $q = 2, 3, 4$, with $q = 4$ only for the Hermitian families. It finds the numbers of the theorem in each case. Here are some of them.

::: example ex:shlt-count-examples (Some counts)
- The grid over $\mathbb{F}_3$: $n = 2$, $e = 0$. The formula gives $(9 - 1)(3 + 1)/2 = 16$ points and $(1 + 1)(3 + 1) = 8$ lines.
- The alternating form on $\mathbb{F}_2^4$: $e = 1$, with $(4 - 1)(4 + 1) = 15$ points and $(2 + 1)(4 + 1) = 15$ lines, as in @ex:shlt-doily.
- The Hermitian surface over $\mathbb{F}_4$ of @ex:shlt-hermitian-surface: $n = 2$, $e = \frac{1}{2}$, with $(16 - 1)(8 + 1)/3 = 45$ points and $(2 + 1)(8 + 1) = 27$ lines.
- The elliptic quadric on $\mathbb{F}_2^6$: $n = 2$, $e = 2$, with $(4 - 1)(8 + 1) = 27$ points and $(4 + 1)(8 + 1) = 45$ lines.
- The hyperbolic quadric on $\mathbb{F}_2^6$: $n = 3$, $e = 0$, with $(8 - 1)(4 + 1) = 35$ points and $(1 + 1)(2 + 1)(4 + 1) = 30$ planes.
:::

Some of these numbers repeat in other places. The Hermitian surface has $45$ points and $27$ lines, and the elliptic quadric has $27$ points and $45$ lines. In fact the two are dual to each other: there is a bijection from the points of one to the lines of the other that keeps incidence. Cameron gives an outline of the proof, by a twist of the Klein correspondence of @sec:shlt-klein [@cameronpps, Theorem 8.4]. The hyperbolic quadric on $\mathbb{F}_2^6$ has $35$ points and $30$ planes. The space $\mathbf{P}^3(\mathbb{F}_2)$ has $35$ lines, $15$ points and $15$ planes (@ex:vebl-fifteen). This is no accident, and @sec:shlt-klein explains it.

::: check chk:shlt-counts
1. How many points and lines has the polar space of the alternating form on $\mathbb{F}_3^4$? How many lines go through a point?
2. Why does the Hermitian case need a field with a square number of elements?
3. Compute $M_n$ for the hyperbolic quadric on $\mathbb{F}_q^{2n}$. Check it for the grid.
:::
