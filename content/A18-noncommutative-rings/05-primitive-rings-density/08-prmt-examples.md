---
title: More examples
---

Weyl algebras, the free algebra on two letters, the ring of all endomorphisms of a space of countable dimension, and a ring built from a shift are left primitive.

## Weyl algebras

::: example ex:prmt-weyl (The Weyl algebras in characteristic zero)
Let $k$ be a field of characteristic $0$, and let $A_n = A_n(k)$ act on $V = k[x_1, \dots, x_n]$. The action is faithful by @prop:weya-operators. The module is simple. Let $f \neq 0$, and let $d_1$ be the degree of $f$ in $x_1$. Then $\partial_1^{d_1} f$ is a nonzero polynomial in $x_2, \dots, x_n$, since $d_1! \neq 0$. Repeat with $x_2, \dots, x_n$: some monomial in the $\partial_i$ sends $f$ to a nonzero constant $c$. Products by $g c^{-1}$ then give every $g \in V$.

The division ring of $V$ is $k$. Let $\varphi \in \operatorname{End}_{A_n}(V)$. Then $\partial_i \varphi(1) = \varphi(\partial_i 1) = 0$ for all $i$, so $\varphi(1)$ is a constant $c$. Each $f \in V$ is the product of the element $f$ of $A_n$ with $1$, so $\varphi(f) = f \varphi(1) = cf$.
:::

So $A_n(k)$ is left primitive with $D = k$, and $\dim_k V$ is infinite and countable. By @thm:prmt-density, for polynomials $f_1, \dots, f_m$ that are linearly independent over $k$ and any $g_1, \dots, g_m$, some $a \in A_n$ has $a f_i = g_i$ for all $i$. For $n = 1$ and $k = \mathbb{Q}$ this answers the question of @sec:prmt-opening in full. By @eq:prmt-chain, $A_n(k)$ is not left Artinian, in agreement with @prop:weya-not-artinian.

## The free algebra on two letters

Let $k$ be any field, and let $V$ be a $k$-space with basis $e_1, e_2, e_3, \dots$. We define two linear maps of $V$ on the basis:
$$ x e_1 = 0 , \qquad x e_i = e_{i-1} \ (i \geq 2) , \qquad y e_i = e_{i^2 + 1} \ (i \geq 1) . $$ {#eq:prmt-free-operators}
By the universal property of the [[free-algebra|free algebra]] (A6, @def:talg-free-algebra, @thm:talg-universal), these maps make $V$ a left module over $k\langle x, y \rangle$. A word in $x$ and $y$ acts from the right end, so $xy$ applies $y$ first.

::: proposition prop:prmt-free-algebra (The free algebra is left primitive) {lean="none: Mathlib has FreeAlgebra but no primitive rings"}
For every field $k$, the module $V$ of @eq:prmt-free-operators is a faithful simple left $k\langle x, y \rangle$-module. So $k\langle x, y \rangle$ is left primitive.
:::

We have not found these two operators in a source. The proof has two parts. First, words move every nonzero vector to a nonzero multiple of $e_1$, and $e_1$ to every $e_m$. Second, on $e_i$ for large $i$ each word acts by a polynomial in $i$, and different words give different polynomials.

::: proof
Simple. Let $U \neq 0$ be a submodule and $v = \sum_{i \leq n} a_i e_i \in U$ with $a_n \neq 0$. The word $x^{n-1}$ kills $e_i$ for $i < n$ and sends $e_n$ to $e_1$. So $x^{n-1} v = a_n e_1$, and $e_1 \in U$. Let $t_0 = 1$ and $t_{j+1} = t_j^2 + 1$, so that $y^j e_1 = e_{t_j}$, and $t_0 < t_1 < t_2 < \dots$. For $m \geq 1$ choose $j$ with $t_j \geq m$. Then $x^{t_j - m} y^j e_1 = e_m$. So $U$ contains every $e_m$, and $U = V$.

Faithful. Let $s(i) = i - 1$ and $q(i) = i^2 + 1$, as polynomials in $\mathbb{Z}[i]$. For a word $w = z_1 z_2 \cdots z_l$ with letters $z_j$, let $p_w = p_{z_1} \circ \dots \circ p_{z_l}$, where $p_x = s$ and $p_y = q$, and $p_w(i) = i$ for the empty word. Let $i > l$. The map $q$ raises an index and $s$ lowers it by $1$, so before each $x$ the index is at least $i - (l - 1) \geq 2$. So no $x$ meets $e_1$, and $w e_i = e_{p_w(i)}$. Each $p_w$ is monic, of degree $2^b$, where $b$ is the number of letters $y$ in $w$.

We claim that distinct words $u \neq w$ have $p_u \neq p_w$. Suppose not, and take a pair with $p_u = p_w$ and the least total length. Neither word is empty: a word $x^j$ with $j \geq 1$ gives $i - j$, and a word with a $y$ gives degree at least $2$. If both start with $x$, say $u = x u'$ and $w = x w'$, then $p_{u'} - 1 = p_{w'} - 1$. If both start with $y$, then $p_{u'}^2 + 1 = p_{w'}^2 + 1$, so $(p_{u'} - p_{w'})(p_{u'} + p_{w'}) = 0$. Here $p_{u'} + p_{w'} \neq 0$, since both are monic, so $p_{u'} = p_{w'}$. In both cases $(u', w')$ is a shorter pair, a contradiction.

So, after we exchange $u$ and $w$ if necessary, let $u = x u'$ and $w = y w'$, with $A = p_{u'}$ and $B = p_{w'}$. Then $A - 1 = B^2 + 1$. If $u'$ has no letter $y$, then $A$ has degree $1$, while $B^2 + 2$ has degree at least $2$. Otherwise $u' = x^j y u''$ with $j \geq 0$, and $A = C^2 + 1 - j$ with $C = p_{u''}$. Then $(C - B)(C + B) = j + 1$. The factor $C + B$ has degree at least $1$, since $C$ and $B$ are monic, and $C - B \neq 0$, since $j + 1 \neq 0$. So the left side has degree at least $1$, and the right side is a nonzero constant, a contradiction.

Now let $f = \sum_w c_w w$ be a nonzero element, a finite sum over distinct words with $c_w \neq 0$, and let $L$ be the largest length of these words. The polynomials $p_w$ are pairwise distinct, so their pairwise differences have finitely many roots. Choose $i > L$ outside these roots. Then $f e_i = \sum_w c_w e_{p_w(i)}$ is a sum over distinct basis vectors with nonzero coefficients, so $f e_i \neq 0$.
:::

The tests of `examples/A18/density` check the claim for the $511$ words of length at most $8$. For the words of length at most $6$ the index $i = 8$ already separates all of them. The ring $k\langle x, y \rangle$ is not simple, since the words of length at least $1$ span a proper ideal. So it is left primitive and not simple.

## Endomorphisms of a space of countable dimension

::: example ex:prmt-end-countable (All endomorphisms of a countable space)
Let $V$ be a $k$-space with basis $e_1, e_2, \dots$, and $R = \operatorname{End}_k(V)$. For $v = \sum_{i \leq n} a_i e_i$ with $a_n \neq 0$ and any $w \in V$, the map $T$ with $T e_n = a_n^{-1} w$ and $T e_i = 0$ for $i \neq n$ has $Tv = w$ and rank at most $1$. So $V$ is a simple $R$-module, and it is faithful.

Let $\varphi \in \operatorname{End}_R(V)$ and $v \neq 0$. The map $T$ above with $w = v$ has $Tv = v$ and image $kv$, so $\varphi(v) = \varphi(Tv) = T\varphi(v) \in kv$. So $\varphi(v) = \lambda_v v$ for each $v \neq 0$. For independent $v, w$ the equality $\lambda_{v+w}(v + w) = \lambda_v v + \lambda_w w$ gives $\lambda_v = \lambda_w$, and for $w = cv$ linearity gives $\lambda_w = \lambda_v$. So $\varphi$ is a scalar, and $D = k$.

The maps of finite rank form an ideal $F$ of $R$, since $\operatorname{rank}(ST)$ and $\operatorname{rank}(TS)$ are at most $\operatorname{rank} T$. It is not $0$, and it is not $R$, since the identity has infinite rank. So $R$ is left primitive and not simple. By @eq:prmt-chain it is not left Artinian.
:::

## The bilateral shift

::: example ex:prmt-shift (The algebra of the bilateral shift)
Let $V$ be a $k$-space with basis $(e_n)_{n \in \mathbb{Z}}$, and let $S e_n = e_{n+1}$. Let $F$ be the ideal of maps of finite rank in $\operatorname{End}_k(V)$, and let
$$ R = F + k[S, S^{-1}] , $$
where $k[S, S^{-1}]$ is the span of the powers $S^j$, $j \in \mathbb{Z}$. Since $F$ is an ideal of $\operatorname{End}_k(V)$, the set $R$ is a subring. The rank one maps of @ex:prmt-end-countable lie in $F$, so $V$ is a simple $R$-module, it is faithful, and the argument there gives $D = k$. So $R$ is left primitive.

A nonzero $g(S) = \sum_{j=a}^{b} c_j S^j$ with $c_a \neq 0$ sends $e_n$ to a vector whose lowest index is $n + a$. These images are independent, so $g(S)$ has infinite rank. So $F \cap k[S, S^{-1}] = 0$, and
$$ R / F \cong k[S, S^{-1}] \cong k[t, t^{-1}] . $$
This quotient is a commutative domain and not a field, since $1 + t$ is not a unit. By @prop:prmt-basic it is not left primitive. So a quotient of a left primitive ring by a nonzero ideal need not be left primitive.
:::

::: check chk:prmt-examples

1. For the operators @eq:prmt-free-operators, compute $x^2 y e_2$, and find a word that sends $e_1$ to $e_4$.
2. Find $p_w$ for $w = yx$, and check that $w e_3 = e_{p_w(3)}$.
3. In @ex:prmt-shift, show that $S - 1 \notin F$, and find an ideal $P \neq F$ of $R$ that contains $F$.
:::
