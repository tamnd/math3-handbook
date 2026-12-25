---
title: The Poincaré-Birkhoff-Witt theorem
---

## The statement

Let $(x_i)_{i \in I}$ be a basis of $L$, and choose a total order on the index set $I$. Every vector space has a basis, and every set has a total order, so this is possible for each Lie algebra, also in infinite dimension. An ordered monomial is a product
$$ x_{i_1}x_{i_2} \cdots x_{i_p} \qquad \text{with } i_1 \le i_2 \le \dots \le i_p , \quad p \ge 0 , $$ {#eq:pbw-ordered}
of basis elements in $U(L)$, where $x_i$ stands for $\iota(x_i)$. For $p = 0$ it is $1$.

::: theorem thm:pbw-theorem (Poincaré-Birkhoff-Witt) {lean="none: Mathlib has no Poincaré Birkhoff Witt theorem in v4.36.0"}
Let $L$ be a Lie algebra over a field $k$, of any dimension.

1. The homomorphism $\varphi \colon S(L) \to \operatorname{gr} U(L)$ of @prop:pbw-surjection is an isomorphism.
2. For every basis $(x_i)_{i \in I}$ of $L$ and every total order on $I$, the ordered monomials form a basis of $U(L)$. Those with $p \le m$ form a basis of $U_m(L)$.
:::

This is the **Poincaré-Birkhoff-Witt theorem**, or PBW theorem. We know from @prop:pbw-surjection that the ordered monomials span. To see that they are independent, we let them act on the polynomial algebra.

## A module on the polynomials

Let $z_i$ be the image of $x_i$ in $S = S(L)$. Then $S$ is the polynomial algebra in the variables $z_i$, $i \in I$. (For a finite basis this is the second part of @thm:talg-polynomials, and the same proof works for every $I$.) For a sequence $M = (i_1, \dots, i_p)$ with $i_1 \le \dots \le i_p$ let $z_M = z_{i_1} \cdots z_{i_p}$ and $|M| = p$. The $z_M$ form a basis of $S$. We write $i \le M$ when $i \le i_1$, and also when $M$ is empty. Let $S_p$ be the span of the $z_M$ with $|M| \le p$.

::: lemma lem:pbw-module-on-s (The action on polynomials) {lean="none: a step in the proof of the PBW theorem, which Mathlib does not have"}
There is an $L$-module structure on $S$ with
$$ x_i \cdot z_M = z_iz_M \quad \text{if } i \le M , \qquad x_i \cdot z_M - z_iz_M \in S_p \quad \text{for all } i \text{ and } |M| = p . $$ {#eq:pbw-action}
:::

::: proof
We show by induction on $p$ that there is exactly one bilinear map $L \times S_p \to S_{p+1}$, $(x, s) \mapsto x \cdot s$, such that

1. $(A_p)$: $x_i \cdot z_M = z_iz_M$ for $i \le M$ and $|M| \le p$;
2. $(B_p)$: $x_i \cdot z_M - z_iz_M \in S_q$ for all $i$ and all $M$ with $|M| = q \le p$;
3. $(C_p)$: $x_i \cdot (x_j \cdot z_N) = x_j \cdot (x_i \cdot z_N) + [x_i, x_j] \cdot z_N$ for all $i, j$ and $|N| \le p - 1$.

By $(B_p)$ the terms in $(C_p)$ are defined. The restriction of the map for $p$ to $S_{p-1}$ satisfies the conditions for $p - 1$, so by uniqueness it is the map for $p - 1$. So the maps fit together to one map $L \times S \to S$. By $(C_p)$ for all $p$ it is a module structure, and $(A_p)$ and $(B_p)$ give @eq:pbw-action.

*Start.* For $p = 0$ the condition $(A_0)$ says $x_i \cdot 1 = z_i$. This defines the map, and the other conditions hold.

*Definition.* Let $p \ge 1$ and suppose that the map for $p - 1$ exists and is unique. We must define $x_i \cdot z_M$ for $|M| = p$. If $i \le M$, then $(A_p)$ leaves only $z_iz_M$. Otherwise write $M = (j, N)$, where $j$ is the first index. Then $j \le N$, $j < i$ and $|N| = p - 1$. By $(A_{p-1})$, $z_M = x_j \cdot z_N$. By $(B_{p-1})$, $x_i \cdot z_N = z_iz_N + w$ with $w \in S_{p-1}$. Condition $(C_p)$ asks for
$$ x_i \cdot z_M = x_i \cdot (x_j \cdot z_N) = x_j \cdot (z_iz_N) + x_j \cdot w + [x_i, x_j] \cdot z_N . $$
Here $z_iz_N$ is the monomial of the indices $i$ and $N$ in increasing order, and $j$ is at most each of them. So $(A_p)$ gives $x_j \cdot (z_iz_N) = z_jz_iz_N = z_iz_M$. So the only choice is
$$ x_i \cdot z_M = z_iz_M + x_j \cdot w + [x_i, x_j] \cdot z_N . $$ {#eq:pbw-define}
The last two terms are known from the map for $p - 1$, and they lie in $S_p$. We extend by linearity. Then $(A_p)$ and $(B_p)$ hold, and uniqueness is shown. It remains to check $(C_p)$ for $|N| = p - 1$, since for shorter $N$ it is $(C_{p-1})$.

*Condition $(C_p)$, the easy cases.* If $i = j$, both sides agree, since $[x_i, x_i] = 0$. If $(C_p)$ holds for $(i, j)$, it holds for $(j, i)$, since $[x_j, x_i] = -[x_i, x_j]$. So let $i > j$. If $j \le N$, put $M = (j, N)$. Then $x_i \cdot (x_j \cdot z_N) = x_i \cdot z_M$ is given by @eq:pbw-define. And
$$ x_j \cdot (x_i \cdot z_N) = x_j \cdot (z_iz_N) + x_j \cdot w = z_iz_M + x_j \cdot w . $$
The difference is $[x_i, x_j] \cdot z_N$, as $(C_p)$ says. So $(C_p)$ holds whenever at least one of the two indices is $\le N$.

*The case with the Jacobi identity.* Now neither $i \le N$ nor $j \le N$. Then $N$ is not empty. Write $N = (l, Q)$ with $l \le Q$, so $l < i$, $l < j$ and $|Q| = p - 2$. We leave out the dots and read $xys$ as $x \cdot (y \cdot s)$. By $(A_{p-1})$ and $(C_{p-1})$,
$$ x_jz_N = x_jx_lz_Q = x_lx_jz_Q + [x_j, x_l]z_Q . $$ {#eq:pbw-first-swap}
We apply $x_i$. In the first term, $x_jz_Q = z_jz_Q + w'$ with $w' \in S_{p-2}$. The monomial $z_jz_Q$ has degree $p - 1$, and $l$ is at most each of its indices. So $(C_p)$ for the pair $(i, l)$ holds on $z_jz_Q$ by the easy cases. On $w'$ it holds by $(C_{p-1})$. In the second term of @eq:pbw-first-swap we use $(C_{p-1})$ on $z_Q$. The result is
$$ x_ix_jz_N = x_lx_ix_jz_Q + [x_i, x_l]x_jz_Q + [x_j, x_l]x_iz_Q + [x_i, [x_j, x_l]]z_Q . $$
The same holds with $i$ and $j$ exchanged. Subtract the two equations. The two middle terms are exchanged with each other, so they cancel, and
$$ (x_ix_j - x_jx_i)z_N = x_l(x_ix_j - x_jx_i)z_Q + [x_i, [x_j, x_l]]z_Q - [x_j, [x_i, x_l]]z_Q . $$
By $(C_{p-1})$ the first term on the right is $x_l[x_i, x_j]z_Q$. Again by $(C_{p-1})$ this is $[x_i, x_j]x_lz_Q + [x_l, [x_i, x_j]]z_Q$, and $x_lz_Q = z_N$. So
$$ (x_ix_j - x_jx_i)z_N = [x_i, x_j]z_N + \bigl([x_l, [x_i, x_j]] + [x_i, [x_j, x_l]] + [x_j, [x_l, x_i]]\bigr)z_Q . $$
By the Jacobi identity the sum in the large brackets is $0$. This is $(C_p)$.
:::

The Jacobi identity enters at one place, where three letters stand in the wrong order. @ex:pbw-no-jacobi showed that it cannot be left out.

## The proof of the theorem

::: proof (Proof of @thm:pbw-theorem)
We prove part 2 first. By @prop:pbw-surjection the classes of the ordered monomials of length $p$ span $\operatorname{gr}_p U(L)$, since the $z_M$ with $|M| = p$ span $S^p(L)$. By induction on $m$ the ordered monomials of length at most $m$ span $U_m(L)$.

By @prop:pbw-modules the module $S$ of the lemma is a left $U(L)$-module. Let $M = (i_1, \dots, i_p)$ with $i_1 \le \dots \le i_p$, and let $x_M = x_{i_1} \cdots x_{i_p}$. The first rule of @eq:pbw-action, used $p$ times from the right, gives
$$ x_M \cdot 1 = x_{i_1} \cdots x_{i_{p-1}} \cdot z_{i_p} = \dots = z_{i_1} \cdots z_{i_p} = z_M . $$ {#eq:pbw-on-one}
The $z_M$ are linearly independent in $S$. So the $x_M$ are linearly independent in $U(L)$.

For part 1 we must show that $\varphi$ is injective on each $S^p(L)$. Let $\varphi(\sum_M c_Mz_M) = 0$ with $|M| = p$ for all $M$. This says that $\sum_M c_Mx_M$ lies in $U_{p-1}(L)$. So it is a combination of shorter ordered monomials. By part 2 all $c_M$ are $0$.
:::

::: definition def:pbw-basis (PBW basis)
A **PBW basis** of $U(L)$ is the basis of the ordered monomials @eq:pbw-ordered for a basis of $L$ with a total order.
:::

::: lean def:pbw-basis
:::

## First consequences

::: corollary cor:pbw-injective ($L$ lies in $U(L)$) {lean="none: Mathlib does not prove that a Lie algebra embeds in its enveloping algebra over a field"}
1. The map $\iota \colon L \to U(L)$ is injective. So every Lie algebra over a field is isomorphic to a subalgebra of an associative algebra with the bracket $ab - ba$.
2. If $M$ is a subalgebra of $L$, then $U(M) \to U(L)$ is injective, and $U(L)$ is a free left $U(M)$-module.
:::

::: proof
1. The $x_i = \iota(x_i)$ are ordered monomials of length $1$, so they are linearly independent.
2. Choose a basis of $M$, extend it to a basis of $L$, and let the basis elements of $M$ come first. Then each ordered monomial of $L$ is $x_Ax_B$ in exactly one way, with an ordered monomial $x_A$ of $M$ and an ordered monomial $x_B$ in the other basis elements. So $U(M) \to U(L)$ sends a basis to independent elements, and the $x_B$ are a basis of $U(L)$ over $U(M)$.
:::

From now on we write $x$ for $\iota(x)$ and regard $L$ as a subspace of $U(L)$. For $\dim L = n$ the bound of @ex:pbw-upper-bound is an equality:
$$ \dim U_p(L) = \binom{n+p}{p} . $$ {#eq:pbw-dimension}

::: corollary cor:pbw-domain (No zero divisors) {lean="none: needs the PBW theorem, which Mathlib does not have"}
The algebra $U(L)$ has no zero divisors, and the degree of a product is the sum of the degrees.
:::

::: proof
By the theorem $\operatorname{gr} U(L) \cong S(L)$ is a polynomial algebra over a field. Two polynomials involve only finitely many variables, and a polynomial ring in finitely many variables over a field has no zero divisors. Now use @lem:pbw-leading.
:::

The proof of @thm:pbw-theorem used the field $k$ only to choose a basis of $L$. So the theorem holds for a Lie algebra over a commutative ring $R$ if $L$ is a free $R$-module.

@fig:pbw-staircase shows the basis for $\mathfrak{sl}_2$ as points of a lattice.

::: figure fig:pbw-staircase {fig=a9-pbw-staircase width=0.95}
The PBW basis of $U(\mathfrak{sl}_2)$ up to degree $3$. The monomial $f^ah^be^c$ is the point $(a, b, c)$, drawn in the layers $b = 0, 1, 2, 3$. The layers have $10$, $6$, $3$ and $1$ points, so there are $20 = \binom{6}{3}$.
:::

The number $N(d, p)$ of ordered monomials in $d$ letters of length at most $p$ satisfies $N(d, p) = N(d - 1, p) + N(d, p - 1)$: either the last letter is not used, or it is used and we take it away once.

::: algorithm alg:pbw-count (Counting ordered monomials)
Input: $d = \dim L$ and a bound $m$. Output: $\dim U_p(L)$ for $p = 0, \dots, m$.

1. Put $n_p = 1$ for all $p$, the numbers for no letter.
2. For each of the $d$ letters, replace $n_p$ by $n_p + n_{p-1}$ for $p = 1, 2, \dots, m$ in this order.
3. Return $n_0, \dots, n_m$.
:::

```go file=examples/A9/pbw/pbw.go region=count
n := make([]*big.Int, top+1) // with no letter there is only the monomial 1
for k := range n {
    n[k] = big.NewInt(1)
}
for range d { // one more letter: use it no time, or once more
    for k := 1; k <= top; k++ {
        n[k].Add(n[k], n[k-1])
    }
}
return n
```

For $d = 3$ and $m = 5$ the program returns $1, 4, 10, 20, 35, 56$.

::: check chk:pbw-theorem
1. Let $L$ be as in @ex:pbw-affine. Which of $1, x, y, xy, yx, x^2, y^2$ can you leave out to get a basis of $U_2(L)$?
2. Let $x, y \in L$ be linearly independent. Show that $xy \neq 0$ in $U(L)$. When are $xy$ and $yx$ linearly independent?
3. Where does the proof of @lem:pbw-module-on-s use $[x, x] = 0$?
:::
