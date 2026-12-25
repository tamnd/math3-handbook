---
title: The root space decomposition
---

From here to the end of the chapter, $H$ is a fixed maximal toral subalgebra of the semisimple algebra $L$. All roots are roots with respect to this $H$.

## Roots

::: definition def:rtsp-root (Roots)
A **root of the Lie algebra** $L$ with respect to $H$ is a nonzero weight of the adjoint module with respect to $H$. So $\alpha \in H^*$ is a root exactly when $\alpha \neq 0$ and $L_\alpha \neq 0$. The set of all roots is $\Phi$.
:::

::: lean def:rtsp-root
:::

::: definition def:rtsp-root-space (Root spaces)
For $\alpha \in \Phi$ the weight space $L_\alpha = \{x \in L : [h, x] = \alpha(h)x \text{ for all } h \in H\}$ is the **root space** of $\alpha$. Its nonzero elements are root vectors for $\alpha$.
:::

::: lean def:rtsp-root-space
:::

The function $0$ is a weight of the adjoint module, but it is not a root. Its weight space has another role: it is $H$.

::: proposition prop:rtsp-decomposition (The decomposition)
Let $H$ be a maximal toral subalgebra of the semisimple Lie algebra $L$ over $\mathbb{C}$, and let $\Phi$ be the set of roots. Then $\Phi$ is finite, and
$$ L = H \oplus \bigoplus_{\alpha \in \Phi} L_\alpha . $$ {#eq:rtsp-decomposition}
This is the **root space decomposition** of $L$. The summands satisfy:

1. $[H, H] = 0$, and $[h, x] = \alpha(h)x$ for $h \in H$ and $x \in L_\alpha$;
2. $[L_\alpha, L_\beta] \subseteq L_{\alpha + \beta}$ for $\alpha, \beta \in \Phi$. So this bracket lies in $H$ when $\beta = -\alpha$, and it is $0$ when $\alpha + \beta$ is neither a root nor $0$;
3. $\kappa(H, L_\alpha) = 0$, and $\kappa(L_\alpha, L_\beta) = 0$ when $\alpha + \beta \neq 0$.
:::

::: proof
By @prop:rtsp-weight-decomposition, $L$ is the direct sum of finitely many weight spaces of the adjoint module. The nonzero weights are the roots, and $L_0 = C_L(H) = H$ by @thm:rtsp-centralizer. Part 1 is @prop:rtsp-toral-abelian and the definition of $L_\alpha$. Part 2 is @prop:rtsp-additive with $L_0 = H$, where $L_{\alpha + \beta} = 0$ when $\alpha + \beta$ is not a weight. Part 3 is @prop:rtsp-orthogonality.
:::

::: lean prop:rtsp-decomposition
:::

::: example ex:rtsp-sln-roots (The roots of $\mathfrak{sl}_n$)
Let $n \geq 2$, and let $H$ be the space of diagonal matrices of trace $0$ in $\mathfrak{sl}_n$. It is toral, since by @eq:lalg-matrix-units each $\operatorname{ad} h$ is diagonal in the basis of the $E_{ij}$ with $i \neq j$ and a basis of $H$. A matrix that commutes with all of $H$ is diagonal, so $H$ is maximal. The roots are
$$ \Phi = \{\varepsilon_i - \varepsilon_j : 1 \leq i, j \leq n,\ i \neq j\}, \qquad L_{\varepsilon_i - \varepsilon_j} = \mathbb{C}E_{ij} . $$
These functions are different on $H$. For $n = 2$ there are two. For $n \geq 3$ we can choose the entries of $h$ with $h_1 + \dots + h_n = 0$ such that all the differences $h_i - h_j$ are different. The count is $n^2 - 1 = (n - 1) + n(n - 1)$.
:::

## The Killing form in blocks

Choose a basis of $L$ from a basis of $H$ and bases of the root spaces, with $\alpha$ next to $-\alpha$. By part 3 of the proposition, the matrix of $\kappa$ has blocks along the diagonal: one block for $H$, and one for each pair $\pm\alpha$. In the block of the pair, the entries for $L_\alpha$ with itself are $0$. @fig:rtsp-orthogonality shows $\mathfrak{sl}_3$, where $\kappa(x, y) = 6\operatorname{tr}(xy)$. On the basis $E_{11} - E_{22}$, $E_{22} - E_{33}$ of $H$ the block is
$$ \begin{bmatrix} 12 & -6 \\ -6 & 12 \end{bmatrix} . $$ {#eq:rtsp-sl3-gram}

::: figure fig:rtsp-orthogonality {fig=a9-rtsp-orthogonality width=0.65}
The matrix of $\kappa = 6\operatorname{tr}(xy)$ on $\mathfrak{sl}_3$ in the basis of two diagonal matrices and the six $E_{ij}$, ordered in opposite pairs. All entries outside the four blocks of size $2$ are $0$.
:::

On $H$ the roots give the Killing form directly.

::: proposition prop:rtsp-form-sum (The Killing form on $H$)
For $h, h' \in H$,
$$ \kappa(h, h') = \sum_{\alpha \in \Phi} \dim(L_\alpha)\,\alpha(h)\alpha(h') . $$ {#eq:rtsp-form-sum}
:::

::: proof
The operator $\operatorname{ad} h \operatorname{ad} h'$ is $0$ on $H$ and multiplies $L_\alpha$ by $\alpha(h)\alpha(h')$. Its trace is the sum on the right.
:::

::: lean prop:rtsp-form-sum
:::

::: example ex:rtsp-form-sum (A check in $\mathfrak{sl}_3$)
Let $h = E_{11} - E_{22} = \operatorname{diag}(1, -1, 0)$. The six roots have the values $\pm2$, $\pm1$, $\pm1$ at $h$. The sum of the squares is $8 + 2 + 2 = 12$, which is the first entry of @eq:rtsp-sl3-gram. For $h' = \operatorname{diag}(0, 1, -1)$ the roots $\varepsilon_1 - \varepsilon_2$, $\varepsilon_2 - \varepsilon_3$, $\varepsilon_1 - \varepsilon_3$ have the values $-1, 2, 1$. So $\kappa(h, h') = 2(2 \cdot (-1) + (-1) \cdot 2 + 1 \cdot 1) = -6$.
:::

## What the decomposition does not say yet

In $\mathfrak{sl}_3$ every root space is a line, and $[L_\alpha, L_\beta]$ is all of $L_{\alpha + \beta}$ when this is a root space. The proposition gives neither fact. It does not exclude that $2\alpha$ is a root together with $\alpha$. For these facts we need one more tool, a copy of $\mathfrak{sl}_2$ for each root.

::: check chk:rtsp-decomposition
1. Let $\alpha$ be a root, and let $x \in L_\alpha$. What is $\kappa(x, x)$? Can $\kappa$ be $0$ on all of $L_\alpha \oplus L_{-\alpha}$?
2. Write $x = E_{12} + 2E_{21} + \operatorname{diag}(1, 1, -2)$ in $\mathfrak{sl}_3$ as a sum along the root space decomposition, and compute $\kappa(x, x)$ from it.
3. $L$ has dimension $14$, and $H$ has dimension $2$. What is the sum of the dimensions of the root spaces? Why must the number of roots be even?
:::
