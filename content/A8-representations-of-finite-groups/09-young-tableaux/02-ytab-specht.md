---
title: Polytabloids and Specht modules
---

The tabloids of shape $\lambda$ span $M^\lambda$. A signed sum of tabloids over the column group of a tableau gives a vector that changes sign under the column group. These vectors span the module that we want.

## Polytabloids

For a tableau $t$, put
$$ \kappa_t = \sum_{q \in C_t} \varepsilon(q)\, q , $$
an element of the group algebra $\mathbb{C}[S_n]$. It acts on every representation of $S_n$.

::: definition def:ytab-polytabloid (Polytabloid)
Let $t$ be a Young tableau of shape $\lambda$. The **polytabloid** of $t$ is the vector
$$ e_t = \kappa_t\{t\} = \sum_{q \in C_t} \varepsilon(q)\, \{qt\} $$
of $M^\lambda$.
:::

::: lean def:ytab-polytabloid
:::

The tabloids $\{qt\}$ in this sum are distinct. Indeed, $\{qt\} = \{q't\}$ means $q^{-1}q' \in R_t$, and $q^{-1}q' \in C_t$, so $q = q'$ since $R_t \cap C_t = 1$. So $e_t \ne 0$, and the coefficient of $\{t\}$ in $e_t$ is $1$. @fig:ytab-polytabloid shows the case $t = 12|3$. Its columns are $\{1, 3\}$ and $\{2\}$, so $C_t = \{1, (1\ 3)\}$ and
$$ e_{12|3} = \{12|3\} - \{23|1\} , $$
where $\{ab|c\}$ is the tabloid with the rows $\{a, b\}$ and $\{c\}$.

::: figure fig:ytab-polytabloid {fig=a8-ytab-polytabloid width=0.95}
The tableau $t = 12|3$ of shape $(2, 1)$, its column group $C_t = \{1, (1\ 3)\}$, and its polytabloid $e_t$ as a signed sum of two tabloids. The transposition $(1\ 3)$ swaps the numbers of the first column and gives the tabloid with the sign $-1$.
:::

::: lemma lem:ytab-polytabloid-action (The action on polytabloids) {lean="none: the proof is long and is left to a later pass"}
Let $t$ be a Young tableau and $\sigma \in S_n$.

1. $\sigma e_t = e_{\sigma t}$.
2. If $q \in C_t$, then $\kappa_t q = \varepsilon(q)\kappa_t$ and $e_{qt} = \varepsilon(q)e_t$.
:::

::: proof
1. By the first fact of @sec:ytab-opening, $q \mapsto \sigma q\sigma^{-1}$ is a bijection from $C_t$ onto $C_{\sigma t}$, and $\varepsilon(\sigma q\sigma^{-1}) = \varepsilon(q)$. So $\sigma\kappa_t\sigma^{-1} = \kappa_{\sigma t}$, and $\sigma e_t = \sigma\kappa_t\sigma^{-1}\{\sigma t\} = \kappa_{\sigma t}\{\sigma t\} = e_{\sigma t}$.
2. As $p$ runs over $C_t$, so does $pq$, and $\varepsilon(p) = \varepsilon(pq)\varepsilon(q)$. So $\kappa_t q = \sum_p \varepsilon(p)\,pq = \varepsilon(q)\kappa_t$. In the same way, with $qp$ in place of $pq$, $q\kappa_t = \varepsilon(q)\kappa_t$. By part 1, $e_{qt} = q\kappa_t\{t\} = \varepsilon(q)\kappa_t\{t\} = \varepsilon(q)e_t$.
:::

## Specht modules

::: definition def:ytab-specht (Specht module)
The **Specht module** $S^\lambda$ is the subspace of $M^\lambda$ spanned by the polytabloids $e_t$ of all Young tableaux $t$ of shape $\lambda$.
:::

::: lean def:ytab-specht
:::

By part 1 of @lem:ytab-polytabloid-action, $S^\lambda$ is a submodule of $M^\lambda$. Since $S_n$ is transitive on the tableaux of shape $\lambda$, any one polytabloid generates it: $S^\lambda$ is spanned by the $\sigma e_t = e_{\sigma t}$ for a fixed $t$. So $S^\lambda$ is a cyclic module. Each $e_t$ has integer coordinates in the basis of tabloids.

Three shapes are familiar.

- For $\lambda = (n)$ the column group is $1$, so $e_t = \{t\}$, and $S^{(n)} = M^{(n)}$ is the trivial module.
- For $\lambda = (1^n)$ a tabloid is a tableau, and $C_t = S_n$. For every $\sigma$, $\sigma \in C_t$, so $\sigma e_t = e_{\sigma t} = \varepsilon(\sigma)e_t$ by @lem:ytab-polytabloid-action. So $S^{(1^n)}$ is the line of $e_t$, with the sign character.
- For $\lambda = (n - 1, 1)$, identify the tabloid with $k$ in the second row with the basis vector $v_k$ of $\mathbb{C}^n$. If $t$ has the first column $a, b$, then $C_t = \{1, (a\ b)\}$ and $e_t = v_b - v_a$. These vectors span the vectors with coordinate sum $0$, so $S^{(n - 1, 1)}$ is the standard representation of @prop:rgal-sign-standard.

In these three cases, the character of $S^\lambda$ is $\chi^\lambda$ by @prop:symr-conjugate. For $(2, 2)$, the module of @exr:symr-column-sums is $S^{(2, 2)}$, and its character is $\chi^{(2, 2)}$. The next section proves that this happens for every $\lambda$.

::: check chk:ytab-specht
1. Write $e_t$ for $t = 13|2$ as a signed sum of tabloids.
2. How many tabloids occur in $e_t$ for a tableau $t$ of shape $(3, 2)$? For shape $(2, 2, 1)$?
3. Show that $e_{12|3} + e_{23|1} + e_{31|2} = 0$.
:::
