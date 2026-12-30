---
title: Annihilators and the singular ideal
---

Goldie's two conditions on a ring are a finite uniform dimension and a chain condition on left annihilators. Under the chain condition, a left ideal $\ell(a)$ is essential only when $a$ is nilpotent.

## Left Goldie rings

A left ideal of the form $\ell(X)$, with $X \subseteq R$, is a **left annihilator**, and $r(X)$ is a right annihilator. If $X \subseteq Y$, then $\ell(Y) \subseteq \ell(X)$ and $r(Y) \subseteq r(X)$. Each $x \in X$ satisfies $\ell(X) x = 0$, so $X \subseteq r(\ell(X))$. In the same way $X \subseteq \ell(r(X))$.

::: definition def:gold-goldie (Left Goldie ring) {lean="none: Mathlib has no uniform dimension"}
A ring $R$ is **left Goldie** when it satisfies the two conditions below.

1. $\operatorname{u.dim} R < \infty$, for $R$ as a left module over itself.
2. Every chain $\ell(X_1) \subseteq \ell(X_2) \subseteq \cdots$ of left annihilators stops.

The ring $R$ is right Goldie when the opposite ring $R^{\mathrm{op}}$ (A6, @def:lmod-opposite-ring) is left Goldie, and a **Goldie ring** is left and right Goldie.
:::

Condition 2 is the ascending chain condition on left annihilators. By the argument of A4, @thm:noeth-equivalent, it says that every nonempty set of left annihilators has a maximal member. The left ideals of $R^{\mathrm{op}}$ are the right ideals of $R$, and its left annihilators are the right annihilators of $R$.

::: proposition prop:gold-goldie-rings (Where left Goldie rings come from) {lean="none: Mathlib has no uniform dimension"}
Let $R$ be a ring.

1. For every subset $X$ of $R$, $\ell(r(\ell(X))) = \ell(X)$.
2. If $R$ is a subring of a ring $S$, and $S$ has the ascending chain condition on left annihilators, then $R$ has it too.
3. A left Noetherian ring is left Goldie.
:::

::: proof
1. From $X \subseteq r(\ell(X))$ we get $\ell(r(\ell(X))) \subseteq \ell(X)$. The rule $Y \subseteq \ell(r(Y))$ for $Y = \ell(X)$ gives $\ell(X) \subseteq \ell(r(\ell(X)))$.
2. Write $\ell_R$ and $r_R$ for annihilators in $R$, and $\ell_S$ for left annihilators in $S$. Let $\ell_R(X_1) \subseteq \ell_R(X_2) \subseteq \cdots$ with $X_i \subseteq R$, and put $Y_i = r_R(\ell_R(X_i))$. Then $Y_1 \supseteq Y_2 \supseteq \cdots$, so $\ell_S(Y_1) \subseteq \ell_S(Y_2) \subseteq \cdots$ is a chain of left annihilators of $S$, and it stops. By part 1, $\ell_R(X_i) = \ell_R(Y_i) = R \cap \ell_S(Y_i)$. So the chain of the $\ell_R(X_i)$ stops too.
3. Let $R$ be left Noetherian. Left annihilators are left ideals, so their chains stop. Suppose that $L_1 \oplus L_2 \oplus \cdots$ is an infinite direct sum of nonzero left ideals. Since $L_{k+1} \neq 0$ and $L_{k+1} \cap (L_1 \oplus \cdots \oplus L_k) = 0$, the chain $L_1 \subset L_1 \oplus L_2 \subset \cdots$ never stops, a contradiction. So $\operatorname{u.dim} R < \infty$.
:::

So $M_2(\mathbb{Z})$, the Weyl algebra $A_1(k)$ and every left Artinian ring (A6, @thm:jrad-hopkins-levitzki) are left Goldie. The converse of part 3 is false.

::: example ex:gold-goldie-triangular (Left Goldie but not left Noetherian)
Let $R$ be the ring of the matrices with rows $(a, b)$ and $(0, c)$, where $a \in \mathbb{Z}$ and $b, c \in \mathbb{Q}$. By A6, @prop:flen-left-not-right, $R$ is not left Noetherian. But $R$ is left Goldie.

It is a subring of $M_2(\mathbb{Q})$, which is left Noetherian. So $R$ has the chain condition on left annihilators, by @prop:gold-goldie-rings[2] and [3]. For the dimension, let $L_1$ be the left ideal of the matrices with $b = c = 0$, and $L_2$ that of the matrices with $a = 0$. Then $R = L_1 \oplus L_2$. The matrix with rows $(x, y)$ and $(0, z)$ multiplies $a \in L_1$ to $xa$, and $(b, c) \in L_2$ to $(xb + yc, zc)$.

So $L_1$ is a copy of $\mathbb{Z}$, which is uniform. In $L_2$ the matrices with $c = 0$ form a left ideal $N$. Its left ideals are the subgroups of $\mathbb{Q}$, and two nonzero subgroups meet, since for nonzero $u, v \in \mathbb{Q}$ there are nonzero integers $m, n$ with $mu = nv$. So $N$ is uniform. If $(b, c) \in L_2$ and $c \neq 0$, then the matrix unit $E_{12}$ multiplies $(b, c)$ to $(c, 0)$, a nonzero element of $N$. So $N \subseteq_e L_2$, the module $L_2$ is uniform, and $\operatorname{u.dim} R = 2$.
:::

Put $\mathbb{Q}$ and $\mathbb{R}$ in place of $\mathbb{Z}$ and $\mathbb{Q}$. Then @exr:gold-triangular shows that the new ring is right Noetherian but not left Goldie.

## The singular ideal

For a ring $R$ let
$$ \operatorname{Sing}(R) = \{ a \in R : \ell(a) \subseteq_e R \} . $$ {#eq:gold-singular}
We call $\operatorname{Sing}(R)$ the **left singular ideal** of $R$. Part 1 below shows that it is an ideal.

::: proposition prop:gold-singular (The singular ideal) {lean="none: Mathlib has no essential submodules"}
Let $R$ be a ring.

1. $\operatorname{Sing}(R)$ is an ideal of $R$.
2. If every chain $\ell(a_1) \subseteq \ell(a_2) \subseteq \cdots$ with $a_i \in R$ stops, then every element of $\operatorname{Sing}(R)$ is nilpotent.
3. If $R$ is semiprime and has the chain condition of part 2, then $\operatorname{Sing}(R) = 0$.
:::

The chain condition of part 2 is the chain condition on the $\ell(a)$ of Chapter 3. It concerns left annihilators of single elements, so every left Goldie ring has it.

::: proof
1. We have $\ell(0) = R$, so $0 \in \operatorname{Sing}(R)$, and $\ell(-a) = \ell(a)$. Let $a, b \in \operatorname{Sing}(R)$ and $r \in R$. If $sa = 0$ and $sb = 0$, then $s(a + b) = 0$, so $\ell(a) \cap \ell(b) \subseteq \ell(a + b)$. The intersection is essential by @prop:gold-essential-rules[2], and a left ideal that contains an essential left ideal is essential. So $a + b \in \operatorname{Sing}(R)$. Next, $sa = 0$ gives $sar = 0$, so $\ell(a) \subseteq \ell(ar)$, and $ar \in \operatorname{Sing}(R)$. Last, $\ell(ra) = \{ s \in R : sr \in \ell(a) \}$, which is essential by @prop:gold-essential-rules[3]. So $ra \in \operatorname{Sing}(R)$.

2. Let $a \in \operatorname{Sing}(R)$. If $s a^j = 0$, then $s a^{j+1} = 0$, so $\ell(a) \subseteq \ell(a^2) \subseteq \cdots$. By the hypothesis there is $k \geq 1$ with $\ell(a^k) = \ell(a^{k+1})$. Suppose that $a^k \neq 0$. Then $R a^k$ is a nonzero left ideal, so it meets the essential left ideal $\ell(a)$ in a nonzero element $r a^k$. From $r a^k \in \ell(a)$ we get $r a^{k+1} = 0$, so $r \in \ell(a^{k+1}) = \ell(a^k)$ and $r a^k = 0$. This is a contradiction, so $a^k = 0$.

3. By parts 1 and 2, $\operatorname{Sing}(R)$ is a nil ideal. So it is a nil left ideal and a nil right ideal, and @lem:prsr-utumi[2] makes it $0$.
:::

Part 3 needs Utumi's lemma. A semiprime ring has no nonzero nilpotent ideal (@prop:prsr-semiprime), but a nil ideal need not be nilpotent (@ex:prsr-nil-not-nilpotent).

::: example ex:gold-singular-z16 (A singular ideal that is not zero)
Let $R = \mathbb{Z}/16$ and $a = 2$. Then $\ell(a^k)$ is the set of the residues $x$ with $16 \mid 2^k x$. @fig:gold-singular shows the chain $\ell(2) \subset \ell(4) \subset \ell(8) \subset \ell(16) = R$. It stops at $k = 4$, where $a^4 = 0$, as in the proof of part 2. Every nonzero subgroup of $\mathbb{Z}/16$ contains $8$, so $R$ is uniform, and a left ideal is essential exactly when it is not $0$. Thus $\operatorname{Sing}(R) = \{ x : \ell(x) \neq 0 \} = 2\mathbb{Z}/16$, the set of the nilpotent elements. The ring $R$ is not semiprime, since $8^2 = 0$.

In $M_2(\mathbb{Z})$, which is prime and left Noetherian, part 3 gives $\operatorname{Sing} = 0$. Directly: if $A \neq 0$ and $\det A = 0$, then $\ell(A) = L_W$ for the group $W$ of the rows $v$ with $vA = 0$. This group has rank $1$, so $\ell(A)$ is not essential by @ex:gold-left-ideals-m2z.
:::

::: figure fig:gold-singular {fig=a18-gold-singular width=0.9}
The chain of the left annihilators $\ell(2^k)$ in $\mathbb{Z}/16$. Row $k$ marks the residues $x$ with $2^k x = 0$. The rows grow until $\ell(16) = R$, and $2$ lies in $\operatorname{Sing}(\mathbb{Z}/16)$.
:::

::: check chk:gold-annihilators

1. Find $\operatorname{Sing}(\mathbb{Z}/12)$.
2. Let $A \in M_2(\mathbb{Z})$ have rows $(1, 1)$ and $(0, 0)$. Find $\ell(A)$. Is it essential?
3. Why does a commutative domain satisfy condition 2 of @def:gold-goldie?
:::
