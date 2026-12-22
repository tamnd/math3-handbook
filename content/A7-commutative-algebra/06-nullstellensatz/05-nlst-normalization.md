---
title: Noether normalization
---

The proof of Zariski's lemma compared a field with a polynomial ring $k[a_1, \dots, a_r]$ inside it. This section does the same for every affine algebra. Each one is a finite algebra over a polynomial ring.

## Why some projections fail

Let $k$ be algebraically closed, and look at two curves over the $x$-axis.

The cusp $y^2 = x^3$ has the ring $A = k[x, y]/(y^2 - x^3)$. The equation is monic in $y$, so every polynomial can be reduced to $p(x) + q(x)y$, and $A$ is finite over $k[x]$ with the basis $1, y$. The projection $(x, y) \mapsto x$ sends the cusp onto the line. Over $x = 0$ there is one point, and over every $x \neq 0$ there are two if the characteristic of $k$ is not $2$ (@fig:nlst-normalization).

::: figure fig:nlst-normalization {fig=a7-nlst-normalization width=0.6}
The real points of the cusp $y^2 = x^3$, projected to the $x$-axis. Over each $x > 0$ there are two real points, and over $x = 0$ there is one. For $x < 0$ the two points over $x$ are not real, so they are missing from the picture.
:::

The hyperbola $xy = 1$ behaves differently. Here $A = k[x, 1/x]$, and $1/x$ is not integral over the integrally closed ring $k[x]$ (@prop:intx-ufd-normal). So $A$ is not finite over $k[x]$. The picture shows the reason. There is no point over $x = 0$, since the point has run off to infinity along the vertical asymptote. Now project in another direction, by $u = x - y$. With $x = y + u$ the equation becomes
$$ y^2 + uy - 1 = 0 , $$ {#eq:nlst-hyperbola}
which is monic in $y$. So $A = k[u, y]$ is finite over $k[u]$, with the basis $1, y$, and there is a point over every value of $u$ (@fig:nlst-bad-projection).

::: figure fig:nlst-bad-projection {fig=a7-nlst-bad-projection width=0.95}
Two projections of the hyperbola $xy = 1$, drawn by its real points. On the left it is projected to the $x$-axis along vertical lines, and no point lies over $x = 0$. On the right the same curve is drawn in the coordinates $u = x - y$ and $y$, where its equation is $y^2 + uy - 1 = 0$. Now exactly two real points lie over each real $u$.
:::

The change of variables made the polynomial monic in $y$. This can always be done.

::: lemma lem:nlst-monic (Making a polynomial monic)
Let $f \in P = k[x_1, \dots, x_n]$ be a nonzero polynomial, of total degree $e$.

1. If $k$ is infinite, there are $c_1, \dots, c_{n-1} \in k$ such that the substitution $x_i \mapsto x_i + c_i x_n$ for $i < n$, $x_n \mapsto x_n$, turns $f$ into $c\,x_n^e + (\text{terms of lower degree in } x_n)$ with a constant $c \in k$, $c \neq 0$.
2. For any field $k$, let $r$ be an integer that is larger than every exponent in $f$. The substitution $x_i \mapsto x_i + x_n^{r^i}$ for $i < n$, $x_n \mapsto x_n$, turns $f$ into $c\,x_n^s + (\text{terms of lower degree in } x_n)$ for some $s \geq 0$, with a constant $c \in k$, $c \neq 0$.
:::

::: proof
1. Let $f_e$ be the sum of the terms of $f$ of total degree $e$. After the substitution the total degree is still at most $e$. The coefficient of $x_n^e$ comes from $f_e$ only, and it is $f_e(c_1, \dots, c_{n-1}, 1)$. The polynomial $f_e(x_1, \dots, x_{n-1}, 1)$ is not zero, since different monomials of degree $e$ stay different when $x_n$ is set to $1$. A nonzero polynomial over an infinite field has a nonzero value. This follows by induction on the number of variables, as a nonzero polynomial in one variable over a domain has finitely many roots (A4, @thm:pring-roots). So we can choose the $c_i$ with $c = f_e(c_1, \dots, c_{n-1}, 1) \neq 0$.
2. A monomial $x_1^{\alpha_1} \cdots x_n^{\alpha_n}$ becomes a polynomial that is monic in $x_n$, of degree
$$ \alpha_n + \alpha_1 r + \alpha_2 r^2 + \dots + \alpha_{n-1} r^{n-1} . $$
Since $0 \leq \alpha_i < r$, the exponents $\alpha_n, \alpha_1, \dots, \alpha_{n-1}$ are the digits of this number in base $r$. So different monomials of $f$ give different degrees. The largest degree $s$ occurs for one monomial only, and its coefficient in $f$ is the constant $c$.
:::

::: algorithm alg:nlst-normalize (A linear change that makes $f$ monic in $x_n$)
Input: a nonzero $f \in \mathbb{Q}[x_1, \dots, x_n]$ of total degree $e$. Output: integers $c_1, \dots, c_{n-1}$ and the polynomial $g$ that the substitution $x_i \mapsto x_i + c_i x_n$ makes from $f$, with a constant coefficient at $x_n^e$.

```go file=examples/A7/nullstellensatz/nullstellensatz.go region=normalize
e := f.Degree()
c := make([]int64, n-1)
for {
	g := f.Substitute(c)          // x_i -> x_i + c_i x_n for i < n
	if g.Lead(n, e).Sign() != 0 { // the coefficient of x_n^e, equal to f_e(c, 1)
		return c, g
	}
	next(c, int64(e)) // the next vector with entries 0, 1, ..., e
}
```
:::

The entries $0, 1, \dots, e$ are enough, since $f_e(x_1, \dots, x_{n-1}, 1)$ has degree at most $e$ in each variable. For $xy - 1$ the tests in `examples/A7/nullstellensatz` find $c_1 = 1$. The substitution $x \mapsto x + y$ gives $y^2 + xy - 1$, which is @eq:nlst-hyperbola with $x$ in place of $u$.

## The theorem

**Noether normalization** repeats this change of variables until no relation is left.

::: theorem thm:nlst-noether-normalization (Noether normalization)
Let $k$ be an infinite field and $A = k[a_1, \dots, a_n]$ an affine algebra with $A \neq 0$. There are elements $y_1, \dots, y_d \in A$ with $0 \leq d \leq n$ that are algebraically independent over $k$, such that $A$ is a finite algebra over the polynomial ring $k[y_1, \dots, y_d]$. The $y_j$ can be chosen as linear combinations of $a_1, \dots, a_n$ with coefficients in $k$.
:::

::: proof
We use induction on $n$. For $n = 0$ we have $A = k$ and $d = 0$. Let $n \geq 1$. If $a_1, \dots, a_n$ are algebraically independent, take $y_i = a_i$ and $d = n$. Otherwise there is a nonzero $f \in k[x_1, \dots, x_n]$ with $f(a_1, \dots, a_n) = 0$. It is not constant, as $A \neq 0$. Let $e \geq 1$ be its total degree. Choose $c_1, \dots, c_{n-1}$ by part 1 of @lem:nlst-monic, and put
$$ b_i = a_i - c_i a_n \quad (i < n) , \qquad A' = k[b_1, \dots, b_{n-1}] . $$
Then $a_i = b_i + c_i a_n$, so
$$ 0 = f(b_1 + c_1 a_n, \dots, b_{n-1} + c_{n-1} a_n, a_n) = c\,a_n^e + (\text{terms of lower degree in } a_n) , $$
with coefficients in $A'$. Dividing by $c$ shows that $a_n$ is integral over $A'$. So $A = A'[a_n]$ is a finite algebra over $A'$. By induction, $A'$ is finite over a polynomial ring $k[y_1, \dots, y_d]$ with $d \leq n - 1$, where the $y_j$ are linear combinations of the $b_i$, hence of the $a_i$. A finite algebra over a finite algebra is finite, so $A$ is finite over $k[y_1, \dots, y_d]$.
:::

::: proposition prop:nlst-finite-field-normalization (Normalization over any field)
Let $k$ be any field and $A = k[a_1, \dots, a_n]$ an affine algebra with $A \neq 0$. There are $y_1, \dots, y_d \in A$ with $0 \leq d \leq n$ that are algebraically independent over $k$, such that $A$ is a finite algebra over $k[y_1, \dots, y_d]$.
:::

::: proof
Repeat the proof of the theorem with part 2 of @lem:nlst-monic. In the induction step put $b_i = a_i - a_n^{r^i}$ for $i < n$. The relation $f(a_1, \dots, a_n) = 0$ becomes an equation for $a_n$ with coefficients in $A' = k[b_1, \dots, b_{n-1}]$ and a nonzero constant leading coefficient $c$. Its degree $s$ in $a_n$ is positive, since $c \neq 0$ in $A$. The rest is unchanged, except that the $y_j$ are polynomials in the $a_i$ and need not be linear.
:::

Over a finite field, linear combinations can fail.

::: example ex:nlst-f2 (No linear normalization over $\mathbb{F}_2$)
Let $A = \mathbb{F}_2[x, y]/(xy(x + y))$, the ring of three lines through the origin. Suppose that $A$ is finite over $\mathbb{F}_2[y_1, \dots, y_d]$ with algebraically independent linear combinations $y_j$ of $x$ and $y$. Then $d \neq 0$, since $A$ is not a finite set. And $d \neq 2$, since then $x$ and $y$ would be algebraically independent in $A$. So $d = 1$, and $y_1$ is one of $x$, $y$, $x + y$. These three are all the nonzero linear combinations over $\mathbb{F}_2$. As $y_1$ divides $xy(x + y)$, the ring $A/(y_1)$ is $\mathbb{F}_2[x, y]/(y_1)$, a polynomial ring in one variable. But $A/(y_1)$ is a finite algebra over $\mathbb{F}_2[y_1]/(y_1) = \mathbb{F}_2$, a contradiction. The proposition finds a normalization with $y_1 = x + y^4$, for instance. Here $r = 4$ is larger than every exponent of $x^2 y + x y^2$, and $\mathbb{F}_2[x, y] = \mathbb{F}_2[y_1, y]$.
:::

## The geometric meaning

::: proposition prop:nlst-projection (Finite projections)
Let $k$ be an algebraically closed field and $X \subseteq k^n$ a nonempty affine variety. There are linear forms $\ell_1, \dots, \ell_d$ in $x_1, \dots, x_n$ such that the map
$$ \pi : X \to k^d , \qquad \pi(a) = (\ell_1(a), \dots, \ell_d(a)) $$
is onto, and every point of $k^d$ has only finitely many preimages.
:::

::: proof
The field $k$ is infinite (A5, @thm:aclo-closed-equiv shows that every polynomial has a root in $k$, and $1 + \prod_{c \in k}(x - c)$ would have none if $k$ were finite). By @thm:nlst-noether-normalization, $A = k[X]$ is finite over a polynomial ring $P' = k[y_1, \dots, y_d]$, where $y_j$ is the class of a linear form $\ell_j$. Let $b \in k^d$, and let $\mathfrak{n}_b \subseteq P'$ be its maximal ideal. The points $a \in X$ are the maximal ideals of $A$, and the maximal ideal of $a$ meets $P'$ in the polynomials that vanish at $\pi(a)$. So the points over $b$ are the maximal ideals of $A$ that lie over $\mathfrak{n}_b$. By @thm:intx-lying-over there is a prime of $A$ over $\mathfrak{n}_b$, and it is maximal by @prop:intx-field. So $\pi$ is onto. The maximal ideals over $\mathfrak{n}_b$ are the maximal ideals of $A/\mathfrak{n}_b A$. This is a finite algebra over $P'/\mathfrak{n}_b = k$, so it has finitely many maximal ideals, by @prop:nart-finite-algebra.
:::

So every nonempty variety lies over an affine space $k^d$, with a finite nonempty set of points over each point. The next section shows that $d$ does not depend on the choices.

::: check chk:nlst-normalization
1. Is $k[x, y]/(y^2 - x^3)$ finite over $k[y]$? Give a basis if it is.
2. Find a linear change of variables that makes $x^2 y + x y^2 + 1$ monic in $y$ over $\mathbb{Q}$.
3. Find a Noether normalization of $k[x, y]/(x^2 - x)$. How many points lie over each point of $k^d$?
:::
