---
title: The formula of Baker, Campbell and Hausdorff
---

We look for $Z$ with $\exp Z = \exp X \exp Y$. The plan is to follow the curve $\exp(sX) \exp(sY)$ from $s = 0$ to $s = 1$. The previous section turns its velocity into a differential equation for $Z(s)$ that contains only brackets.

## A norm that fits the bracket

Choose a norm on $\mathfrak{g}$ and a constant $C > 0$ with
$$ |[X, Y]| \le C \, |X| \, |Y| \qquad \text{for all } X, Y \in \mathfrak{g} . $$ {#eq:gexp-norm}
Each norm has such a constant, because the bracket is bilinear and $\mathfrak{g}$ has finite dimension. The norm $C|\cdot|$ has the constant $1$. By @eq:gexp-norm the operator $\operatorname{ad} X$ has a norm of at most $C|X|$.

::: example ex:gexp-constants (Two constants)
1. On $\mathfrak{so}(3) \cong \mathbb{R}^3$ with the length of vectors, $|\mathbf{a} \times \mathbf{b}| \le |\mathbf{a}| \, |\mathbf{b}|$, so $C = 1$. There is equality for perpendicular vectors, so no smaller constant works.
2. Let $\mathfrak{g}$ be a Lie algebra of matrices with a norm that satisfies $|AB| \le |A| |B|$. Then $|AB - BA| \le 2|A||B|$, so $C = 2$ works. For the operator norm on $M(2, \mathbb{R})$ no smaller constant works. The matrices $S = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ and $D = \operatorname{diag}(1, -1)$ have the norm $1$, and $SD - DS = 2\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ has the norm $2$.
:::

## The integral

The series
$$ \ell(w) = \frac{\log w}{w - 1} = \sum_{k \ge 0} \frac{(-1)^k (w - 1)^k}{k + 1} $$ {#eq:gexp-ell}
converges for $|w - 1| < 1$. For $|z| < \ln 2$ we have $|e^z - 1| \le e^{|z|} - 1 < 1$ and $\log e^z = z$, so
$$ \ell(e^z) \cdot \frac{e^z - 1}{z} = 1 . $$ {#eq:gexp-inverse-series}
This is an identity of convergent power series in $z$, so it also holds for a linear map in place of $z$ if its norm is less than $\ln 2$. In the same way $\log(e^A) = A$ if $|A| < \ln 2$, and $e^{\log W} = W$ if $|W - 1| < 1$.

::: theorem thm:gexp-bch-integral (The product as an integral) {lean="none: the statement uses the local product X * Y of the Baker, Campbell and Hausdorff formula, which this library has not defined yet"}
Let $X, Y \in \mathfrak{g}$ with $C(|X| + |Y|) < \ln 2$, and let $W(s) = e^{s \operatorname{ad} X} e^{s \operatorname{ad} Y}$. Then $|W(s) - 1| < 1$ for $0 \le s \le 1$, and the element
$$ X * Y = \int_0^1 \ell\big( W(s) \big) \big( X + e^{s \operatorname{ad} X} Y \big) \, ds $$ {#eq:gexp-bch-integral}
of $\mathfrak{g}$ satisfies $\exp(X * Y) = \exp X \exp Y$.
:::

::: proof
Let $r = C(|X| + |Y|)$ and $R(s) = X + e^{s \operatorname{ad} X} Y$. If $r = 0$, then $X = Y = 0$ and all is $0$. So let $r > 0$.

*Step 1: power series.* If we expand $W(s) - 1$ in powers of $s$ and take norms term by term, the sum is at most $e^{r|s|} - 1$. This is less than $1$ for $|s| < \rho = \frac{\ln 2}{r}$, and $\rho > 1$. So $\ell(W(s))$, $\log W(s)$ and $R(s)$ are given on $(-\rho, \rho)$ by convergent power series in $s$, and so is $Z(s) = \int_0^s \ell(W) R \, d\sigma$. We must show that $\exp Z(1) = \exp X \exp Y$.

*Step 2: small $s$.* Let $g(s) = \exp(sX) \exp(sY)$. By @eq:gexp-ad, $\operatorname{Ad}(g(s)) = W(s)$. The left velocity of $g$ is $e^{-s \operatorname{ad} Y} X + Y$ by @lem:gexp-left-velocity, and
$$ W(s) \big( e^{-s \operatorname{ad} Y} X + Y \big) = e^{s \operatorname{ad} X} X + e^{s \operatorname{ad} X} e^{s \operatorname{ad} Y} Y = R(s) , $$ {#eq:gexp-velocity}
since $[X, X] = [Y, Y] = 0$. For small $s$ there is a smooth curve $Z_1(s)$ in $\mathfrak{g}$ with $Z_1(0) = 0$ and $\exp Z_1(s) = g(s)$. Then $e^{\operatorname{ad} Z_1} = \operatorname{Ad}(g) = W$, and so $\operatorname{ad} Z_1 = \log W$ for small $s$. The left velocity of $\exp Z_1$ is $\beta(\operatorname{ad} Z_1) Z_1'$. Apply $W = e^{\operatorname{ad} Z_1}$ to it and compare with @eq:gexp-velocity. This gives $\frac{e^{\operatorname{ad} Z_1} - 1}{\operatorname{ad} Z_1} \, Z_1' = R$. By @eq:gexp-inverse-series, $Z_1' = \ell(W) R = Z'$. So $Z = Z_1$ for small $s$.

*Step 3: all $s$.* By Step 2, $\operatorname{ad} Z(s) = \log W(s)$ for small $s$. Both sides are power series in $s$ that converge on $(-\rho, \rho)$, so they agree there, and $e^{\operatorname{ad} Z(s)} = W(s)$. By the definition of $Z$ and @eq:gexp-inverse-series,
$$ W \beta(\operatorname{ad} Z) Z' = \frac{e^{\operatorname{ad} Z} - 1}{\operatorname{ad} Z} \, \ell(W) R = R . $$
Here $\ell(w) \cdot (w - 1)/\log w = 1$ is used as an identity of power series in $w - 1$. So $\exp Z(s)$ and $g(s)$ have the same left velocity $W^{-1} R$ on $(-\rho, \rho)$, and both are $e$ at $s = 0$. By @lem:gexp-left-velocity they are equal. Put $s = 1$.
:::

The integral contains $X$, $Y$ and $\operatorname{ad}$, and nothing else of the group. The condition is sufficient, not necessary. For $\mathfrak{so}(3)$ it says that the two angles together are less than $\ln 2$, which is $39.7^\circ$. For matrices with the operator norm it is $|X| + |Y| < \frac{1}{2} \ln 2$ (@fig:gexp-domain).

::: figure fig:gexp-domain {fig=g12-gexp-domain width=0.8}
The norms $(|X|, |Y|)$ for which the text proves convergence: below the outer line for a norm with $C = 1$, and below the inner line for a norm with $C = 2$. The dashed and the dotted line are the pairs for which the bound of @thm:gexp-dynkin for the error after degree $10$ is $0.1$ and $0.01$, for $C = 1$. The marked point is the pair of @ex:gexp-small-turns.
:::

## Dynkin's series

For a word in the letters $X$ and $Y$ let the bracket of the word be nested to the right. So $[XYX] = [X, [Y, X]]$, a word of one letter is its own bracket, and $[X^p Y^q]$ stands for the word with $p$ letters $X$ and then $q$ letters $Y$.

::: theorem thm:gexp-dynkin (Dynkin's series) {lean="none: the statement uses the local product X * Y of the Baker, Campbell and Hausdorff formula, which this library has not defined yet"}
Let $r = C(|X| + |Y|) < \ln 2$. Then
$$ X * Y = \sum_{k \ge 1} \frac{(-1)^{k - 1}}{k} \sum \frac{[X^{p_1} Y^{q_1} X^{p_2} Y^{q_2} \cdots X^{p_k} Y^{q_k}]}{(p_1 + q_1 + \dots + p_k + q_k) \; p_1! \, q_1! \cdots p_k! \, q_k!} , $$ {#eq:gexp-dynkin}
where the inner sum is over the integers $p_i, q_i \ge 0$ with $p_i + q_i \ge 1$. The series converges absolutely. Let $Z_n$ be the sum of its terms with $n$ letters. Then
$$ C \, \Big| X * Y - \sum_{n \le N} Z_n \Big| \le \frac{\pi^2}{6} \Big( \frac{r}{\ln 2} \Big)^{N + 1} . $$ {#eq:gexp-remainder}
:::

::: proof
Expand the two factors in @eq:gexp-bch-integral. First,
$$ W(s) - 1 = \sum_{p + q \ge 1} \frac{s^{p + q}}{p! \, q!} (\operatorname{ad} X)^p (\operatorname{ad} Y)^q , \qquad \ell(W) = \sum_{k \ge 1} \frac{(-1)^{k - 1}}{k} (W - 1)^{k - 1} . $$
Second, $X + e^{s \operatorname{ad} X} Y = \sum_{p + q \ge 1} \frac{s^{p + q - 1}}{p! \, q!} [X^p Y^q]$, because $[X^p Y^q] = 0$ for $q \ge 2$, and for $q = 0$ and $p \ge 2$. In the product, a term with $n$ letters has the factor $s^{n - 1}$, and $\int_0^1 s^{n - 1} ds = \frac{1}{n}$. This is @eq:gexp-dynkin.

It remains to sum the norms. The bracket of a word with $a$ letters $X$ and $b$ letters $Y$ has a norm of at most $C^{a + b - 1} |X|^a |Y|^b$. So $C$ times the sum of the norms of the terms with a given $k$ is at most $\frac{1}{k} \int_0^1 (e^{rs} - 1)^k \frac{ds}{s}$. Put $u = e^{rs} - 1$. Then $\frac{ds}{s} = \frac{du}{(1 + u) \ln(1 + u)} \le \frac{du}{u}$, since $(1 + u) \ln(1 + u) \ge u$. So the sum is at most $(e^r - 1)^k / k^2$, and $\sum_k \frac{1}{k^2} = \frac{\pi^2}{6}$. This proves absolute convergence, and with it the order of sum and integral is free.

The sum of the norms of the terms of degree $n$, times $C$, is at most $c_n r^n$ with numbers $c_n \ge 0$ that do not depend on $X$, $Y$. The bound above gives $\sum_n c_n x^n \le \frac{\pi^2}{6}$ for each $x < \ln 2$, and so for $x = \ln 2$. For $n \ge N + 1$ we have $r^n \le (r/\ln 2)^{N + 1} (\ln 2)^n$, and @eq:gexp-remainder follows.
:::

Both forms are called the **Baker-Campbell-Hausdorff formula**. The homogeneous parts of the lowest degrees are
$$ Z_1 = X + Y , \quad Z_2 = \tfrac{1}{2} [X, Y] , \quad Z_3 = \tfrac{1}{12} \big( [X, [X, Y]] + [Y, [Y, X]] \big) , \quad Z_4 = -\tfrac{1}{24} [Y, [X, [X, Y]]] . $$ {#eq:gexp-low}
@exr:gexp-degree-two and @exr:gexp-degree-four find them.

::: example ex:gexp-rotation-series (The two small turns again)
In @ex:gexp-small-turns the parts are $Z_1 = (0.3, 0.4, 0)$, $Z_2 = (0, 0, 0.06)$ and $Z_3 = (-0.004, -0.003, 0)$, and the partial sums have the errors $0.0602$, $0.00503$ and $0.0000307$. Here $C = 1$ and $|X| + |Y| = 0.7$, and $\ln 2 = 0.6931$. So the point lies slightly outside the domain of the theorem (@fig:gexp-domain). The series still converges there: the solution of @exr:gexp-radius shows this by an argument for rotations. @fig:gexp-bch shows the errors up to degree $12$.
:::

::: figure fig:gexp-bch {fig=g12-gexp-bch width=0.9}
The error of the partial sums of $X * Y$ by degree, on a logarithmic scale. Lower curve: the turns by $0.3$ and $0.4$ radians of @ex:gexp-small-turns. Upper curve: two turns by $90^\circ$.
:::

## Finite series

The bound $\ln 2$ is not needed if long brackets vanish. Chapter 11 uses this case.

::: proposition prop:gexp-nilpotent (Nilpotent Lie algebras) {lean="none: the statement uses the local product X * Y of the Baker, Campbell and Hausdorff formula, which this library has not defined yet"}
Let $\mathfrak{g}$ be a [[nilpotent-lie-algebra|nilpotent Lie algebra]], and let all brackets $[X_1, [X_2, \dots, [X_c, X_{c + 1}] \dots ]]$ of $c + 1$ elements be $0$.

1. $Z_n = 0$ for $n > c$, so $X * Y = Z_1 + \dots + Z_c$ is a polynomial map, and $\exp(X * Y) = \exp X \exp Y$ for all $X, Y \in \mathfrak{g}$.
2. With the product $*$ the vector space $\mathfrak{g}$ is a Lie group, and $\exp \colon (\mathfrak{g}, *) \to G$ is a homomorphism and a local diffeomorphism at each point. It is onto if $G$ is connected.
:::

::: proof
1. A term of @eq:gexp-dynkin with $n > c$ letters is $0$. Fix $X$ and $Y$, and let $Z(s) = \sum_{n \le c} s^n Z_n$. For small $s$ the theorem gives $\operatorname{ad} Z(s) = \log W(s)$ and $Z' = \ell(W) R$, as in the proof of @thm:gexp-bch-integral. All products of $c$ maps $\operatorname{ad} X$ and $\operatorname{ad} Y$ are $0$. So $(W - 1)^c = 0$, and $\log W$, $\ell(W)$ and $R$ are polynomials in $s$. Two polynomials that agree for small $s$ agree for all $s$. So Step 3 of that proof holds for all $s \in \mathbb{R}$.
2. The products $(X * Y) * Z$ and $X * (Y * Z)$ are polynomials. For small $X$, $Y$, $Z$ they are small and have the same image under $\exp$, so they are equal. Then the polynomials are equal. The element $0$ is neutral, and $-X$ is the inverse of $X$. So $(\mathfrak{g}, *)$ is a Lie group, and $\exp$ is a homomorphism by part 1. The map $\operatorname{ad} X$ is nilpotent, and all its eigenvalues are $0$. So $\exp$ is a local diffeomorphism by @cor:gexp-regular. Its image contains a neighborhood of $e$. By @lem:lgp-generated it is $G$ if $G$ is connected.
:::

For the Heisenberg algebra (@eq:gliea-heisenberg) $c = 2$, and $X * Y = X + Y + \frac{1}{2} [X, Y]$ exactly.

## The Lie algebra determines the group near e

::: definition def:gexp-locally-isomorphic (Locally isomorphic groups)
Two Lie groups $G$ and $H$ are **locally isomorphic groups** if there is a diffeomorphism $f \colon U \to V$ between neighborhoods of $e$ in $G$ and in $H$, with $f(gh) = f(g) f(h)$ for all $g, h \in U$ with $gh \in U$.
:::

::: lean def:gexp-locally-isomorphic
:::

::: corollary cor:gexp-local-group (Local isomorphism) {lean="none: the proof needs the Baker, Campbell and Hausdorff formula, which Mathlib does not have"}
Two Lie groups are locally isomorphic exactly if their Lie algebras are isomorphic.
:::

::: proof
Let $\varphi \colon \mathfrak{g} \to \mathfrak{h}$ be an isomorphism. Take a norm on $\mathfrak{g}$ and carry it to $\mathfrak{h}$ by $\varphi$, so that both have the same constant $C$. Choose a ball $B'$ around $0$ in $\mathfrak{g}$ so small that the exponential maps of $G$ on $B'$ and of $H$ on $\varphi(B')$ are diffeomorphisms onto open sets. Then choose a smaller ball $B$ with $C(|X| + |Y|) < \ln 2$ and $X * Y \in B'$ for $X, Y \in B$. Let $U = \exp B$ and $f(\exp X) = \exp \varphi(X)$. Suppose that $g = \exp X$, $h = \exp Y$ and $gh = \exp Z$ with $X, Y, Z \in B$. Then $\exp(X * Y) = \exp Z$, and both $X * Y$ and $Z$ lie in $B'$, so $Z = X * Y$. The series has only brackets, so $\varphi(X * Y) = \varphi(X) * \varphi(Y)$, and $f(gh) = f(g) f(h)$.

Conversely, let $f \colon U \to V$ be as in the definition. Then $f(e) = f(e)^2$, so $f(e) = e$. For $g \in U$ we have $f \circ L_g = L_{f(g)} \circ f$ near $e$. So with $\varphi = df_e$ the field $X^L$ on $U$ is $f$-related to $\varphi(X)^L$. By item 4 of @thm:vff-bracket-jacobi, $\varphi([X, Y]) = [\varphi(X), \varphi(Y)]$, and $\varphi$ is bijective because $f$ is a diffeomorphism.
:::

So $SU(2)$ and $SO(3)$ are locally isomorphic, and so are $T^n$ and $\mathbb{R}^n$. For $n \ge 1$ the groups of each pair are not isomorphic. Chapter 4 asks which groups belong to a given Lie algebra.

::: check chk:gexp-bch
1. Compute $X * Y$ up to degree $2$ for $X = tE$ and $Y = tF$ in $\mathfrak{sl}(2, \mathbb{R})$.
2. Why is $Z_4 = 0$ for two rotations about perpendicular axes? Use @eq:gexp-low and the cross product.
3. A Lie algebra has a norm with $C = 3$. For which $|X| + |Y|$ does @thm:gexp-dynkin give convergence?
:::
