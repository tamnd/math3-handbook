---
title: Straightening a string
---

Let $V$ be a vector space over $K$ with the basis $e_1, \dots, e_n$, and let $e^1, \dots, e^n$ be the [[dual-basis|dual basis]] of $V^*$. We look at the element
$$ u = \sum_i e_i \otimes e^i \in V \otimes V^* . $$ {#eq:rgpv-element}
It seems to need a basis. Take $V = K^2$ and the new basis $e'_1 = e_1$, $e'_2 = e_1 + e_2$. Its dual basis is $e'^1 = e^1 - e^2$, $e'^2 = e^2$, and
$$ e'_1 \otimes e'^1 + e'_2 \otimes e'^2 = e_1 \otimes e^1 - e_1 \otimes e^2 + e_1 \otimes e^2 + e_2 \otimes e^2 = u . $$
This is no accident. Under the isomorphism $V \otimes V^* \cong \operatorname{Hom}(V, V)$, $w \otimes f \mapsto (v \mapsto f(v) w)$, of @thm:tp-hom the element $u$ becomes the map
$$ v \mapsto \sum_i e^i(v) \, e_i = v . $$ {#eq:rgpv-expansion}
So $u$ is the identity of $V$, written as a tensor, and no basis enters.

## The expansion as a picture

There are two linear maps that need no basis,
$$ \operatorname{coev} \colon K \to V \otimes V^* , \quad 1 \mapsto u , \qquad\qquad \operatorname{ev} \colon V^* \otimes V \to K , \quad f \otimes v \mapsto f(v) . $$
Start with $v$, put $u$ on its left, and contract the last two factors:
$$ v \mapsto \sum_i e_i \otimes e^i \otimes v \mapsto \sum_i e_i \, e^i(v) = v . $$
In a picture $\operatorname{coev}$ is an arc with two lower ends, and $\operatorname{ev}$ is an arc with two upper ends. The composite is the bent strand on the left of @fig:rgpv-zigzag, and @eq:rgpv-expansion says that it equals the straight one. On the right of the figure $f \mapsto \sum_i f(e_i) \, e^i = f$ is the expansion of a functional.

::: example ex:rgpv-matrices (The zigzag with matrices)
Let $V = K^2$. Order the bases as $e_1 \otimes e^1, e_1 \otimes e^2, e_2 \otimes e^1, e_2 \otimes e^2$ and as $e^1 \otimes e_1, e^1 \otimes e_2, e^2 \otimes e_1, e^2 \otimes e_2$. Then
$$ \operatorname{coev} = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 1 \end{pmatrix} , \qquad \operatorname{ev} = \begin{pmatrix} 1 & 0 & 0 & 1 \end{pmatrix} . $$
The map $1_V \otimes \operatorname{ev}$ has the size $2 \times 8$, and $\operatorname{coev} \otimes 1_V$ has the size $8 \times 2$. With the Kronecker product,
$$ (1_V \otimes \operatorname{ev}) (\operatorname{coev} \otimes 1_V) = \begin{pmatrix} 1 & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 1 & 0 & 0 & 1 \end{pmatrix} \begin{pmatrix} 1 & 0 & 0 & 0 & 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 & 0 & 0 & 0 & 1 \end{pmatrix}^{\mathsf T} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} . $$
:::

## What fails

For $V = K[x]$ the sum in @eq:rgpv-element would be infinite, and it is not an element of $V \otimes V^*$. No other choice helps. If $u = \sum_{i=1}^n w_i \otimes f_i$ is any element and $\varepsilon \colon V^* \otimes V \to K$ any linear map, then the composite sends $v$ to $\sum_i \varepsilon(f_i \otimes v) \, w_i$. Its image has dimension at most $n$, so it is not the identity.

So the two maps select the spaces of finite dimension, and they do it without the word "basis". The definition makes sense for an object of each monoidal category. Which objects does it select there?

::: check chk:rgpv-opening
1. Let $e'_1 = 2 e_1$ and $e'_2 = e_2$ in $\mathbb{Q}^2$. Find the dual basis and check that $\sum_i e'_i \otimes e'^i = u$.
2. Which matrix does $u$ become under $V \otimes V^* \cong \operatorname{Hom}(V, V)$? Which one belongs to $e_1 \otimes e^2$?
3. What is the number $\sum_i e^i(e_i)$?
:::
