---
title: Weights and weight spaces
---

A diagonal matrix has eigenvalues. A space of diagonal matrices has linear functions in their place.

## Simultaneous eigenspaces

::: definition def:rtsp-weight (Weights)
Let $H$ be a toral subalgebra of a semisimple Lie algebra $L$ over $\mathbb{C}$, let $V$ be an $L$-module of finite dimension, and let $\mu \in H^*$. We put
$$ V_\mu = \{v \in V : h v = \mu(h)v \ \text{ for all } h \in H\} . $$
The function $\mu$ is a **weight of the module** $V$ with respect to $H$ when $V_\mu \neq 0$.
:::

::: lean def:rtsp-weight
:::

::: definition def:rtsp-weight-space (Weight spaces)
If $\mu$ is a weight of $V$ with respect to $H$, then $V_\mu$ is the **weight space** of $\mu$. The number $\dim V_\mu$ is the multiplicity of the weight $\mu$.
:::

::: lean def:rtsp-weight-space
:::

So a weight records the eigenvalues of all $h \in H$ on one common eigenvector. For $L = \mathfrak{sl}_2$ and $H = \mathbb{C}h$, a function $\mu$ is known from the number $\mu(h)$, and $V_\mu$ is the eigenspace of $h$ for this number. This is the weight space of @def:sltw-weight.

::: proposition prop:rtsp-weight-decomposition (Decomposition into weight spaces) {lean="none: needs toral subalgebras, which Mathlib does not have"}
Let $H$ be a toral subalgebra of $L$, and let $V$ be an $L$-module of finite dimension.

1. $V$ has only finitely many weights, and $V$ is the direct sum of its weight spaces.
2. If $W \subseteq V$ is a subspace with $hW \subseteq W$ for all $h \in H$, then $W$ is the direct sum of the spaces $W \cap V_\mu$.
:::

::: proof
1. Let $h_1, \dots, h_r$ be a basis of $H$. Each $h_i$ is a semisimple element of $L$, so it acts on $V$ by a diagonalizable operator (@thm:ssla-preserve-jordan). These operators commute, since $H$ is abelian (@prop:rtsp-toral-abelian). By @lem:rtsp-common-basis, $V$ has a basis $v_1, \dots, v_d$ with $h_iv_j = \mu_j(h_i)v_j$ for some numbers, which define functions $\mu_j \in H^*$. By linearity $hv_j = \mu_j(h)v_j$ for all $h \in H$. So $v_j \in V_{\mu_j}$, and $V$ is the sum of the spaces $V_{\mu_1}, \dots, V_{\mu_d}$.

Now let $v = \sum_j c_jv_j$ lie in $V_\mu$ for some $\mu \in H^*$. Comparing coefficients in $hv = \mu(h)v$ gives $c_j(\mu_j(h) - \mu(h)) = 0$ for all $h$. So $c_j = 0$ when $\mu_j \neq \mu$. This shows that $V_\mu$ is the span of the $v_j$ with $\mu_j = \mu$. So the weights are the different ones among $\mu_1, \dots, \mu_d$, and the sum of their weight spaces is direct.

2. The restrictions of the operators of $h_1, \dots, h_r$ to $W$ commute and are diagonalizable (@lem:inv-restriction-diagonalizable). So $W$ has a basis of common eigenvectors, and each of them lies in some $W \cap V_\mu$. These spaces lie in different spaces $V_\mu$, so their sum is direct.
:::

::: example ex:rtsp-weights-tensor (The weights of $\mathbb{C}^3 \otimes \mathbb{C}^3$)
Let $L = \mathfrak{sl}_3$ with the diagonal matrices $H$. On $\mathbb{C}^3$ the vector $e_i$ has the weight $\varepsilon_i$. On the tensor product, $h(v \otimes w) = hv \otimes w + v \otimes hw$, so
$$ h(e_i \otimes e_j) = (h_i + h_j)\, e_i \otimes e_j . $$
The nine vectors $e_i \otimes e_j$ are common eigenvectors. The weights are $2\varepsilon_i$ with multiplicity $1$ and $\varepsilon_i + \varepsilon_j$ for $i < j$ with multiplicity $2$, and $3 + 3 \cdot 2 = 9$ (@fig:rtsp-weight-spaces). These six functions are different on $H$: for example, $h = \operatorname{diag}(4, 1, -5)$ gives $8, 2, -10, 5, -1, -4$. The weight space of $\varepsilon_1 + \varepsilon_2$ is the span of $e_1 \otimes e_2$ and $e_2 \otimes e_1$. Since $\varepsilon_1 + \varepsilon_2 + \varepsilon_3 = 0$ on $H$, this weight is also $-\varepsilon_3$.
:::

::: figure fig:rtsp-weight-spaces {fig=a9-rtsp-weight-spaces width=0.85}
The six weight spaces of $\mathbb{C}^3 \otimes \mathbb{C}^3$ as columns. A column of height $1$ stands over each $2\varepsilon_i$, and one of height $2$ stands over each $\varepsilon_i + \varepsilon_j$. Each box is one vector $e_i \otimes e_j$, written $ij$.
:::

## The adjoint module

The algebra $L$ is itself an $L$-module, with $x$ acting by $\operatorname{ad} x$. For $\alpha \in H^*$ its weight spaces are
$$ L_\alpha = \{x \in L : [h, x] = \alpha(h)x \ \text{ for all } h \in H\}, $$ {#eq:rtsp-l-alpha}
and we use the symbol $L_\alpha$ also when this space is $0$. The space $L_0$ consists of the elements that commute with all of $H$. For $\mathfrak{sl}_3$ the weights are $0$ and the six functions of Section 6.1.

Elements of $L_\alpha$ move the weight spaces of every module by $\alpha$. For $\mathfrak{sl}_2$ this is @prop:sltw-raise-lower: $e$ raises the weight by $2$, and $f$ lowers it by $2$.

::: proposition prop:rtsp-additive (Weights add)
Let $H$ be a toral subalgebra of $L$, let $\alpha, \beta, \mu \in H^*$, and let $V$ be an $L$-module of finite dimension. Then
$$ L_\alpha V_\mu \subseteq V_{\mu + \alpha}, \qquad [L_\alpha, L_\beta] \subseteq L_{\alpha + \beta} . $$
If $\alpha \neq 0$ and $x \in L_\alpha$, then $x$ acts on $V$ as a nilpotent operator, and $\operatorname{ad} x$ is nilpotent.
:::

::: proof
Let $x \in L_\alpha$, $v \in V_\mu$ and $h \in H$. Then $h(xv) = [h, x]v + x(hv) = \alpha(h)xv + \mu(h)xv = (\mu + \alpha)(h)\,xv$. So $xv \in V_{\mu + \alpha}$. The second inclusion is the first one for the adjoint module.

Let $\alpha \neq 0$. By induction $x^kV_\mu \subseteq V_{\mu + k\alpha}$. The functions $\mu, \mu + \alpha, \mu + 2\alpha, \dots$ are all different, and $V$ has finitely many weights. So $x^kV_\mu = 0$ for large $k$. One $k$ works for all weights $\mu$, and $V$ is the sum of its weight spaces. So $x^k = 0$ on $V$.
:::

::: lean prop:rtsp-additive
:::

@fig:rtsp-additivity shows the first inclusion for $\alpha = \varepsilon_1 - \varepsilon_2$ on $\mathbb{C}^3 \otimes \mathbb{C}^3$. The space $L_\alpha$ is the line of $E_{12}$, and $E_{12}$ maps $e_2 \otimes e_2$ to $e_1 \otimes e_2 + e_2 \otimes e_1$, of weight $2\varepsilon_2 + \alpha = \varepsilon_1 + \varepsilon_2$.

::: figure fig:rtsp-additivity {fig=a9-rtsp-additivity width=0.7}
The six weights of $\mathbb{C}^3 \otimes \mathbb{C}^3$ in the plane. The three arrows show the moves of $L_\alpha$ with $\alpha = \varepsilon_1 - \varepsilon_2$. A weight without an outgoing arrow has a weight space that $L_\alpha$ maps to $0$.
:::

## Computing the weight spaces

For a Lie algebra of matrices and a space $H$ of diagonal matrices, the weights of the adjoint module need no eigenvalue computation. A matrix $x = \sum x_{ij}E_{ij}$ is the sum of its parts of the single weights $\varepsilon_i - \varepsilon_j$, restricted to $H$. Two places can have the same weight on $H$. Then they belong to the same part.

::: algorithm alg:rtsp-weights (Weight spaces of the adjoint module)
Input: a basis of a Lie algebra $L \subseteq \mathfrak{gl}_n$, and a basis $a_1, \dots, a_r$ of a space $H \subseteq L$ of diagonal matrices. Output: the weights of $H$ on $L$, each with a basis of its weight space.

1. For each place $(i, j)$ let $w_{ij}$ be the list of the numbers $(a_k)_{ii} - (a_k)_{jj}$ for $k = 1, \dots, r$.
2. Split each basis element $x$ into parts: the part for $w$ has the entries of $x$ at the places with $w_{ij} = w$, and $0$ elsewhere.
3. For each $w$ collect the nonzero parts. Keep a part when it is linearly independent of the parts kept before.
4. Return the lists $w$ with the kept parts.
:::

The list $w$ holds the values of a weight on the basis of $H$. The space $H$ acts on $\mathfrak{gl}_n$ by commuting diagonalizable operators that map $L$ into $L$. Their restrictions to $L$ are diagonalizable (@lem:inv-restriction-diagonalizable), so $L$ has a basis of common eigenvectors (@lem:rtsp-common-basis), and the parts lie in $L$. The parts for $w$ span $L_w$, since each element of $L_w$ is a combination of basis elements and equals its own part for $w$. In Go the diagonal matrices are given as lists `diag`, and the function `position` computes $w_{ij}$.

```go file=examples/A9/roots/roots.go region=weights
spaces := map[string]*Space{}
for _, x := range l.Basis {
    parts := map[string]algebras.Matrix{}
    for i := range x {
        for j := range x[i] {
            if x[i][j].Sign() != 0 {
                w := position(diag, i, j) // the numbers a_k[i] - a_k[j]
                if parts[w.key()] == nil {
                    parts[w.key()] = algebras.Zero(len(x), len(x))
                }
                parts[w.key()][i][j].Set(x[i][j])
                if spaces[w.key()] == nil {
                    spaces[w.key()] = &Space{Weight: w}
                }
            }
        }
    }
    for k, part := range parts {
        spaces[k].add(part) // keeps part when it is independent
    }
}
return spaces
```

::: example ex:rtsp-so3-weights (Parts in $\mathfrak{so}_3$)
Let $L$ be the algebra of the symmetric form $B$ with $B(e_1, e_2) = 1$, $B(e_3, e_3) = 1$ and the other values $0$. We meet it again in Section 6.9 as a copy of $\mathfrak{so}_3$. It has the basis $E_{11} - E_{22}$, $E_{13} - E_{32}$, $E_{23} - E_{31}$. Let $H$ be the line of $a = E_{11} - E_{22}$, so $a_{11} = 1$, $a_{22} = -1$, $a_{33} = 0$. The places $(1, 3)$ and $(3, 2)$ both have $w = 1$. So $E_{13} - E_{32}$ is one part of weight $1$. In the same way $E_{23} - E_{31}$ has the weight $-1$. The dimensions are $1 + 1 + 1 = 3$.
:::

## The Killing form pairs opposite weights

Which weight spaces does the Killing form see together? Only a weight and its negative.

::: proposition prop:rtsp-orthogonality (Orthogonal weight spaces)
Let $H$ be a toral subalgebra of $L$ with the weight spaces $L_\alpha$ of the adjoint module, and let $\alpha, \beta \in H^*$.

1. If $\alpha + \beta \neq 0$, then $\kappa(L_\alpha, L_\beta) = 0$.
2. The Killing form pairs $L_\alpha$ and $L_{-\alpha}$ without degeneracy: for each $x \neq 0$ in $L_\alpha$ there is $y \in L_{-\alpha}$ with $\kappa(x, y) \neq 0$. So $\dim L_\alpha = \dim L_{-\alpha}$.
3. The restriction of $\kappa$ to $L_0$ is nondegenerate.
:::

::: proof
1. Choose $h \in H$ with $(\alpha + \beta)(h) \neq 0$. Let $x \in L_\alpha$ and $y \in L_\beta$. The form is invariant (@prop:kill-invariant), so
$$ \alpha(h)\kappa(x, y) = \kappa([h, x], y) = -\kappa([x, h], y) = -\kappa(x, [h, y]) = -\beta(h)\kappa(x, y) . $$
So $(\alpha + \beta)(h)\,\kappa(x, y) = 0$, and $\kappa(x, y) = 0$.

2. Let $x \in L_\alpha$ with $\kappa(x, y) = 0$ for all $y \in L_{-\alpha}$. By part 1, $\kappa(x, L_\beta) = 0$ for all $\beta \neq -\alpha$. Since $L$ is the sum of its weight spaces, $\kappa(x, L) = 0$. The Killing form of a semisimple algebra is nondegenerate (@thm:kill-cartan-semisimple), so $x = 0$. This shows that $x \mapsto \kappa(x, \,\cdot\,)$ is an injective map $L_\alpha \to (L_{-\alpha})^*$, and $\dim L_\alpha \leq \dim L_{-\alpha}$. The same argument for $-\alpha$ gives the other inequality.

3. This is part 2 for $\alpha = 0$.
:::

::: lean prop:rtsp-orthogonality
:::

::: check chk:rtsp-weights
1. Find the weights of the diagonal matrices of $\mathfrak{sl}_3$ on $\operatorname{Sym}^2(\mathbb{C}^3)$, with their multiplicities.
2. Let $H = 0$. What are the weights of an $L$-module $V \neq 0$, and what is $L_0$?
3. Let $H$ be the line of $z = \operatorname{diag}(1, 1, -2)$ in $\mathfrak{sl}_3$. Find the weights of the adjoint module by their values at $z$, with their multiplicities.
:::
