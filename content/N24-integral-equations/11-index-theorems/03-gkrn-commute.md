---
title: Two symbols
---

By @prop:tplz-product the operators $T(ab)$ and $T(a) T(b)$ are in general different. This section shows that the difference does not matter for the index if one of the two symbols is continuous. So the Toeplitz operators with continuous symbols, up to compact operators, are as simple as the continuous functions on the circle.

## The error is compact

Recall $T(a) f = P(af)$ and $H(a) f = P(a \cdot Jf)$ for $f \in H^2$, where $P$ is the projection of $L^2(\mathbb{T})$ onto $H^2$ and $(Jf)(z) = z^{-1} f(z^{-1})$. The operator $J$ sends $z^k$ to $z^{-1-k}$. So $J^2 = I$ and $I - P = JPJ$. Let $S = 2P - I$. This operator is $+1$ on $H^2$ and $-1$ on the negative powers of $z$. By @eq:plem-circle it is the singular Cauchy operator of the unit circle.

::: proposition prop:gkrn-semicommutator (Products up to compact operators) {lean="none: the library has no Toeplitz and no Hankel operators"}
Let $a, b \in L^\infty(\mathbb{T})$.

1. If $a$ or $b$ is continuous, then $T(a) T(b) - T(ab)$ and $T(a) T(b) - T(b) T(a)$ are compact operators on $H^2$.
2. If $a$ is continuous, then $aP - Pa$ and $aS - Sa$ are compact operators on $L^2(\mathbb{T})$.
:::

::: proof
1. The first difference is $-H(a) H(\tilde b)$. It is compact by @cor:tplz-product-error. The condition is symmetric in $a$ and $b$, so $T(b) T(a) - T(ab)$ is compact too. Subtract.

2. We split $aP - Pa$ into two parts:
$$ aP - Pa = (I - P) a P - P a (I - P) . $$ {#eq:gkrn-two-corners}
Since $I - P = JPJ$, we have $P a (I - P) = (P a J P) \, J$. The operator $PaJP$ is $H(a)$ on $H^2$ and 0 on the complement, so it is compact (@prop:tplz-hankel-compact). Thus $P a (I - P)$ is compact. The other part $(I - P) a P$ is the adjoint operator of $P \overline{a} (I - P)$, and $\overline{a}$ is continuous. So it is compact by @thm:fred-schauder. Finally $aS - Sa = 2(aP - Pa)$.
:::

Part 2 is the statement of @lem:siec-commutator for the circle. There a kernel gave the proof, on a general curve. Here the reason is the matrix. The two parts in @eq:gkrn-two-corners are the corners of the two-sided matrix $(a_{j-k})$ where one index is negative and the other is not. For a trigonometric polynomial these corners have only finitely many entries. @fig:gkrn-corner shows the same for the matrix of $T(ab) - T(a)T(b)$.

::: figure fig:gkrn-corner {fig=n24-gkrn-corner width=0.85}
The first 16 rows and columns of $T(ab) - T(a) T(b)$ on a logarithmic scale. Left: $a = b = \frac{1}{1.4 - \cos\theta}$, an analytic symbol. Right: $a = b = 1$ on the upper half of the circle and $-1$ on the lower half, as in @ex:gkrn-two-jumps. On the left the entries decrease by a fixed factor from one row to the next. On the right they decrease slowly. White cells are entries below $10^{-4}$ on the left, and entries equal to 0 on the right.
:::

::: example ex:gkrn-two-jumps (Two symbols with a jump)
Let $a = 1$ on the upper half of the circle and $a = -1$ on the lower half. Then $a_k = \frac{2}{\pi i k}$ for odd $k$, and $a_k = 0$ for even $k$. We have $a^2 = 1$ and $\tilde a = -a$. So
$$ I - T(a)^2 = H(a) H(\tilde a) = -H(a)^2 = \frac{4}{\pi^2} R^2 , $$ {#eq:gkrn-two-jumps}
where the matrix $R$ has the entry $\frac{1}{j+k+1}$ if $j + k$ is even, and 0 otherwise. Take the unit vectors $f_n = n^{-1/2} (1 + z + \dots + z^{n-1})$ of @ex:tplz-hilbert, which tend weakly to 0. At least half of the pairs $(j, k)$ with $0 \le j, k < n$ have an even sum. So $\langle f_n, R f_n \rangle \ge \frac1n \cdot \frac{n^2}{2} \cdot \frac{1}{2n} = \frac14$. Since $R$ is self-adjoint, $\langle f_n, R^2 f_n \rangle = \lVert R f_n \rVert^2 \ge \frac{1}{16}$. A compact operator would give the limit 0 (@prop:fred-weak-to-norm). So $I - T(a)^2$ is not compact. The condition that one symbol is continuous cannot be dropped from the proposition.
:::

## What a compact operator cannot hide

A compact operator is small on functions that go weakly to 0. The next lemma uses this to read off the symbol from $T(a) + K$.

::: lemma lem:gkrn-translates (Shifted test functions) {lean="none: the library has no Toeplitz operators on the Hardy space"}
Let $a \in L^\infty(\mathbb{T})$, let $K$ be a compact operator on $H^2$, and let $q$ be a trigonometric polynomial. Then $z^n q \in H^2$ for large $n$, the functions $z^n q$ tend weakly to 0, and
$$ \lim_{n \to \infty} \lVert (T(a) + K) (z^n q) \rVert_2 = \lVert aq \rVert_2 . $$ {#eq:gkrn-translates}
In particular $\lVert T(a) + K \rVert \ge \lVert a \rVert_\infty$.
:::

::: proof
For $g \in L^2(\mathbb{T})$ the number $\langle g, z^n q \rangle = \sum_k \overline{g_{n+k}} \, q_k$ is a finite sum of coefficients of $g$ with large indices, so it tends to 0. This is the weak convergence, and $\lVert K(z^n q) \rVert_2 \to 0$ by @prop:fred-weak-to-norm.

Let $g = aq \in L^2(\mathbb{T})$. Then $T(a)(z^n q) = P(z^n g) = z^n g - (I - P)(z^n g)$. The last term has the norm
$$ \lVert (I - P)(z^n g) \rVert_2^2 = \sum_{k < -n} |g_k|^2 \longrightarrow 0 , $$ {#eq:gkrn-tail}
and $\lVert z^n g \rVert_2 = \lVert g \rVert_2$. This proves @eq:gkrn-translates. All functions $z^n q$ have the norm $\lVert q \rVert_2$. So $\lVert aq \rVert_2 \le \lVert T(a) + K \rVert \, \lVert q \rVert_2$ for each $q$, and part 1 of @lem:tplz-multiplication gives the bound for $\lVert a \rVert_\infty$.
:::

For $K = 0$ the bound is the theorem of Brown and Halmos (@thm:tplz-brown-halmos). The lemma says more: no compact operator can make the norm smaller. A nonzero Toeplitz operator is never compact.

## The Toeplitz algebra

::: definition def:gkrn-toeplitz-algebra (Toeplitz algebra) {lean="none: the library has no Toeplitz operators on the Hardy space"}
The **Toeplitz algebra** $\mathcal{T}$ is the smallest closed subalgebra of $B(H^2)$ that contains the operators $T(a)$ for all $a \in C(\mathbb{T})$.
:::

::: theorem thm:gkrn-toeplitz-algebra (The Toeplitz algebra) {lean="none: rests on prop:gkrn-semicommutator"}
Let $\mathcal{K}$ be the set of compact operators on $H^2$.

1. $\mathcal{T} = \{ T(a) + K : a \in C(\mathbb{T}), \, K \in \mathcal{K} \}$, and $a$ and $K$ are determined by $T(a) + K$.
2. $\mathcal{T}$ is also the smallest closed subalgebra of $B(H^2)$ that contains $T(z)$ and $T(z^{-1})$.
3. The map $T(a) + K \mapsto a$ respects sums, products and adjoints. Its kernel is $\mathcal{K}$, and it gives an isometric isomorphism
$$ \mathcal{T} / \mathcal{K} \; \cong \; C(\mathbb{T}) . $$ {#eq:gkrn-toeplitz-quotient}
:::

::: proof
*Plan.* Let $\mathcal{T}'$ be the set on the right side in part 1. Steps 1 and 2 show that it is a closed algebra. Step 3 shows that it is contained in each closed algebra $\mathcal{A}$ with $T(z), T(z^{-1}) \in \mathcal{A}$. Step 4 computes the quotient norm.

*Step 1. An algebra.* If $T(a) + K = T(b) + L$, then $T(a - b) + (K - L) = 0$, and @lem:gkrn-translates gives $a = b$. So $K = L$. By @prop:gkrn-semicommutator
$$ (T(a) + K)(T(b) + L) = T(ab) + \text{a compact operator} , \qquad (T(a) + K)^* = T(\overline{a}) + K^* . $$
So $\mathcal{T}'$ is an algebra that contains the adjoints of its elements, and $T(a) + K \mapsto a$ respects the operations.

*Step 2. It is closed.* Let $A_n = T(a_n) + K_n$ converge to $A$ in norm. By @lem:gkrn-translates $\lVert a_n - a_m \rVert_\infty \le \lVert A_n - A_m \rVert$. So $a_n$ converges uniformly to a continuous function $a$, and $T(a_n) \to T(a)$. Then $K_n = A_n - T(a_n)$ converges too, and the limit is compact (@prop:fred-ideal). So $A \in \mathcal{T}'$.

*Step 3. It is the smallest one.* Let $\mathcal{A}$ be a closed subalgebra that contains $T(z)$ and $T(z^{-1})$. It contains $I = T(z^{-1}) T(z)$ and $E_0 = I - T(z) T(z^{-1})$, the projection onto the constants. For $j, k \ge 0$ the operator
$$ E_{jk} = T(z)^j \, E_0 \, T(z^{-1})^k $$ {#eq:gkrn-matrix-units}
sends $z^k$ to $z^j$, and all other powers to 0. So $\mathcal{A}$ contains each operator whose matrix has only finitely many entries different from 0. Let $K$ be compact and let $P_n$ be the projection onto the span of $1, z, \dots, z^{n-1}$. The image of the unit ball under $K$ lies in a compact set, and $P_n f \to f$ uniformly on compact sets. So $\lVert P_n K - K \rVert \to 0$. The same for $K^*$ gives $\lVert K P_n - K \rVert \to 0$, and thus $\lVert P_n K P_n - K \rVert \to 0$. So $K \in \mathcal{A}$. For a trigonometric polynomial $p$ the operator $T(p) = \sum_k p_k T(z^k)$ is in $\mathcal{A}$, because $T(z^{k}) = T(z)^k$ and $T(z^{-k}) = T(z^{-1})^k$ for $k \ge 0$. Each $a \in C(\mathbb{T})$ is a uniform limit of such $p$ (@thm:fejr-fejer), so $T(a) \in \mathcal{A}$. Thus $\mathcal{T}' \subseteq \mathcal{A}$. With $\mathcal{A} = \mathcal{T}$ and with the algebra of part 2, both parts follow, since $\mathcal{T}'$ is itself a closed algebra that contains all $T(a)$.

*Step 4. The norm.* The kernel of the map consists of the operators $T(0) + K$. The norm of the class of $T(a)$ in the quotient is $\inf_K \lVert T(a) + K \rVert$. It is at least $\lVert a \rVert_\infty$ by @lem:gkrn-translates and at most $\lVert T(a) \rVert \le \lVert a \rVert_\infty$.
:::

So one operator, the shift, with its adjoint creates all of $\mathcal{T}$. Modulo compact operators the shift is the function $z$, and each element is a continuous function of it. We can now read questions about $\mathcal{T}$ as questions about functions. For instance, a function $a$ without zeros has the inverse $\frac1a$ in $C(\mathbb{T})$, and so $T(a)$ has the inverse $T(\frac1a)$ up to compact operators. The next section starts from this remark.

::: pitfall pit:gkrn-no-homomorphism (An invertible class with no invertible operator)
The class of $T(a)$ in $\mathcal{T}/\mathcal{K}$ is the function $a$. If $a$ has no zeros, the class is invertible, for $a = z$ as well as for $a = 1$. But $T(z)$ is not invertible. The index depends only on the class, and it is the obstacle to an invertible operator in the class: if $\operatorname{ind} T(a) \ne 0$, no operator $T(a) + K$ is invertible. That a class is invertible does not tell us its index. For this we need the winding number of $a$, in @sec:gkrn-gohberg-krein.
:::

::: check chk:gkrn-commute
1. Compute $T(z) T(z^{-1}) - T(z^{-1}) T(z)$. Is it compact?
2. Which continuous function belongs to the operator $T(z)^2 T(z^{-1}) + 3 E_{00}$ of $\mathcal{T}$?
3. Let $a$ be real and continuous. Is $T(a)^2 - T(a^2)$ positive, negative, or neither, as a self-adjoint operator?
:::
