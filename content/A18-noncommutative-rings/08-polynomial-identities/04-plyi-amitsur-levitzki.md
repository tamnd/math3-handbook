---
title: The theorem of Amitsur and Levitzki
---

The staircase shows that an identity of $M_n(k)$ has degree at least $2n$. The standard polynomial $s_{2n}$ reaches this bound. Our proof uses the exterior algebra.

## Two facts on traces

Let $R$ be a commutative ring. The formal derivative of $g = \sum_i c_i x^i \in R[x]$ is $g' = \sum_i i c_i x^{i-1}$. It is additive, and it obeys the product rule $(gh)' = g'h + gh'$. Both sides are biadditive in $g$ and $h$, so it is enough to take $g = c x^i$ and $h = c' x^j$. Then both sides are $(i + j) cc' x^{i+j-1}$. By induction on the number of factors,
$$ (g_1 g_2 \cdots g_n)' = \sum_{i=1}^{n} g_1 \cdots g_{i-1} \, g_i' \, g_{i+1} \cdots g_n . $$ {#eq:plyi-product-rule}

For $b \in M_n(R)$ let $\chi(x) = \det(xI - b) \in R[x]$ be its characteristic polynomial. We use the [[adjugate]] of A1, @def:adjugate, over the commutative ring $R[x]$: its entry $(i, i)$ is the determinant of the matrix without row $i$ and column $i$. The determinant is given by @eq:det-formula of A1, over every commutative ring.

::: lemma lem:plyi-trace-adjugate (The trace of the adjugate) {lean="none: Mathlib has Matrix.adjugate and Matrix.charpoly, but this form is not there"}
Let $R$ be a commutative ring and $b \in M_n(R)$. Then $\operatorname{Tr} \operatorname{adj}(xI - b) = \chi'(x)$.
:::

::: proof
Put $M = xI - b$, so $M_{pq} = x \delta_{pq} - b_{pq}$ and $M_{pq}' = \delta_{pq}$. By @eq:det-formula and @eq:plyi-product-rule,
$$ \chi' = \sum_{\sigma} \operatorname{sgn} \sigma \sum_{i=1}^{n} \delta_{i \sigma(i)} \prod_{p \neq i} M_{p \sigma(p)} = \sum_{i=1}^{n} \sum_{\sigma(i) = i} \operatorname{sgn} \sigma \prod_{p \neq i} M_{p \sigma(p)} . $$
Fix $i$. A permutation $\sigma$ with $\sigma(i) = i$ is the same as a permutation $\tau$ of the set $\{1, \dots, n\} \setminus \{i\}$. We claim that $\sigma$ and $\tau$ have the same number of inversions modulo $2$ (A1, @def:permutation-sign). The inversions of $\sigma$ that do not involve the place $i$ are those of $\tau$. Let $a$ be the number of places $p < i$ with $\sigma(p) > i$. The $i - 1$ places $p < i$ carry $i - 1$ values other than $i$, and $(i - 1) - a$ of them are less than $i$. The values less than $i$ are $i - 1$ in number, so $a$ of them stand at places $q > i$. So exactly $2a$ inversions involve the place $i$, and $\operatorname{sgn} \sigma = \operatorname{sgn} \tau$. Hence the inner sum is the determinant of $M$ without row $i$ and column $i$, which is the entry $(i, i)$ of $\operatorname{adj} M$. The sum over $i$ is $\operatorname{Tr} \operatorname{adj} M$.
:::

A commutative $\mathbb{Q}$-algebra is a commutative ring that contains $\mathbb{Q}$. In it we may divide by every nonzero integer.

::: lemma lem:plyi-nilpotent-trace (Matrices with traces zero) {lean="none: Mathlib has Matrix.aeval_self_charpoly but not this consequence"}
Let $R$ be a commutative $\mathbb{Q}$-algebra and $b \in M_n(R)$ with $\operatorname{Tr}(b^j) = 0$ for $1 \leq j \leq n$. Then $b^n = 0$.
:::

::: proof
Write $\chi(x) = \sum_{k=0}^{n} c_k x^k$ with $c_n = 1$. The proof of A6, @thm:talg-cayley-hamilton, writes $\operatorname{adj}(xI - b) = \sum_{k=0}^{n-1} B_k x^k$ with $B_k \in M_n(R)$, and it shows
$$ B_{k-1} - b B_k = c_k I \qquad (0 \leq k \leq n) , $$ {#eq:plyi-adjugate-recursion}
with $B_{-1} = B_n = 0$. We claim that
$$ B_{k-1} = \sum_{i=k}^{n} c_i b^{i-k} \qquad (1 \leq k \leq n) . $$
For $k = n$, @eq:plyi-adjugate-recursion gives $B_{n-1} = c_n I = I$. If the claim holds for $k$, then $B_{k-2} = b B_{k-1} + c_{k-1} I = \sum_{i=k-1}^{n} c_i b^{i-k+1}$, which is the claim for $k - 1$.

By @lem:plyi-trace-adjugate, $\sum_k \operatorname{Tr}(B_k) x^k = \chi'(x) = \sum_k k c_k x^{k-1}$. So $\operatorname{Tr}(B_{k-1}) = k c_k$. The claim and $\operatorname{Tr}(b^0) = n$ give $\operatorname{Tr}(B_{k-1}) = n c_k + \sum_{i > k} c_i \operatorname{Tr}(b^{i-k})$. Hence
$$ (n - k) \, c_k = - \sum_{i = k+1}^{n} c_i \operatorname{Tr}(b^{i-k}) \qquad (1 \leq k \leq n) . $$ {#eq:plyi-newton}
Here $1 \leq i - k \leq n - 1$, so the right side is $0$. For $1 \leq k \leq n - 1$ we divide by $n - k$ and get $c_k = 0$. The case $k = 0$ of @eq:plyi-adjugate-recursion is the theorem of Cayley and Hamilton: $\sum_k c_k b^k = 0$. So $b^n + c_0 I = 0$. Its trace is $\operatorname{Tr}(b^n) + n c_0 = n c_0$, so $n c_0 = 0$ and $c_0 = 0$. Hence $b^n = 0$.
:::

The relations @eq:plyi-newton are Newton's identities between the coefficients of $\chi$ and the traces of the powers of $b$. We needed them only in this form.

## The theorem

::: theorem thm:plyi-amitsur-levitzki (Amitsur and Levitzki) {lean="none: Mathlib has Matrix.aeval_self_charpoly but not this theorem"}
Let $C$ be a commutative ring and $n \geq 1$. Then $s_{2n}(a_1, \dots, a_{2n}) = 0$ for all $a_1, \dots, a_{2n} \in M_n(C)$.
:::

We call this result the **Amitsur-Levitzki theorem**.

The plan of the proof:

1. It is enough to treat commutative $\mathbb{Q}$-algebras $C$, since $s_{2n}$ at matrices of variables has integer polynomials as entries.
2. With generators $e_1, \dots, e_{2n}$ of an exterior algebra, $a = \sum_i a_i e_i$ has $a^{2n} = s_{2n}(a_1, \dots, a_{2n}) \, e_1 \cdots e_{2n}$.
3. The entries of $b = a^2$ commute, and $\operatorname{Tr}(b^j) = 0$ for all $j \geq 1$.
4. So $b^n = 0$ by @lem:plyi-nilpotent-trace, and $a^{2n} = b^n = 0$.

::: proof
*Step 1.* Let $P = \mathbb{Z}[x_{tpq}]$ be the polynomial ring over $\mathbb{Z}$ in the $2n^3$ variables $x_{tpq}$ with $1 \leq t \leq 2n$ and $1 \leq p, q \leq n$. Let $X_t = (x_{tpq})_{p,q} \in M_n(P)$. The entries of $s_{2n}(X_1, \dots, X_{2n})$ are polynomials $g_{pq} \in P$. Suppose the theorem holds for the commutative $\mathbb{Q}$-algebra $\mathbb{Q}[x_{tpq}]$. Then $g_{pq} = 0$ in $\mathbb{Q}[x_{tpq}]$, so $g_{pq} = 0$ in $P$. For any $C$ and $a_1, \dots, a_{2n} \in M_n(C)$, the substitution $x_{tpq} \mapsto (a_t)_{pq}$ is a ring homomorphism $P \to C$. The entries of a product of matrices are sums of products of entries, so the homomorphism sends $g_{pq}$ to the entry $(p, q)$ of $s_{2n}(a_1, \dots, a_{2n})$. So this entry is $0$. From now on, $C$ is a commutative $\mathbb{Q}$-algebra.

*Step 2.* Let $E = \Lambda(C^{2n})$ over $C$, with the standard basis vectors $e_1, \dots, e_{2n}$ of $C^{2n}$. By A6, @thm:talg-exterior-basis, the elements $e_S$ for $S \subseteq \{1, \dots, 2n\}$ form a basis of $E$ over $C$. As in @ex:plyi-exterior, the span $E_0$ of the $e_S$ with $\lvert S \rvert$ even is a commutative subring, central in $E$, and it contains $C = C e_\varnothing$. The span $E_1$ of the $e_S$ with $\lvert S \rvert$ odd has $uv = -vu$ for $u, v \in E_1$, and $E_0 E_1 \subseteq E_1$, $E_1 E_1 \subseteq E_0$.

Let $a \in M_n(E)$ be the matrix with the entries $a_{pq} = \sum_{i} (a_i)_{pq} e_i$. We write $a = \sum_i a_i e_i$. The entries of the $a_i$ lie in $C$, which is central in $E$. So a product of matrices $a_{i_1} e_{i_1}, \dots, a_{i_r} e_{i_r}$ is $a_{i_1} \cdots a_{i_r} \, e_{i_1} \cdots e_{i_r}$. Hence
$$ a^{2n} = \sum_{i_1, \dots, i_{2n}} a_{i_1} \cdots a_{i_{2n}} \, e_{i_1} \cdots e_{i_{2n}} . $$
If two of the indices agree, then $e_{i_1} \cdots e_{i_{2n}} = 0$: swaps bring the two equal letters together, and $e_i e_i = 0$. Otherwise $i_t = \sigma(t)$ for a permutation $\sigma$. Then swaps of neighbors sort the word, and by A1, @lem:sign-exchange, $e_{\sigma(1)} \cdots e_{\sigma(2n)} = \operatorname{sgn}(\sigma) \, e_1 \cdots e_{2n}$ (@fig:plyi-exterior). So
$$ a^{2n} = s_{2n}(a_1, \dots, a_{2n}) \; e_1 e_2 \cdots e_{2n} . $$ {#eq:plyi-rosset}
Since $e_1 \cdots e_{2n}$ is a basis vector of $E$ over $C$, an entry $c \, e_1 \cdots e_{2n}$ with $c \in C$ is $0$ only if $c = 0$. So it is enough to show that $a^{2n} = 0$.

*Step 3.* Let $b = a^2$. The entries of $a$ lie in $E_1$, so those of $b$ lie in $E_1 E_1 \subseteq E_0$. So $b \in M_n(E_0)$, and $E_0$ is a commutative $\mathbb{Q}$-algebra. For matrices $u, v$ with entries in $E_1$,
$$ \operatorname{Tr}(uv) = \sum_{p,q} u_{pq} v_{qp} = - \sum_{p,q} v_{qp} u_{pq} = - \operatorname{Tr}(vu) . $$
Let $j \geq 1$. The matrix $a^{2j-1} = b^{j-1} a$ has its entries in $E_0 E_1 \subseteq E_1$. So $\operatorname{Tr}(b^j) = \operatorname{Tr}(a \cdot a^{2j-1}) = - \operatorname{Tr}(a^{2j-1} \cdot a) = - \operatorname{Tr}(b^j)$. Hence $2 \operatorname{Tr}(b^j) = 0$, and $\operatorname{Tr}(b^j) = 0$, since we may divide by $2$.

*Step 4.* By @lem:plyi-nilpotent-trace over $R = E_0$, we get $b^n = 0$. So $a^{2n} = b^n = 0$, and @eq:plyi-rosset gives $s_{2n}(a_1, \dots, a_{2n}) = 0$.
:::

We divided by $2$ in Step 3, and by $n - k$ and by $n$ in @lem:plyi-nilpotent-trace. Step 1 is what lets the theorem hold over every commutative ring, also in characteristic $2$.

::: figure fig:plyi-exterior {fig=a18-plyi-exterior width=0.8}
One term of $a^4$ for $n = 2$: the word $a_3 a_1 a_4 a_2 \, e_3 e_1 e_4 e_2$. Sorting $e_3 e_1 e_4 e_2$ into $e_1 e_2 e_3 e_4$ needs three swaps of neighbors, one for each crossing of the lines. So the term is $-a_3 a_1 a_4 a_2 \, e_1 e_2 e_3 e_4$, with the sign of the permutation $(3, 1, 4, 2)$ in $s_4$.
:::

With @prop:plyi-staircase we now know the least degree of an identity of $M_n(k)$ over a field $k$. It is exactly $2n$, and $s_{2n}$ has this degree.

::: example ex:plyi-quaternions (The quaternions satisfy $s_4$)
The real quaternions $\mathbb{H}$ have the basis $1, i, j, k$ with $i^2 = j^2 = -1$ and $k = ij = -ji$. The $\mathbb{R}$-linear map
$$ \alpha + \beta i + \gamma j + \delta k \mapsto \begin{pmatrix} \alpha + \beta i & \gamma + \delta i \\ -\gamma + \delta i & \alpha - \beta i \end{pmatrix} \in M_2(\mathbb{C}) $$
is injective. It sends $i$, $j$ and $k$ to the matrices $u = \begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}$, $v = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ and $w = \begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}$. A computation gives $u^2 = v^2 = -I$ and $uv = w = -vu$. These rules fix all products of basis elements, so the map is a homomorphism of $\mathbb{R}$-algebras. So $\mathbb{H}$ is isomorphic to a subalgebra of $M_2(\mathbb{C})$, and it satisfies $s_4$ by @thm:plyi-amitsur-levitzki. This is better than $s_5$, which @prop:plyi-standard gives from $\dim \mathbb{H} = 4$.
:::

::: check chk:plyi-amitsur-levitzki

1. For $n = 1$, what does @eq:plyi-rosset say, and why is @thm:plyi-amitsur-levitzki clear then?
2. Let $b = E_{11} \in M_2(\mathbb{Q})$. Find $\chi$, and check @eq:plyi-newton for $k = 1$ by hand.
3. Over $\mathbb{F}_2$, let $b = I \in M_2(\mathbb{F}_2)$. Show that $\operatorname{Tr}(b) = \operatorname{Tr}(b^2) = 0$ but $b^2 \neq 0$. Which step of @lem:plyi-nilpotent-trace fails?
:::
