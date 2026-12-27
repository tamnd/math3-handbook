---
title: Toeplitz operators
---

The matrices $T_n(a)$ for $n = 1, 2, 3, \dots$ are the corners of one infinite matrix $(a_{j-k})_{j, k \ge 0}$. On the Hardy space this matrix has a short description: multiply by $a$ and project back.

::: definition def:tplz-toeplitz (Toeplitz operator)
Let $a \in L^\infty(\mathbb{T})$. The **Toeplitz operator** $T(a)$ is the operator
$$ T(a) : H^2 \to H^2 , \qquad T(a) f = P(af) . $$ {#eq:tplz-toeplitz}
The function $a$ is the **symbol of the Toeplitz operator** $T(a)$.
:::

The entry of $T(a)$ in row $j$ and column $k$ is $\langle z^j, T(a) z^k \rangle = \langle z^j, a z^k \rangle = a_{j-k}$. So $T_n(a)$ is the corner with the first $n$ rows and columns. The operator is bounded with $\lVert T(a) \rVert \le \lVert a \rVert_\infty$, and it is linear in $a$. From $\langle f, P(ag) \rangle = \langle \overline{a} f, g \rangle$ for $f, g \in H^2$ we get
$$ T(a)^* = T(\overline{a}) . $$ {#eq:tplz-adjoint}
@fig:tplz-projection shows the two steps of the operator, the product and the projection.

::: figure fig:tplz-projection {fig=n24-tplz-projection width=0.85}
The operator $T(a)$ on the coefficients, for $f = 1 + 2z + 3z^2 + z^3$ and $a = z + z^{-2}$. The first row shows $f$, the second $af$, and the third $T(a)f = P(af)$. The projection removes the coefficients to the left of 0.
:::

::: example ex:tplz-shifts (The two shifts)
The operator $T(z)$ multiplies by $z$. On the coefficients it is the right shift $S$ (@def:bop-shift), and $T(z^{-1}) = S^*$ is the left shift, which drops $f_0$. By @prop:bop-shift-isometry, $S^* S = I$, but $S S^*$ is the projection onto the functions with $f_0 = 0$. In terms of symbols
$$ T(z^{-1}) \, T(z) = I = T(z^{-1} z) , \qquad T(z) \, T(z^{-1}) \ne I = T(z z^{-1}) . $$
So the product of two Toeplitz operators can be the Toeplitz operator of the product, and it can fail to be. The order of the factors matters.
:::

## The norm and the shift

If we go one step down and one step to the right in the matrix of $T(a)$, the entry does not change. For operators this is the equation $S^* A S = A$, because $\langle z^j, S^* A S z^k \rangle = \langle z^{j+1}, A z^{k+1} \rangle$. A theorem of Arlen Brown and Paul Halmos says that this describes the Toeplitz operators [@brownhalmos1964]. The next lemma reads the size of a function from its products with polynomials. A trigonometric polynomial is a finite sum $\sum_k q_k z^k$ with $k \in \mathbb{Z}$.

::: lemma lem:tplz-multiplication (The size of a multiplier) {lean="none: the proof needs the Fejér means of a function, which the library does not have"}
Let $a \in L^2(\mathbb{T})$.

1. If $\lVert aq \rVert_2 \le C \lVert q \rVert_2$ for all trigonometric polynomials $q$, then $|a| \le C$ almost everywhere.
2. If $\lVert aq \rVert_2 \ge \delta \lVert q \rVert_2$ for all trigonometric polynomials $q$, then $|a| \ge \delta$ almost everywhere.
:::

::: proof
Let $N \ge 0$ and $t \in \mathbb{R}$. We take a polynomial that is large only near the point $e^{it}$:
$$ q(e^{i\theta}) = \frac{1}{\sqrt{N+1}} \sum_{k=0}^{N} e^{ik(\theta - t)} , \qquad |q(e^{i\theta})|^2 = \frac{1}{N+1} \, \frac{\sin^2 \big( (N+1)(\theta - t)/2 \big)}{\sin^2 \big( (\theta - t)/2 \big)} = F_N(\theta - t) . $$
Here $F_N$ is the Fejér kernel (@prop:fejr-fejer-formula). It is even and has the mean 1. So $\lVert q \rVert_2 = 1$ and $\lVert aq \rVert_2^2 = (F_N * |a|^2)(t)$. Under the hypothesis of 1 this is at most $C^2$ for each $t$ and $N$. By @thm:fejr-fejer, $F_N * |a|^2 \to |a|^2$ in $L^1(\mathbb{T})$, so a subsequence converges almost everywhere (@prop:lsp-riesz-subsequence). Hence $|a|^2 \le C^2$ almost everywhere. The proof of 2 is the same with $\ge$.
:::

::: theorem thm:tplz-brown-halmos (Brown and Halmos) {lean="none: the library has no Toeplitz operators on the Hardy space"}
1. A bounded operator $A$ on $H^2$ is a Toeplitz operator exactly when $S^* A S = A$.
2. For each $a \in L^\infty(\mathbb{T})$ we have $\lVert T(a) \rVert = \lVert a \rVert_\infty$.
:::

::: proof
If $A = T(a)$, then $\langle z^j, S^* A S z^k \rangle = a_{(j+1) - (k+1)} = a_{j-k}$, so $S^* A S = A$.

Conversely, let $S^* A S = A$. We find the numbers $a_l$ in the matrix, show that they are the coefficients of a function in $L^2(\mathbb{T})$, and then bound this function by @lem:tplz-multiplication.

The hypothesis says that $\langle z^{j+1}, A z^{k+1} \rangle = \langle z^j, A z^k \rangle$. So the entry in row $j$ and column $k$ depends only on $l = j - k$. Call it $a_l$. The first column and the first row of the matrix give
$$ \sum_{l \ge 0} |a_l|^2 = \lVert A 1 \rVert_2^2 , \qquad \sum_{l \ge 0} |a_{-l}|^2 = \sum_{l \ge 0} |\langle 1, A z^l \rangle|^2 = \lVert A^* 1 \rVert_2^2 . $$
So there is $a \in L^2(\mathbb{T})$ with the coefficients $a_l$.

Let $p$ and $q$ be trigonometric polynomials. If $m$ is large enough, then $z^m p$ and $z^m q$ are polynomials in $H^2$. Since $|z^m| = 1$ on the circle,
$$ \langle q, ap \rangle = \langle z^m q, a z^m p \rangle = \langle z^m q, A z^m p \rangle . $$
For the second equality, both sides are the sum of $\overline{q_j} \, p_k \, a_{j-k}$ over all $j$ and $k$. So $|\langle q, ap \rangle| \le \lVert A \rVert \, \lVert q \rVert_2 \lVert p \rVert_2$. The trigonometric polynomials are dense in $L^2(\mathbb{T})$, and $ap \in L^2(\mathbb{T})$. So $\lVert ap \rVert_2 \le \lVert A \rVert \, \lVert p \rVert_2$ for all $p$, and @lem:tplz-multiplication gives $|a| \le \lVert A \rVert$ almost everywhere.

Now $a \in L^\infty(\mathbb{T})$, and $T(a)$ has the same matrix as $A$. So $A = T(a)$ and $\lVert a \rVert_\infty \le \lVert T(a) \rVert$. For a given $a \in L^\infty(\mathbb{T})$ we start with $A = T(a)$. The function that we find is $a$, since it has the same coefficients. So $\lVert a \rVert_\infty \le \lVert T(a) \rVert$, and the other inequality is true for each $a$.
:::

In particular the operator determines its symbol. No function outside $L^\infty(\mathbb{T})$ gives a bounded Toeplitz operator.

## Products and Hankel operators

The example of the shifts asks for the difference between $T(ab)$ and $T(a) T(b)$. The projection $P$ between the two factors removes the coefficients to the left of 0. We bring them back to the right by a reflection. For $f \in L^2(\mathbb{T})$ let
$$ (Jf)(z) = z^{-1} f(z^{-1}) , \qquad J z^k = z^{-k-1} . $$
Then $J$ keeps norms, $J^2 = I$, and $J$ exchanges $H^2$ with its orthogonal complement. So $I - P = JPJ$.

::: definition def:tplz-hankel (Hankel operator)
Let $a \in L^\infty(\mathbb{T})$. The **Hankel operator** $H(a)$ is the operator
$$ H(a) : H^2 \to H^2 , \qquad H(a) f = P(a \cdot Jf) . $$ {#eq:tplz-hankel}
Its matrix is $(a_{j+k+1})_{j, k \ge 0}$. We write $\tilde a(z) = a(z^{-1})$.
:::

The entry is $\langle z^j, a z^{-k-1} \rangle = a_{j+k+1}$, and it is constant on the lines $j + k = \text{constant}$. @fig:tplz-matrix shows both kinds of matrices. The operator uses only the coefficients $a_1, a_2, a_3, \dots$, so different functions can give the same Hankel operator. The function $\tilde a$ has the coefficients $\tilde a_k = a_{-k}$. So $H(\tilde a)$ uses only the coefficients of $a$ with a negative index.

::: proposition prop:tplz-product (Product of two Toeplitz operators) {lean="none: the library has no Toeplitz and no Hankel operators"}
For $a, b \in L^\infty(\mathbb{T})$
$$ T(ab) = T(a) T(b) + H(a) H(\tilde b) . $$ {#eq:tplz-product}
If $b \in H^\infty$ or $\overline{a} \in H^\infty$, then $T(ab) = T(a) T(b)$.
:::

::: proof
Let $f \in H^2$. We split $bf$ into its two halves, $bf = P(bf) + (I - P)(bf)$, and use $I - P = JPJ$:
$$ T(ab) f = P \big( a \, P(bf) \big) + P \big( a \, J P J (bf) \big) . $$
The first term is $T(a) T(b) f$. In the second term $J(bf)(z) = z^{-1} b(z^{-1}) f(z^{-1}) = \tilde b \cdot Jf$. So $PJ(bf) = H(\tilde b) f$, and the term is $P \big( a \, J H(\tilde b) f \big) = H(a) H(\tilde b) f$.

If $b \in H^\infty$, then $b_k = 0$ for $k < 0$, so $H(\tilde b) = 0$. If $\overline{a} \in H^\infty$, then $a_k = 0$ for $k > 0$, so $H(a) = 0$.
:::

For $b \in H^\infty$ the operator $T(b)$ is the multiplication by $b$, and its matrix is zero above the diagonal. If $\overline{c} \in H^\infty$, the matrix of $T(c)$ is zero below the diagonal. The proposition gives a rule for three factors: for each $a \in L^\infty(\mathbb{T})$
$$ T(cab) = T(c) \, T(a) \, T(b) \qquad \text{if } \overline{c} \in H^\infty \text{ and } b \in H^\infty . $$ {#eq:tplz-three-factors}
The upper triangular factor stands on the left. We need this order in @sec:tplz-strong-szego.

For the two shifts, $a = z$ and $b = z^{-1}$ give $H(z) H(z)$. The matrix of $H(z)$ has a single 1 in the corner and is 0 elsewhere. So $T(z) T(z^{-1}) = I - H(z)^2$ is the identity without the first diagonal entry, as we saw.

## The spectrum

When is $T(a)$ invertible? If $T(a)$ were the multiplication by $a$ on $L^2(\mathbb{T})$, the answer would be: exactly when $\frac1a$ is bounded. For $T(a)$ this is necessary, but not sufficient, because $T(z)$ is not onto. We first say which values a measurable function takes in an essential way. N12 studies this set for general measures.

The *essential range* of $a \in L^\infty(\mathbb{T})$ is the set of all $\lambda \in \mathbb{C}$ such that $m \{ |a - \lambda| < \varepsilon \} > 0$ for each $\varepsilon > 0$. It is a compact set. Its complement is a union of countably many discs in which $a$ has values only on a set of measure 0. So $a$ has its values in the essential range almost everywhere. A number $\lambda$ is not in the essential range exactly when $|a - \lambda| \ge \varepsilon$ almost everywhere for some $\varepsilon > 0$. For a continuous $a$ the essential range is the curve $a(\mathbb{T})$.

::: theorem thm:tplz-hartman-wintner (Bounds for the spectrum) {lean="none: the library has no Toeplitz operators on the Hardy space"}
Let $a \in L^\infty(\mathbb{T})$. The essential range of $a$ is contained in the spectrum of $T(a)$, and the spectrum is contained in the closed convex hull of the essential range.
:::

::: proof
For $\lambda \in \mathbb{C}$ we have $T(a) - \lambda = T(a - \lambda)$.

*The essential range is in the spectrum.* Let $\lambda$ be outside the spectrum, so that $T(a - \lambda)$ is invertible. Let $\delta = \lVert T(a - \lambda)^{-1} \rVert^{-1}$. Then $\lVert T(a - \lambda) f \rVert_2 \ge \delta \lVert f \rVert_2$ for all $f \in H^2$. Let $q$ be a trigonometric polynomial, and let $m$ be so large that $z^m q \in H^2$. Then
$$ \lVert (a - \lambda) q \rVert_2 = \lVert (a - \lambda) z^m q \rVert_2 \ge \lVert T(a - \lambda) z^m q \rVert_2 \ge \delta \lVert q \rVert_2 . $$
By @lem:tplz-multiplication, $|a - \lambda| \ge \delta$ almost everywhere. So $\lambda$ is not in the essential range.

*The spectrum is in the convex hull.* Let $K$ be the closed convex hull of the essential range, and let $\lambda \notin K$. The set $K$ is compact, so it has a point $\mu$ with the least distance $\delta = |\mu - \lambda| > 0$ to $\lambda$. For $\kappa \in K$ and $0 < t \le 1$ the point $\mu + t(\kappa - \mu)$ is in $K$, so
$$ \delta^2 \le |\mu - \lambda + t(\kappa - \mu)|^2 = \delta^2 + 2t \operatorname{Re} \big( \overline{(\mu - \lambda)} (\kappa - \mu) \big) + t^2 |\kappa - \mu|^2 . $$
We divide by $t$ and let $t \to 0$. The real part is at least 0. With $c = \overline{(\mu - \lambda)} / \delta$ this means $\operatorname{Re} \big( c (\kappa - \lambda) \big) \ge \delta$ for all $\kappa \in K$. So $K$ lies in a half plane that does not contain $\lambda$.

Let $g = c(a - \lambda)$. Then $\operatorname{Re} g \ge \delta$ almost everywhere. Let $|g| \le M$. For $t = \delta / M^2$
$$ |1 - tg|^2 = 1 - 2t \operatorname{Re} g + t^2 |g|^2 \le 1 - 2t\delta + t^2 M^2 = 1 - \frac{\delta^2}{M^2} < 1 . $$
So $\lVert I - T(tg) \rVert = \lVert T(1 - tg) \rVert \le \lVert 1 - tg \rVert_\infty < 1$. By the Neumann series (@prop:cmap-neumann), $T(tg) = tc \, (T(a) - \lambda)$ is invertible, and $\lambda$ is not in the spectrum.
:::

The curve $a(\mathbb{T})$ in @fig:tplz-hull is the essential range of a symbol, and the dashed lines complete its convex hull.

::: figure fig:tplz-hull {fig=n24-tplz-hull width=0.6}
The curve $a(\mathbb{T})$ for $a(z) = z + \frac14 z^4$. The spectrum of $T(a)$ is the region that the curve encloses, together with the curve. The light part is the rest of the convex hull. The dot is the point $-1$. It is in the convex hull, but not in the spectrum (@exr:tplz-analytic-inverse).
:::

The spectrum lies between the two sets, and it can be different from both. In @fig:tplz-hull the symbol is a polynomial. For such a symbol the spectrum is the image $a(\overline{\mathbb{D}})$ of the closed disc, by @exr:tplz-analytic-inverse. For the shift this gives the closed disc, in agreement with @prop:sptr-shift. A continuous symbol without this special form needs the number of turns of the curve around $\lambda$, and this is a subject of Chapter 11. For a real symbol we can answer the question now.

::: corollary cor:tplz-real-symbol (Real symbols) {lean="none: the library has no Toeplitz operators on the Hardy space"}
Let $a \in L^\infty(\mathbb{T})$ be real, and let $\alpha$ and $\beta$ be the least and the greatest number in its essential range. Then the spectrum of $T(a)$ is the whole interval $[\alpha, \beta]$.
:::

::: proof
By the theorem, $\alpha$ and $\beta$ are in the spectrum, and the spectrum is contained in $[\alpha, \beta]$. Let $\alpha < \lambda < \beta$, and suppose that $T(a - \lambda)$ is invertible. Let $b = a - \lambda$, and let $f \in H^2$ be the solution of $T(b) f = 1$. Then $bf = 1 + g$, where $g$ has only coefficients with a negative index. The functions $\overline{f}$ and $1 + g$ are both conjugates of functions in $H^2$. By @lem:tplz-products for the conjugates, the function $b |f|^2 = \overline{f} (1 + g)$ has the coefficient 0 for each index $n > 0$. It is real, so its coefficients with $n < 0$ are 0 too, and $b |f|^2$ is a constant $\gamma$.

We have $f \ne 0$, so $f \ne 0$ almost everywhere by @thm:tplz-log-integrable. So $b$ has the sign of $\gamma$ almost everywhere, or $b = 0$ almost everywhere if $\gamma = 0$. But $b < 0$ on a set of positive measure, since $\alpha < \lambda$, and $b > 0$ on a set of positive measure, since $\lambda < \beta$. This is a contradiction.
:::

So a real symbol with a gap in its essential range gives an operator without a gap in its spectrum. If $a = 1$ on one half of the circle and $a = 0$ on the other half, the multiplication by $a$ on $L^2(\mathbb{T})$ is a projection with the spectrum $\{0, 1\}$. The spectrum of $T(a)$ is $[0, 1]$.

::: pitfall pit:tplz-sections (Corners of a product)
Even if $T(ab) = T(a) T(b)$, the corners need not satisfy $T_n(ab) = T_n(a) T_n(b)$. For $a = z^{-1}$ and $b = z$ the left side is the unit matrix. In $T_n(z^{-1}) T_n(z)$ the last diagonal entry is 0, because the column $n - 1$ of $T_n(z)$ is 0. The rule for corners holds if both matrices are lower triangular, or if both are upper triangular.
:::

::: check chk:tplz-toeplitz
1. Compute $T(z^{-1}) f$ and $T(z^{-2} + z) f$ for $f = 1 + 2z + 3z^2$.
2. Show that $T(a)^* T(a) = T(|a|^2)$ for $a \in H^\infty$.
3. Which numbers are in the spectrum of $T(a)$ for $a(z) = z + z^{-1}$? Does $T(a)$ have a bounded inverse?
:::
