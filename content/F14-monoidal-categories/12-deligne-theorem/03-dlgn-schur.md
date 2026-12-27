---
title: Schur functors
---

The square $X \otimes X$ splits into two parts, one for each irreducible representation of $S_2$. For $X^{\otimes 3}$ the group is $S_3$, with irreducible representations of dimensions 1, 2, 1. Which parts do we get, and what are their dimensions if $\dim X = \frac{1}{2}$?

In this section $K$ has characteristic 0. Let $\mathcal{C}$ be a symmetric monoidal category that is linear over $K$, with finite direct sums and split idempotents. We extend $w \mapsto P_w$ linearly to an algebra homomorphism $P \colon K[S_n] \to \operatorname{End}(X^{\otimes n})$.

Let $\lambda \vdash n$ be a partition of $n$. The [[specht-module|Specht module]] $S^\lambda$ has a basis in which $S_n$ acts by matrices of integers (@cor:ytab-dimension). So it is defined over $K$. Its dimension is the number $f^\lambda$ of standard tableaux. The actions on all $S^\lambda$ give a homomorphism of algebras
$$ K[S_n] \to \prod_{\lambda \vdash n} \operatorname{End}_K(S^\lambda) . $$ {#eq:dlgn-group-algebra}
It is an isomorphism. For $K = \mathbb{C}$ this is @cor:artw-closed with @thm:ytab-irreducible. A matrix of rational numbers that is invertible over $\mathbb{C}$ is invertible over $\mathbb{Q}$, so the claim holds for $K = \mathbb{Q}$, and then for each field $K \supseteq \mathbb{Q}$.

The branching rule (@thm:ytab-branching) is proved in A8 over $\mathbb{C}$, and it holds over $K$ too. Over $\mathbb{Q}$ the restriction of $S^\lambda$ to $S_{n - 1}$ is a sum of some $S^\mu$, by the isomorphism for $n - 1$. Over $\mathbb{C}$ we see which $\mu$ occur and how often. For $n = 1$ the rule says that $S^{(1)}$ restricts to $S^\varnothing = K$.

Choose a basis of each $S^\lambda$, and let $E^\lambda_{ij} \in K[S_n]$ act on $S^\lambda$ as the matrix unit with entry 1 in row $i$ and column $j$. On $S^\mu$ for $\mu \neq \lambda$ it acts as $0$. Then $e_\lambda = E^\lambda_{11}$ is an idempotent.

::: definition def:dlgn-schur-functor (Schur functor)
Let $\lambda \vdash n$. The **Schur functor** $S_\lambda \colon \mathcal{C} \to \mathcal{C}$ sends $X$ to the image $S_\lambda(X)$ of the idempotent $P(e_\lambda)$ on $X^{\otimes n}$. It sends $f \colon X \to Y$ to the restriction of $f^{\otimes n}$, which commutes with all $P_w$. For the empty partition $S_\varnothing(X) = I$.
:::

For $\lambda = (n)$ the idempotent is $\frac{1}{n!} \sum_w w$, and $S_\lambda(X)$ is the symmetric power. For $\lambda = (1^n)$ it is $\frac{1}{n!} \sum_w \operatorname{sgn}(w) w$, and we get the exterior power $\Lambda^n X$ of @eq:tnag-antisymmetrizer. Another basis of $S^\lambda$ gives an idempotent $a e_\lambda a^{-1}$ with $a$ invertible in $K[S_n]$, and $P(a)$ is an isomorphism between the two images.

A functor $F$ that is strong monoidal, symmetric and $K$-linear keeps this construction: $F(S_\lambda(X)) \cong S_\lambda(F(X))$.

::: theorem thm:dlgn-schur-decomposition (Tensor powers split into Schur functors)
Let $K$ have characteristic 0, let $\mathcal{C}$ be as above, and let $X$ be an object. Then
$$ X^{\otimes n} \cong \bigoplus_{\lambda \vdash n} S^\lambda \otimes S_\lambda(X) , $$ {#eq:dlgn-schur-decomposition}
where $S^\lambda \otimes Y$ is the direct sum of $f^\lambda$ copies of $Y$. The isomorphism is compatible with $S_n$: on the right, $w$ acts by its matrix on $S^\lambda$.
:::

::: proof
The matrix units satisfy $E^\lambda_{ij} E^\mu_{kl} = \delta_{\lambda \mu} \delta_{jk} E^\lambda_{il}$ and $\sum_{\lambda, i} E^\lambda_{ii} = 1$. So the $P(E^\lambda_{ii})$ are orthogonal idempotents with the sum 1, and $X^{\otimes n}$ is the direct sum of their images. Let $\iota \colon S_\lambda(X) \to X^{\otimes n}$ and $\pi$ be the splitting of $P(e_\lambda)$, so $\iota \pi = P(E^\lambda_{11})$ and $\pi \iota = 1$. Put
$$ \iota_i = P(E^\lambda_{i1}) \circ \iota , \qquad \pi_i = \pi \circ P(E^\lambda_{1i}) . $$
Then $\pi_i \iota_i = \pi P(E^\lambda_{11}) \iota = 1$ and $\iota_i \pi_i = P(E^\lambda_{i1} E^\lambda_{11} E^\lambda_{1i}) = P(E^\lambda_{ii})$. So the image of $P(E^\lambda_{ii})$ is a copy of $S_\lambda(X)$, for each $i = 1, \dots, f^\lambda$.

Let $w \in S_n$ act on $S^\lambda$ by the matrix $(w_{ij})$. Then $w E^\lambda_{j1} = \sum_i w_{ij} E^\lambda_{i1}$, and $P_w \circ \iota_j = \sum_i w_{ij} \, \iota_i$. This is the claim on the action.
:::

::: example ex:dlgn-odd-line (Which Schur functors kill the odd line)
On $L^{\otimes n}$ each $w$ acts as $\operatorname{sgn}(w)$. So $P(e_\lambda)$ is the value of $e_\lambda$ under the sign character. It is $1$ for $\lambda = (1^n)$ and $0$ for every other $\lambda$. For a line of even degree only $\lambda = (n)$ gives a nonzero object.
:::

## The dimension formula

Let $(i, j)$ be the box in row $i$ and column $j$ of the diagram of $\lambda$. Its *content* is $c(i, j) = j - i$, and its [[hook-length|hook length]] $h(i, j)$ is the number of boxes to the right of it in its row and below it in its column, with the box counted once (@fig:dlgn-contents).

::: figure fig:dlgn-contents {fig=f14-dlgn-contents width=0.85}
The diagram of $\lambda = (4, 2, 1)$. Left: the contents, constant on the diagonals, with the main diagonal shaded. Right: the hook lengths, with the hook of the first box shaded. The dimension of $S_\lambda(X)$ is the product of the numbers $t + c$ on the left, divided by the product of the numbers on the right, which is $6 \cdot 4 \cdot 2 \cdot 3 = 144$.
:::

::: theorem thm:dlgn-dimension (The dimension of a Schur functor)
Let $K$ have characteristic 0. Let $\mathcal{C}$ be a compact closed category that is a linear monoidal category over $K$ with finite direct sums, split idempotents and $\operatorname{End}(I) = K$. For each object $X$ with $\dim X = t$ and each partition $\lambda$
$$ \dim S_\lambda(X) = \prod_{(i, j) \in \lambda} \frac{t + c(i, j)}{h(i, j)} . $$ {#eq:dlgn-dimension}
:::

*Plan of the proof.* The dimension is the trace of an idempotent, and @prop:dlgn-cycles computes it in the group algebra. There it is $f^\lambda / n!$ times the scalar by which $\sum_w t^{\operatorname{cyc}(w)} w$ acts on $S^\lambda$. By @lem:dlgn-product this element is a product of the $t + J_i$. We find the scalar one box at a time, by restriction from $S_n$ to $S_{n - 1}$.

::: lemma lem:dlgn-contents (Transpositions and contents)
Let $\lambda \vdash n$ with $n \geq 1$, and let $T_n$ be the sum of all transpositions of $S_n$. It acts on $S^\lambda$ as the scalar $\sum_{(i, j) \in \lambda} c(i, j)$. If $S^\mu$ is a summand of the restriction of $S^\lambda$ to $S_{n - 1}$, then $J_n$ acts on it as the content of the box of $\lambda$ that is not in $\mu$.
:::

::: proof
*Step 1.* The element $T_n$ commutes with $S_n$. By @eq:dlgn-group-algebra $\operatorname{End}_{S_n}(S^\lambda) = K$, so $T_n$ acts as a scalar $c_\lambda$. To find it we take a tableau $T$ of shape $\lambda$ and its polytabloid $e_T = \sum_{q \in C_T} \operatorname{sgn}(q) \{q T\}$ (@def:ytab-polytabloid), where $C_T$ and $R_T$ are the column group and the row group. The coefficient of $\{T\}$ in $e_T$ is $1$. So $c_\lambda$ is the sum over the transpositions $\tau$ of the coefficient of $\{T\}$ in $\tau e_T = \sum_q \operatorname{sgn}(q) \{\tau q T\}$. We have $\{\tau q T\} = \{T\}$ exactly if $r = \tau q$ is in $R_T$. Since $R_T \cap C_T = 1$, there is at most one such $q$ for each $\tau$. Let $\tau = (a \ \ b)$.

- If $a$ and $b$ are in one row of $T$, then $q = 1$ works. The coefficient is $1$.
- If they are in one column, then $q = \tau$ works. The coefficient is $-1$.
- Otherwise there is no such $q$, and the coefficient is $0$. Suppose $\tau = q r^{-1}$. Here $r^{-1}$ keeps each number in its row and $q$ keeps each number in its column. Let $a$ be in row $i$ and $b$ in column $j$. Then $x = r^{-1}(a)$ is in row $i$, and it is in column $j$, since $q(x) = b$. So $x \neq a$ and $x \neq b$, and $\tau(x) = x$. The number $r^{-1}(x)$ is in row $i$, and in column $j$, since $q$ sends it to $x$. So $r^{-1}(x) = x = r^{-1}(a)$. This contradicts $x \neq a$.

So $c_\lambda$ is the number of pairs in one row minus the number of pairs in one column. The box $(i, j)$ has $j - 1$ boxes on its left and $i - 1$ boxes above it. Hence $c_\lambda = \sum ((j - 1) - (i - 1)) = \sum c(i, j)$.

*Step 2.* We have $J_n = T_n - T_{n - 1}$ in $K[S_n]$, with $T_0 = T_1 = 0$. By step 1 $T_n$ acts on $S^\mu \subseteq S^\lambda$ as $c_\lambda$, and $T_{n - 1}$ acts as $c_\mu$. By the branching rule $\mu$ is $\lambda$ without one box, and $c_\lambda - c_\mu$ is the content of this box. For $n = 1$ both are $0$.
:::

*Proof of @thm:dlgn-dimension.* Put $z = \sum_w t^{\operatorname{cyc}(w)} w \in K[S_n]$. It commutes with $S_n$, since conjugate permutations have the same number of cycles.

*Step 1: from the category to the group algebra.* With $\iota$ and $\pi$ as above, $\dim S_\lambda(X) = \operatorname{tr}(\pi \iota) = \operatorname{tr}(\iota \pi) = \operatorname{tr}(P(e_\lambda))$. Let $e_\lambda = \sum_w e(w) \, w$. By @prop:dlgn-cycles
$$ \dim S_\lambda(X) = \sum_w e(w) \, t^{\operatorname{cyc}(w)} . $$
Since $\operatorname{cyc}(w^{-1}) = \operatorname{cyc}(w)$, this sum is the coefficient of $1 \in S_n$ in the product $e_\lambda z$.

*Step 2: the coefficient of 1.* For $w \neq 1$ the multiplication by $w$ on $K[S_n]$ has no fixed basis element. So for each $a \in K[S_n]$ the trace of the multiplication by $a$ on $K[S_n]$ is $n!$ times the coefficient of 1. By @eq:dlgn-group-algebra $K[S_n]$ is the sum of $f^\mu$ copies of each $S^\mu$. The element $e_\lambda z$ acts as $0$ on $S^\mu$ for $\mu \neq \lambda$. Let $z$ act on $S^\lambda$ as the scalar $z_\lambda$. Then $e_\lambda z$ acts on $S^\lambda$ as $z_\lambda E^\lambda_{11}$, with the trace $z_\lambda$. So
$$ \dim S_\lambda(X) = \frac{f^\lambda}{n!} \, z_\lambda = \frac{z_\lambda}{\prod_{(i, j) \in \lambda} h(i, j)} , $$
by the hook length formula (@thm:ytab-hook-length).

*Step 3: the scalar.* We show $z_\lambda = \prod_{(i, j) \in \lambda} (t + c(i, j))$ by induction on $n$. For $n = 0$ both sides are $1$. For $n > 0$ take a summand $S^\mu$ of the restriction of $S^\lambda$ to $S_{n - 1}$. By @lem:dlgn-product $z = z' (t + J_n)$, where $z'$ is the element $z$ for $S_{n - 1}$. By @lem:dlgn-contents $t + J_n$ acts on $S^\mu$ as $t + c$, with $c$ the content of the box that $\mu$ does not have. By induction $z'$ acts on $S^\mu$ as the product of the $t + c(i, j)$ over the boxes of $\mu$.

::: example ex:dlgn-three-factors (Three factors)
For $n = 3$ the shapes are $(3)$, $(2, 1)$ and $(1^3)$, with the contents $0, 1, 2$, then $0, 1, -1$, then $0, -1, -2$. The products of the hook lengths are $6$, $3$ and $6$. This gives

| $t$ | $\frac{1}{6} t(t + 1)(t + 2)$ | $\frac{1}{3} t(t + 1)(t - 1)$ | $\frac{1}{6} t(t - 1)(t - 2)$ |
|---|---|---|---|
| $2$ | $4$ | $2$ | $0$ |
| $-1$ | $0$ | $0$ | $-1$ |
| $\frac{1}{2}$ | $\frac{5}{16}$ | $-\frac{1}{8}$ | $\frac{1}{16}$ |

In each line the first number, twice the second and the third have the sum $t^3$, as @eq:dlgn-schur-decomposition demands. For $t = \frac{1}{2}$ this is $\frac{5}{16} - \frac{4}{16} + \frac{1}{16} = \frac{1}{8}$.
:::

## Which Schur functors give zero?

::: corollary cor:dlgn-rows (Schur functors of a vector space)
Let $K$ have characteristic 0. Then $S_\lambda(K^d) \neq 0$ exactly if $\lambda$ has at most $d$ rows.
:::

::: proof
The dimension of the space $S_\lambda(K^d)$ is a natural number, and $K$ has characteristic 0. So the space is $0$ exactly if @eq:dlgn-dimension gives $0$ for $t = d$, that is, if some box has the content $-d$. The first box in row $d + 1$ has this content. If $\lambda$ has at most $d$ rows, then $j - i \geq 1 - d$ for each box.
:::

For a super space the dimension is not enough. Let $V$ have $p$ even and $q$ odd basis vectors. We say that $V$ has *dimension $p|q$*. For $p|q = 1|1$ we have $t = 0$, and @eq:dlgn-dimension gives $0$ for each $\lambda \neq \varnothing$. But $V \otimes V \neq 0$. The answer is known, and we state it without proof: $S_\lambda(V) \neq 0$ exactly if $\lambda$ does not contain the box $(p + 1, q + 1)$ [@berelleregev1987], see also [@deligne2002, Corollary 1.9]. So the shape of $\lambda$ lies in the union of $p$ rows and $q$ columns, as in @fig:dlgn-hook-shape. For $q = 0$ this is @cor:dlgn-rows, and for $p|q = 0|1$ it is @ex:dlgn-odd-line.

::: figure fig:dlgn-hook-shape {fig=f14-dlgn-hook-shape width=0.85}
The rule for $p|q = 2|1$. The shaded region has two infinite rows and one infinite column. The diagram $(5, 3, 1, 1)$ on the left fits in it, so its Schur functor does not kill a super space of dimension $2|1$. The diagram $(4, 2, 2)$ on the right contains the marked box $(3, 2)$, and its Schur functor kills the space.
:::

::: check chk:dlgn-schur
1. Compute $\dim S_\lambda(X)$ for $\lambda = (2, 2)$. For which $t$ is it $0$?
2. How does $J_3$ act on the basis $e_{12|3}, e_{13|2}$ of $S^{(2, 1)}$? Find its eigenvalues with @lem:dlgn-contents first.
3. Which Schur functors with $\lvert \lambda \rvert \leq 4$ kill a super space of dimension $1|1$?
:::
