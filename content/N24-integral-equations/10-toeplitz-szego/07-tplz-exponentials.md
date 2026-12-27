---
title: A determinant of four exponentials
---

This section is about two bounded operators $X$ and $Y$ on a separable complex Hilbert space $H$, and about the product $e^{-X} e^{Y} e^{X} e^{-Y}$. If $X$ and $Y$ commute, the product is $I$. If they do not commute, the product measures how far they are from this. We compute its determinant. In the next section $X$ and $Y$ are Toeplitz operators, and the determinant is the constant in the strong limit theorem.

As in @sec:fdet-trace-class, a trace class operator is a product $UV$ of two Hilbert-Schmidt operators, where the space between the two factors may be a different one. A finite sum of such products is again one product. If $T$ is a trace class operator and $C$ is bounded, then $CT$ and $TC$ are trace class operators, and $\operatorname{tr} CT = \operatorname{tr} TC$.

For matrices the determinant of $e^{-X} e^{Y} e^{X} e^{-Y}$ is 1, because the determinants of $e^X$ and $e^{-X}$ cancel. The trace of $YX - XY$ is 0. In a space of infinite dimension this trace can be different from 0, even if $YX - XY$ has finite rank (@pit:fdet-commutator).

::: theorem thm:tplz-exponentials (The determinant of four exponentials) {lean="none: the library has no determinants of operators on spaces of infinite dimension"}
Let $X$ and $Y$ be bounded operators on $H$, and let $YX - XY$ be a finite sum of products of two Hilbert-Schmidt operators. Then $e^{-X} e^{Y} e^{X} e^{-Y} - I$ is a product of two Hilbert-Schmidt operators, and
$$ \det \big( e^{-X} e^{Y} e^{X} e^{-Y} \big) = e^{\operatorname{tr} (YX - XY)} . $$ {#eq:tplz-exponentials}
:::

J. William Helton and Roger Howe studied such determinants and traces [@heltonhowe1973], and Torsten Ehrhardt extended the formula [@ehrhardt2003]. The idea of the proof is to put a parameter $t$ in front of $X$. The logarithm of the determinant turns out to be linear in $t$. To use the rule for the derivative of a determinant, we need factors that depend on $t$ in a differentiable way. This is the content of the next lemma.

::: lemma lem:tplz-commutator (Commutators with an exponential) {lean="none: the library has no ideal of trace class operators"}
Let $W$ and $X$ be bounded operators on $H$ such that $WX - XW = UV$ with Hilbert-Schmidt operators $V : H \to H'$ and $U : H' \to H$. Then there are a Hilbert space $K$, a Hilbert-Schmidt operator $\mathcal{V} : H \to K$ and Hilbert-Schmidt operators $\mathcal{U}(t) : K \to H$ for $t \in \mathbb{R}$ such that
$$ W e^{tX} - e^{tX} W = \mathcal{U}(t) \, \mathcal{V} , $$ {#eq:tplz-commutator}
and $\mathcal{U}(t)$ is differentiable in the Hilbert-Schmidt norm.
:::

::: proof
For $n \ge 1$ we move $W$ through the factors of $X^n$ one after the other:
$$ W X^n - X^n W = \sum_{i + j = n - 1} X^i (WX - XW) X^j = \sum_{i + j = n - 1} X^i \, U V X^j . $$
We multiply by $\frac{t^n}{n!}$ and sum over $n$. This gives
$$ W e^{tX} - e^{tX} W = \sum_{i, j \ge 0} \frac{t^{i+j+1}}{(i+j+1)!} \, X^i \, U V X^j . $$ {#eq:tplz-commutator-series}
Let $K$ be the direct sum of countably many copies of $H'$, one for each pair $(i, j)$. We split the factor $\frac{1}{(i+j+1)!}$ between the two operators:
$$ \mathcal{V} x = \Big( \frac{1}{\sqrt{i! \, j!}} \, V X^j x \Big)_{i, j} , \qquad \mathcal{U}(t) (y_{ij}) = \sum_{i, j} t^{i+j+1} \, \frac{\sqrt{i! \, j!}}{(i+j+1)!} \, X^i U y_{ij} . $$
Their product is the right side of @eq:tplz-commutator-series. The squares of the Hilbert-Schmidt norms of the blocks add up. For $\mathcal{V}$ we get at most $\lVert V \rVert_{\mathrm{HS}}^2 \sum_{i, j} \frac{\lVert X \rVert^{2j}}{i! \, j!} < \infty$.

For $\mathcal{U}(t)$ we collect the blocks with $i + j + 1 = n$. This gives $\mathcal{U}(t) = \sum_{n \ge 1} t^n \, \mathcal{U}_n$. Let $c = \max(1, \lVert X \rVert)$. There are $n$ blocks, and $i! \, j! \le (n-1)!$. So
$$ \lVert \mathcal{U}_n \rVert_{\mathrm{HS}}^2 \le n \cdot \frac{(n-1)!}{(n!)^2} \, c^{2n} \, \lVert U \rVert_{\mathrm{HS}}^2 = \frac{c^{2n}}{n!} \, \lVert U \rVert_{\mathrm{HS}}^2 . $$
The power series $\sum_n t^n \, \mathcal{U}_n$ and its derived series converge in the Hilbert-Schmidt norm for each $t$. The Hilbert-Schmidt operators from $K$ to $H$ with this norm form a Hilbert space, so the sum exists, and it may be differentiated term by term.
:::

::: proof (Proof of @thm:tplz-exponentials)
*Step 1: a function of $t$.* We use the lemma with $Y$ in the place of $X$ and $X$ in the place of $W$. The commutator $XY - YX$ is a trace class operator. So for $s \in \mathbb{R}$
$$ X e^{sY} - e^{sY} X = \mathcal{U}_1(s) \, \mathcal{V}_1 $$ {#eq:tplz-step-one}
with a differentiable $\mathcal{U}_1$. In particular $R = e^Y X - X e^Y$ is a trace class operator. Now we use the lemma for $W = e^Y$ and $X$. This gives $e^Y e^{tX} - e^{tX} e^Y = \mathcal{U}(t) \mathcal{V}$. So
$$ A(t) = e^{-tX} e^{Y} e^{tX} e^{-Y} = I + e^{-tX} \, \mathcal{U}(t) \cdot \mathcal{V} \, e^{-Y} . $$
Both factors after $I$ are Hilbert-Schmidt operators. The first one is differentiable in $t$, and the second one does not depend on $t$. For $t = 1$ this is the first claim.

*Step 2: the derivative.* Let $f(t) = \det A(t)$, so $f(0) = 1$. The operator $A(t)$ is invertible, so $f(t) \ne 0$, and by part 5 of @thm:fdet-trace-class-determinant
$$ \frac{f'(t)}{f(t)} = \operatorname{tr} \big( A(t)^{-1} A'(t) \big) . $$
The product rule gives, since $X$ commutes with $e^{tX}$,
$$ A'(t) = e^{-tX} \big( e^Y X - X e^Y \big) e^{tX} e^{-Y} = e^{-tX} R \, e^{tX} e^{-Y} . $$
With $A(t)^{-1} = e^{Y} e^{-tX} e^{-Y} e^{tX}$ we get
$$ A(t)^{-1} A'(t) = \big( e^{Y} e^{-tX} \big) \, e^{-Y} R \, \big( e^{tX} e^{-Y} \big) . $$
The operator $e^{-Y} R$ is a trace class operator, and the two brackets are bounded and inverse to each other. So the trace is $\operatorname{tr}(e^{-Y} R)$. It does not depend on $t$. Hence $f(t) = e^{t \operatorname{tr}(e^{-Y} R)}$, and
$$ \det \big( e^{-X} e^{Y} e^{X} e^{-Y} \big) = f(1) = e^{\operatorname{tr} (X - e^{-Y} X e^{Y})} . $$

*Step 3: the trace.* It remains to show $\operatorname{tr} (X - e^{-Y} X e^{Y}) = \operatorname{tr}(YX - XY)$. Let $g(s) = X - e^{-sY} X e^{sY}$. By @eq:tplz-step-one, $g(s) = - e^{-sY} \, \mathcal{U}_1(s) \cdot \mathcal{V}_1$. The first factor is differentiable in the Hilbert-Schmidt norm. By the bound for the trace in @prop:fdet-trace, $\operatorname{tr} g(s)$ is differentiable, and its derivative is the trace of $g'(s)$. The product rule gives
$$ g'(s) = e^{-sY} (YX - XY) \, e^{sY} , \qquad \operatorname{tr} g'(s) = \operatorname{tr} (YX - XY) . $$
Since $g(0) = 0$, we have $\operatorname{tr} g(1) = \operatorname{tr}(YX - XY)$.
:::

In step 2 the rule $\operatorname{tr} CT = \operatorname{tr} TC$ is applied to the trace class operator $e^{-Y} R$ and to bounded operators. It is not possible to use it for $\operatorname{tr}(YX - XY)$ itself and to conclude that this is 0, because $X$ and $Y$ are only bounded.

::: example ex:tplz-four-shifts (Exponentials of the two shifts)
Let $X = S$ be the right shift on $H^2$ and $Y = S^*$. Then $YX - XY = S^* S - S S^*$ is the projection onto the constant functions. This is an operator of rank 1 with the trace 1. The theorem gives
$$ \det \big( e^{-S} e^{S^*} e^{S} e^{-S^*} \big) = e . $$
If we replace $S$ by its corner $S_n = T_n(z)$, the determinant is 1 for each $n$. The commutator $S_n^* S_n - S_n S_n^*$ has the diagonal entries $1, 0, \dots, 0, -1$. The first entry is the one of the infinite operator. The last entry $-1$ comes from the cut, and it makes the trace 0. When $n$ grows, this entry moves away, and in the limit it is lost.
:::

So we must not cut the four factors one by one. If we first multiply the four infinite operators and cut then, the determinants converge to $e$ by part 1 of @thm:fdet-trace-class-determinant. The next section shows that these numbers are the Toeplitz determinants of the symbol $e^{z + 1/z}$.

::: check chk:tplz-exponentials
1. What does the theorem say for the determinant of $e^{-Y} e^{X} e^{Y} e^{-X}$? Check that this agrees with parts 2 and 3 of @thm:fdet-trace-class-determinant.
2. Compute the determinant for $X = xS$ and $Y = yS^*$ with complex numbers $x$ and $y$.
3. Let $X$ and $Y$ be Hilbert-Schmidt operators. Show that the determinant is 1.
:::
