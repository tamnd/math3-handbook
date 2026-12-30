---
title: Regular elements
---

In a semiprime left Goldie ring, regular elements are easy to recognize: $\ell(c) = 0$ is enough. Moreover, every essential left ideal contains one. These two facts are the core of Goldie's theorem.

## One side is enough

::: proposition prop:gold-left-regular (Left regular elements) {lean="none: Mathlib has no essential submodules"}
Let $R$ be a semiprime left Goldie ring, and let $c \in R$ with $\ell(c) = 0$. Then $Rc \subseteq_e R$ and $r(c) = 0$. So $c$ is regular.
:::

::: proof
The map $f \colon R \to R$, $f(x) = xc$, is a homomorphism of left modules, and it is injective because $\ell(c) = 0$. Since $\operatorname{u.dim} R < \infty$, its image $Rc$ is essential by @prop:gold-dimension-rules[2]. Now let $cy = 0$ with $y \in R$. Then $(xc)y = 0$ for all $x$, so $Rc \subseteq \ell(y)$, and $\ell(y)$ is essential. Thus $y \in \operatorname{Sing}(R)$, and $\operatorname{Sing}(R) = 0$ by @prop:gold-singular[3]. So $y = 0$.
:::

The proof uses the finite dimension to get $Rc \subseteq_e R$, and it uses semiprime and the chain condition to get $\operatorname{Sing}(R) = 0$.

## Regular elements in essential left ideals

::: theorem thm:gold-regular-element (Regular elements in essential left ideals) {lean="none: Mathlib has no uniform dimension"}
Let $R \neq 0$ be a semiprime left Goldie ring, and let $E$ be an essential left ideal of $R$. Then $E$ contains a regular element.
:::

The proof has four steps.

1. A nonzero left ideal is not nil, by @lem:prsr-utumi, so it contains some $a \neq 0$ with $\ell(a) = \ell(a^2)$.
2. Choose such elements $a_1, a_2, \ldots$, each one in $E$ and in the left annihilators of the ones before.
3. The sum of the $R a_j$ is direct, so there are at most $\operatorname{u.dim} R$ of them.
4. When the choice stops, $c = a_1 + \cdots + a_m$ has $\ell(c) = 0$, and @prop:gold-left-regular finishes.

@fig:gold-regular draws the left ideals of Step 2.

::: proof
Step 1. Let $L \neq 0$ be a left ideal. The ring $R$ is semiprime, and it has the chain condition on the $\ell(a)$, since it is left Goldie. So $L$ is not nil by @lem:prsr-utumi[2], and there is $b \in L$ that is not nilpotent. The chain $\ell(b) \subseteq \ell(b^2) \subseteq \cdots$ stops, so there is $k \geq 1$ with $\ell(b^j) = \ell(b^k)$ for all $j \geq k$, and in particular $\ell(b^k) = \ell(b^{2k})$. Put $a = b^k$. Then $a \in L$, $a \neq 0$ and $\ell(a) = \ell(a^2)$. Such an element satisfies
$$ R a \cap \ell(a) = 0 . $$ {#eq:gold-ra-meets}
Indeed, if $ra \in \ell(a)$, then $r a^2 = 0$, so $r \in \ell(a^2) = \ell(a)$ and $ra = 0$.

Step 2. Since $R \neq 0$ and $E \subseteq_e R$, we have $E \neq 0$. By Step 1 choose $a_1 \in E$ with $a_1 \neq 0$ and $\ell(a_1) = \ell(a_1^2)$. When $a_1, \ldots, a_j$ are chosen, put
$$ K_j = E \cap \ell(a_1) \cap \cdots \cap \ell(a_j) . $$
This is a left ideal. If $K_j \neq 0$, Step 1 gives $a_{j+1} \in K_j$ with $a_{j+1} \neq 0$ and $\ell(a_{j+1}) = \ell(a_{j+1}^2)$. If $K_j = 0$, we stop. Since $a_i \in \ell(a_h)$ for $h < i$, we have
$$ a_i a_h = 0 \quad \text{for } h < i . $$ {#eq:gold-later-kills}

Step 3. We show that $R a_1 + \cdots + R a_j$ is direct. Let $r_1 a_1 + \cdots + r_j a_j = 0$, and suppose that some $r_i a_i \neq 0$. Let $h$ be the least such index. Multiply on the right by $a_h$. The terms with $i < h$ are $0$, and the terms with $i > h$ vanish by @eq:gold-later-kills. So $r_h a_h a_h = 0$, that is, $r_h a_h \in R a_h \cap \ell(a_h)$, which is $0$ by @eq:gold-ra-meets. This contradicts the choice of $h$. So the sum is direct, with $j$ nonzero terms. By @thm:gold-uniform-dimension[3], $j \leq \operatorname{u.dim} R$. So the choice stops at some $m \leq \operatorname{u.dim} R$, with $K_m = 0$. It makes at most $m$ choices.

Step 4. Put $c = a_1 + \cdots + a_m \in E$, and let $sc = 0$. Then $s a_1 + \cdots + s a_m = 0$ with $s a_i \in R a_i$. The sum is direct, so $s a_i = 0$ for each $i$, and $s \in \ell(a_1) \cap \cdots \cap \ell(a_m)$. Thus $\ell(c) \cap E \subseteq K_m = 0$. Since $E$ is essential, $\ell(c) = 0$. By @prop:gold-left-regular, $c$ is regular.
:::

::: figure fig:gold-regular {fig=a18-gold-regular width=0.85}
The choices in the proof of @thm:gold-regular-element for $m = 3$. Each $a_{j+1}$ lies in $K_j = E \cap \ell(a_1) \cap \cdots \cap \ell(a_j)$ but not in $K_{j+1}$, by @eq:gold-ra-meets. The process stops at $K_3 = 0$, and $c = a_1 + a_2 + a_3$.
:::

The ring must be semiprime. In $\mathbb{Z}/4$, which is left Noetherian but not semiprime, the left ideal $\{0, 2\}$ is essential, but $2$ is not regular. Conversely, if $\operatorname{u.dim} R < \infty$, a left ideal that is not essential never contains a regular element $c$, since $Rc$ is essential by @prop:gold-dimension-rules[2]. Without finite dimension this fails. In $k\langle a, b \rangle$ the regular element $a$ lies in $Ra$, which is not essential, since $Ra \cap Rb = 0$ for $R = k\langle a, b \rangle$.

## An example in the integer matrices

::: example ex:gold-regular-m2z (A regular element in an essential left ideal)
Let $R = M_2(\mathbb{Z})$, and let $E = L_W$ for a subgroup $W$ of $\mathbb{Z}^2$ of rank $2$, which is essential by @ex:gold-left-ideals-m2z. By A6, @thm:pidm-hermite, $W$ has a basis $(p, q), (0, t)$ with $p, t > 0$. Run the proof with
$$ a_1 = \begin{bmatrix} p & q \\ 0 & 0 \end{bmatrix} , \qquad a_2 = \begin{bmatrix} 0 & 0 \\ 0 & t \end{bmatrix} . $$
Then $a_1^2 = p a_1$, and $X a_1 = 0$ exactly when the first column of $X$ is $0$. So $\ell(a_1) = \ell(a_1^2)$, and $K_1$ is the set of the matrices with first column $0$ and rows in $W$. That is $L_{W'}$ with $W' = \mathbb{Z}(0, t)$, and $a_2 \in K_1$. In the same way $a_2^2 = t a_2$, and $\ell(a_2)$ is the set of the matrices with second column $0$. So $K_2 = 0$, and the process stops at $m = 2 = \operatorname{u.dim} R$.

The element $c = a_1 + a_2$ has rows $(p, q)$ and $(0, t)$. It lies in $L_W$, and $\det c = pt \neq 0$, so $c$ is regular. For example, $W = \mathbb{Z}(2, 1) + \mathbb{Z}(0, 3)$ gives $c$ with $\det c = 6$. The program of the chapter, in `examples/A18/goldie`, checks this for 200 random subgroups $W$.
:::

::: check chk:gold-regular

1. Let $W$ be generated by $(2, 2)$ and $(1, 3)$. Find a regular element in $L_W$.
2. In $\mathbb{Z}/4$, the left ideal $\{0, 2\}$ is essential. Which hypothesis of @thm:gold-regular-element fails?
3. In the proof of @prop:gold-left-regular, which hypothesis gives $r(c) = 0$?
:::
