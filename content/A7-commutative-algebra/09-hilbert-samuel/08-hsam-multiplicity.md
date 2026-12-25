---
title: Multiplicity
---

The degree of the Hilbert-Samuel polynomial is the dimension. Its leading coefficient tells how singular the point is. A factorial turns this coefficient into an integer.

::: definition def:hsam-multiplicity (Multiplicity)
Let $(A, \mathfrak{m}, k)$ be a Noetherian local ring of dimension $d$, $\mathfrak{q}$ an ideal of definition and $M$ a finitely generated $A$-module. The multiplicity $e(\mathfrak{q}, M)$ is $d!$ times the coefficient of $n^d$ in $\chi_{\mathfrak{q}, M}(n)$. The number $e(A) = e(\mathfrak{m}, A)$ is the **multiplicity of a local ring** $A$.
:::

::: lean def:hsam-multiplicity
:::

So $e(\mathfrak{q}, M) = \lim_{n \to \infty} d!\,\ell(M/\mathfrak{q}^nM)/n^d$, where the limit exists because $d(M) \le d$ by @cor:hsam-module-dimension. The factor uses $d = \dim A$ and not $d(M)$, and this makes the number additive. By @cor:hsam-completion, $e(\hat{A}) = e(A)$.

::: proposition prop:hsam-multiplicity-rules (Rules for the multiplicity)
Let $A$, $\mathfrak{q}$, $M$ and $d$ be as in @def:hsam-multiplicity.

1. $e(\mathfrak{q}, M)$ is an integer and at least $0$. It is positive if and only if $d(M) = d$. In particular $e(\mathfrak{q}, A) \ge 1$.
2. If $0 \to N \to M \to L \to 0$ is exact, with finitely generated modules, then $e(\mathfrak{q}, M) = e(\mathfrak{q}, N) + e(\mathfrak{q}, L)$.
3. If $\mathfrak{q} \subseteq \mathfrak{q}'$ are ideals of definition, then $e(\mathfrak{q}, M) \ge e(\mathfrak{q}', M)$.
:::

::: proof
1. Taking the difference $h(n + 1) - h(n)$ of a polynomial of degree at most $j \ge 1$ with the term $bn^j$ gives one of degree at most $j - 1$ with the term $jbn^{j - 1}$. After $d$ steps $\chi_{\mathfrak{q}, M}$ becomes the constant $e(\mathfrak{q}, M)$. For large $n$ all values are integers, so the constant is one. The polynomial is not negative for large $n$, so its coefficient of $n^d$ is not negative, and it is nonzero exactly when the degree is $d$.
2. If $N = 0$ there is nothing to prove. Otherwise, in @lem:hsam-additive the polynomial $\rho$ has degree less than $d(N) \le d$, so it does not change the coefficient of $n^d$.
3. Here $\mathfrak{q}^nM \subseteq \mathfrak{q}'^nM$, so $\ell(M/\mathfrak{q}^nM) \ge \ell(M/\mathfrak{q}'^nM)$. Divide by $n^d$ and let $n$ grow.
:::

::: lean prop:hsam-multiplicity-rules
:::

In dimension $0$ the polynomial is the constant $\ell(M)$, since $\mathfrak{q}^n = 0$ for large $n$. So $e(A) = \ell(A)$ for an Artinian local ring. This is the case that A6 met in its chapter on length. The local ring of $k[x]/(f)$ at a root $\alpha$ of $f$ is $k[x]/((x - \alpha)^m)$ for the multiplicity $m$ of the root, and its length is $m$.

## Hypersurfaces and plane curves

::: proposition prop:hsam-plane-curve (Multiplicity of a hypersurface)
Let $R = k[x_1, \dots, x_r]_{(x_1, \dots, x_r)}$ with $r \ge 1$, and let $f \in k[x_1, \dots, x_r]$ be nonzero of order $s \ge 1$. Then $e(R) = 1$, and $A = R/(f)$ has dimension $r - 1$ and multiplicity $e(A) = s$.
:::

::: proof
By @prop:hsam-hypersurface-lengths the polynomial of $R$ is $\binom{n + r - 1}{r}$, with leading term $n^r/r!$. Since $\dim R = r$, we get $e(R) = 1$. By Pascal's rule, used $s$ times, the polynomial of $A$ is
$$ \binom{n + r - 1}{r} - \binom{n - s + r - 1}{r} = \sum_{j = 1}^{s} \binom{n - j + r - 1}{r - 1} . $$
Each of the $s$ terms has the leading term $n^{r - 1}/(r - 1)!$. So $\dim A = d(A) = r - 1$, and $e(A) = s$.
:::

::: lean prop:hsam-plane-curve
:::

So a plane curve $f = 0$ has multiplicity $1$ at the origin exactly when $f$ has a nonzero linear term, that is, when the origin is a smooth point. The node $y^2 = x^2 + x^3$ and the cusp $y^2 = x^3$ have multiplicity $2$, and so has the vertex of the cone $xz = y^2$. The number does not tell a node from a cusp. Their tangent cones do.

A cone can be read in the same way from its Hilbert polynomial. Let $S$ and $A$ be as in @eq:hsam-vertex-dimension, with $P_S \ne 0$ and $\operatorname{HS}_S(t) = g(t)/(1 - t)^c$ as in @thm:hsam-hilbert. The leading term of $P_S$ is $g(1)n^{c - 1}/(c - 1)!$. Summing, as in the proof of @lem:hsam-difference, gives the leading term $g(1)n^c/c!$ for $\chi_{\mathfrak{m}, A}$. So $e(A) = g(1)$. The cone $xz = y^2$ has $g = 1 + t$ and multiplicity $2$. For the twisted cubic $\sum_n (3n + 1)t^n = (1 + 2t)/(1 - t)^2$, so the vertex of its cone has multiplicity $3$.

## Lines through the point

The multiplicity counts intersections with a general line. Let $A$ be the local ring at the origin of a plane curve $f = 0$ of order $s$, and let $u = y - ax$ with $a \in k$. The quotient $A/(u)$ is the local ring of $k[x]/(f(x, ax))$ at $x = 0$, and
$$ f(x, ax) = x^s f_s(1, a) + (\text{terms of higher degree}) . $$
So $\ell(A/(u)) \ge s$, with equality exactly when $f_s(1, a) \ne 0$, that is, when the line $y = ax$ is not in the tangent cone. If $f(x, ax) = 0$, the line lies in the curve and the length is infinite. For the node $f(x, ax) = x^2(a^2 - 1 - x)$. The line meets the curve twice at the origin if $a \ne \pm 1$, and three times if $a = \pm 1$. The line $y = ax$ with $a$ not $1$ or $-1$ has one more point on the node, at $x = a^2 - 1$ (@fig:hsam-multiplicity). The line $x = 0$ meets the node only at the origin, twice. If the lowest form is divisible by every linear form over $k$, no line over $k$ is general. The curve $xy(x + y) = x^4$ over the field with two elements is an example. Over an infinite field all but finitely many lines through the origin are general.

::: figure fig:hsam-multiplicity {fig=a7-hsam-multiplicity width=0.6}
A line $y = ax$ through the node of $y^2 = x^2 + x^3$. It meets the curve twice at the origin, once for each branch, and once more at $x = a^2 - 1$.
:::

This explains the lengths through parameters. Let $\dim A = 1$ and let $u \in \mathfrak{m}$ be a nonzerodivisor. By part 3 of @prop:hsam-hypersurface, $\dim A/(u) = 0$, so $(u)$ is an ideal of definition. Multiplication by $u^i$ gives $A/(u) \cong u^iA/u^{i + 1}A$, so
$$ \ell(A/u^nA) = n\,\ell(A/(u)) , \qquad e((u), A) = \ell(A/(u)) \ge e(A) . $$ {#eq:hsam-one-parameter}
On the node the parameter $x$ gives $2 = e(A)$, and the tangent $y - x$ gives $3$.

*What the multiplicity misses.* The local ring of $k[x, y]/(x^2, xy)$ at the origin has the layers $1, 2, 1, 1, \dots$, so $\ell(A/\mathfrak{m}^n) = n + 1$ for $n \ge 2$. Its dimension is $1$ and $e(A) = 1$, though the ring is not a domain. The extra element $x$ changes the constant term only.

*A plane and a line.* Let $A$ be the local ring of $k[x, y, z]/(xy, xz)$ at the origin, a plane and a line that meet in a point. The monomials of degree $n \ge 1$ outside $(xy, xz)$ are $x^n$ and the $n + 1$ monomials in $y, z$. By @lem:hsam-vertex the layers are $1, 3, 4, 5, \dots$, and $\ell(A/\mathfrak{m}^n) = \binom{n + 1}{2} + n - 1$ for $n \ge 1$. The dimension is $2$ and $e(A) = 1$. The line changes only the lower terms.

@fig:hsam-map shows how the results of the chapter depend on one another. Systems of parameters return for regular rings in Chapter 11, and their multiplicity returns for Cohen-Macaulay rings in A16.

::: figure fig:hsam-map {fig=a7-hsam-map width=0.85}
The chapter in one diagram. Counting leads from graded rings to the Hilbert-Samuel polynomial. Its degree is the dimension, and its leading coefficient is the multiplicity.
:::

::: check chk:hsam-multiplicity
1. Find the multiplicity at the origin of $x^3 + y^3 = xy$, of $x^3 = y^4$, and of $x + y^5 = 0$.
2. On the cusp compute $e((x), A)$ and $e((y), A)$. Which line is general?
3. For the vertex of the cone over the twisted cubic find $\ell(A/\mathfrak{m}^n)$ for all $n$, and read off $e(A)$ again.
:::
