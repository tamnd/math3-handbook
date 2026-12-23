---
title: Banach algebras
---

The Wiener algebra, the operators on a Banach space and the continuous functions on a compact space have the same structure: a complete norm and a product that the norm controls. This section defines that structure, and it extends the spectrum and Gelfand's formula of Chapter 8 to it.

::: definition def:gelf-banach-algebra (Banach algebra)
A **Banach algebra** is a complex Banach space $A$ with a product $(a, b) \mapsto a b$ that is associative and bilinear and satisfies
$$ \lVert a b \rVert \le \lVert a \rVert \, \lVert b \rVert \qquad (a, b \in A) . $$
A unit of $A$ is an element $1$ with $1 a = a 1 = a$ for each $a$ and $\lVert 1 \rVert = 1$. The algebra is commutative if $a b = b a$ for all $a, b$. An element $a$ is invertible if $a b = b a = 1$ for some $b \in A$, its inverse $a^{-1}$.
:::

::: lean def:gelf-banach-algebra
:::

A unit is unique: if $1$ and $1'$ are units, then $1 = 1 \cdot 1' = 1'$. The inequality makes the product continuous: $\lVert a b - a' b' \rVert \le \lVert a - a' \rVert \lVert b \rVert + \lVert a' \rVert \lVert b - b' \rVert$. In this chapter each Banach algebra has a unit, unless we say otherwise. A closed subalgebra of $A$ that contains $1$ is again a Banach algebra.

## Four examples

1. For a Banach space $X \ne \{0\}$, the bounded operators $B(X)$ with the operator norm and the product $S T = S \circ T$ form a Banach algebra with the unit $I$. The inequality $\lVert S T \rVert \le \lVert S \rVert \lVert T \rVert$ holds by the definition of the norm. If $\dim X \ge 2$, then $B(X)$ is not commutative.
2. For a compact Hausdorff space $K$, the continuous functions $C(K)$ with the maximum norm and the pointwise product form a commutative Banach algebra. The unit is the constant function $1$, and $\lVert f g \rVert_\infty \le \lVert f \rVert_\infty \lVert g \rVert_\infty$.
3. The space $\ell^1(\mathbb{Z})$ with the convolution
$$ (x * y)_n = \sum_{k \in \mathbb{Z}} x_k \, y_{n - k} $$ {#eq:gelf-convolution}
is a commutative Banach algebra. The estimate of Section 11.1 gives $\lVert x * y \rVert_1 \le \lVert x \rVert_1 \lVert y \rVert_1$. The unit is $e_0$, and $e_m * e_n = e_{m + n}$. The map $x \mapsto \sum_n x_n e^{i n t}$ is a linear bijection of $\ell^1(\mathbb{Z})$ onto $W$ that keeps the norm, and by @eq:gelf-product it sends $x * y$ to the product of the functions. So $W$ and $\ell^1(\mathbb{Z})$ are the same Banach algebra. The sequences with $x_n = 0$ for $n < 0$ form a closed subalgebra $\ell^1(\mathbb{N})$, since for them the sum in @eq:gelf-convolution runs over $0 \le k \le n$.
4. Let $\overline{\mathbb{D}}$ be the closed unit disc. The disc algebra $\mathcal{A}(\mathbb{D})$ is the closure of the polynomials in $C(\overline{\mathbb{D}})$. It is a closed subalgebra of $C(\overline{\mathbb{D}})$ that contains $1$, so it is a commutative Banach algebra.

@fig:gelf-algebras shows the four commutative examples, each with the compact space that Section 11.3 attaches to it. For $\ell^1(\mathbb{Z})$ this space is the circle, and for $\ell^1(\mathbb{N})$ and $\mathcal{A}(\mathbb{D})$ it is the closed disc.

::: figure fig:gelf-algebras {fig=n7-gelf-algebras width=0.95}
Four commutative Banach algebras and their character spaces: $C(K)$ with a compact space $K$, here a closed interval; $\ell^1(\mathbb{Z})$ with the unit circle; $\ell^1(\mathbb{N})$ and the disc algebra, each with the closed unit disc. In each panel the marked point is one character.
:::

## Invertible elements

Let $G(A)$ be the set of the invertible elements of $A$. If $a, b \in G(A)$, then $a b \in G(A)$, with the inverse $b^{-1} a^{-1}$. The Neumann series of N3 (@prop:cmap-neumann) works in each Banach algebra.

::: proposition prop:gelf-units-open (The invertible elements form an open set)
1. If $\lVert a \rVert < 1$, then $1 - a$ is invertible, $(1 - a)^{-1} = \sum_{n=0}^{\infty} a^n$, and $\lVert (1 - a)^{-1} \rVert \le 1/(1 - \lVert a \rVert)$.
2. Let $a \in G(A)$ and $\lVert b - a \rVert < 1 / \lVert a^{-1} \rVert$. Then $b \in G(A)$. So $G(A)$ is open.
3. In part 2, let $q = \lVert a^{-1} \rVert \lVert b - a \rVert$. Then $\lVert b^{-1} - a^{-1} \rVert \le \lVert a^{-1} \rVert \, q / (1 - q)$. So the map $a \mapsto a^{-1}$ is continuous on $G(A)$.
:::

::: proof
Part 1 is the proof of @prop:cmap-neumann word for word, with $a$ in place of the operator. Since $\lVert a^n \rVert \le \lVert a \rVert^n$, the partial sums $s_N = \sum_{n \le N} a^n$ form a Cauchy sequence, and $(1 - a) s_N = s_N (1 - a) = 1 - a^{N+1} \to 1$.

For part 2, let $c = a^{-1} (a - b)$. Then $\lVert c \rVert \le q < 1$, and $b = a (1 - c)$ is a product of two invertible elements, by part 1.

For part 3, $b^{-1} = (1 - c)^{-1} a^{-1}$, so
$$ b^{-1} - a^{-1} = \big( (1 - c)^{-1} - 1 \big) a^{-1} = \sum_{n=1}^{\infty} c^n a^{-1} , $$
with norm at most $\sum_{n \ge 1} q^n \lVert a^{-1} \rVert = \lVert a^{-1} \rVert q / (1 - q)$.
:::

::: lean prop:gelf-units-open
:::

The ball of part 2 can reach the set of the elements that are not invertible. @fig:gelf-units shows this in the algebra of the complex $2 \times 2$ matrices with the operator norm, for $a = \operatorname{diag}(2, 1)$, so $\lVert a^{-1} \rVert = 1$. It draws the plane of the real symmetric matrices $\begin{pmatrix} 2 + s & t \\ t & 1 + s \end{pmatrix}$. The difference from $a$ has the eigenvalues $s \pm t$, so the ball is the square $|s| + |t| < 1$. The matrices that are not invertible satisfy $(2 + s)(1 + s) = t^2$, and this curve touches the square at $s = -1$, $t = 0$.

::: figure fig:gelf-units {fig=n7-gelf-units width=0.6}
The plane of the symmetric matrices with the diagonal $(2 + s, 1 + s)$ and the entries $t$ off the diagonal. The shaded square is the ball of part 2 of @prop:gelf-units-open about $\operatorname{diag}(2, 1)$. The two curves form the set of the matrices that are not invertible. It touches the square at one corner.
:::

## The spectrum

The spectrum is defined as in Chapter 8. For $a \in A$, $\sigma(a)$ is the set of the $z \in \mathbb{C}$ for which $z - a$ is not invertible, and $r(a) = \max \{ |z| : z \in \sigma(a) \}$ is the spectral radius. For $A = B(X)$, an operator is invertible in $B(X)$ exactly when it is a bijection, by the bounded inverse theorem (@thm:omap-bounded-inverse). So $\sigma(T)$ is the spectrum of @def:sptr-spectrum. On $\mathbb{C} \setminus \sigma(a)$ let $R(z) = (z - a)^{-1}$.

@exr:sptr-gelfand-ring asked for the next two results. We now prove them. The proofs of Sections 8.4 and 8.5 carry over with three changes: $a$ in place of $T$, $1$ in place of $I$, and a functional $f \in A^*$ applied to $R(z)$ in place of $f(R(z) x)$.

::: proposition prop:gelf-spectrum (The spectrum is compact and not empty)
For each $a \in A$, $\sigma(a)$ is a compact and nonempty subset of the disc $|z| \le \lVert a \rVert$.
:::

::: proof
For $|z| > \lVert a \rVert$, write $z - a = z (1 - a / z)$. It is invertible by part 1 of @prop:gelf-units-open. By part 2, the complement of $\sigma(a)$ is open. So $\sigma(a)$ is closed and bounded, as in @thm:sptr-closed-bounded, and the resolvent is continuous by part 3.

The resolvent identity @prop:sptr-resolvent-identity holds with the same proof. For $f \in A^*$, part 1 of @lem:sptr-cauchy-riemann holds for $g(z) = f(R(z))$, with $f(R(z)^2)$ in place of $f(R(z)^2 x)$. Suppose that $\sigma(a)$ is empty. Then the proof of @thm:sptr-nonempty gives $f(a^{-1}) = 0$ for each $f \in A^*$. Here $a^{-1} \ne 0$, since $a a^{-1} = 1 \ne 0$. A norming functional (@exr:hahn-complex-real) gives an $f$ with $f(a^{-1}) = \lVert a^{-1} \rVert \ne 0$, a contradiction.
:::

::: lean prop:gelf-spectrum
:::

::: proposition prop:gelf-radius (Gelfand's formula)
For each $a \in A$,
$$ r(a) = \lim_{n \to \infty} \lVert a^n \rVert^{1/n} = \inf_{n \ge 1} \lVert a^n \rVert^{1/n} . $$
:::

::: proof
The proof of @prop:sptr-polynomial-mapping gives $z^n \in \sigma(a^n)$ for $z \in \sigma(a)$, so $r(a)^n \le r(a^n) \le \lVert a^n \rVert$. For the other bound, follow the proof of @thm:sptr-gelfand with $h(z) = z^{n+1} f(R(z))$ and $f \in A^*$. The mean of $h$ on a large circle is $f(a^n)$, so $|f(a^n)| \le C_\rho \rho^{n+1} \lVert f \rVert$. A norming functional with $f(a^n) = \lVert a^n \rVert$ and $\lVert f \rVert = 1$ gives $\lVert a^n \rVert \le C_\rho \rho^{n+1}$ for each $\rho > r(a)$.
:::

::: lean prop:gelf-radius
:::

The spectrum depends on the algebra. In $C(\mathbb{T})$ the function $z$ has an inverse $\overline{z}$, and its spectrum is $\mathbb{T}$. In the disc algebra its spectrum is $\overline{\mathbb{D}}$. Part 3 of @exr:sptr-gelfand-ring showed this for the closure of the polynomials in $C(\mathbb{T})$, which is the disc algebra restricted to the circle, by the maximum modulus principle. Section 11.4 finds the same effect for $e_1$ in $\ell^1(\mathbb{Z})$ and in $\ell^1(\mathbb{N})$.

## The Gelfand-Mazur theorem

A Banach algebra in which each nonzero element is invertible is called a Banach division algebra. The next result is the **Gelfand-Mazur theorem**.

::: theorem thm:gelf-mazur (Gelfand-Mazur)
Let $A$ be a Banach algebra with unit in which each nonzero element is invertible. Then $A = \{ z 1 : z \in \mathbb{C} \}$.
:::

::: proof
Let $a \in A$. By @prop:gelf-spectrum there is a $z \in \sigma(a)$. Then $z - a$ is not invertible, so $z - a = 0$ and $a = z 1$.
:::

::: lean thm:gelf-mazur
:::

The theorem needs complex scalars. Over the real numbers, $\mathbb{C}$ is a Banach division algebra of dimension $2$. Section 11.3 applies the theorem to the quotients of a commutative Banach algebra.

::: check chk:gelf-algebras
1. Let $\lVert a \rVert < 1$. Show that $\lVert (1 - a)^{-1} - 1 \rVert \le \lVert a \rVert / (1 - \lVert a \rVert)$.
2. Find $\sigma(f)$ and $r(f)$ for $f(s) = s^2$ in $C[-1, 2]$, and check Gelfand's formula.
3. Let $N$ be the $2 \times 2$ matrix with the entry $1$ in the corner above the diagonal and $0$ elsewhere. Find $\sigma(N)$, $r(N)$ and $\lVert N \rVert$ in $B(\mathbb{C}^2)$.
:::
