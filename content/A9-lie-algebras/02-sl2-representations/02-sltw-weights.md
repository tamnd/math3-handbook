---
title: Weights and primitive vectors
---

## Eigenvalues of h

Let $V$ be a module over $\mathfrak{sl}_2$. As in Chapter 1, we write $xv$ for the action of $x \in \mathfrak{sl}_2$ on $v \in V$. A word such as $ef$ then means the composite operator $v \mapsto e(fv)$, and $f^k$ means $f$ applied $k$ times.

::: definition def:sltw-weight (Weights of a module over $\mathfrak{sl}_2$)
Let $V$ be a module over $\mathfrak{sl}_2$ and let $\lambda \in \mathbb{C}$. Put
$$ V_\lambda = \{ v \in V : hv = \lambda v \} . $$
If $V_\lambda \ne 0$, then $\lambda$ is a [weight]{.idx} of $V$, and $V_\lambda$ is its weight space.
:::

::: lean def:sltw-weight
:::

So a weight is an [[eigenvalue|eigenvalue]] of $h$, and a weight space is an eigenspace. We use the word weight because Chapter 6 replaces $h$ by a whole subalgebra of commuting elements, and there a weight is a linear function on it.

::: proposition prop:sltw-raise-lower (Raising and lowering)
Let $V$ be a module over $\mathfrak{sl}_2$ and $\lambda \in \mathbb{C}$. Then $eV_\lambda \subseteq V_{\lambda + 2}$ and $fV_\lambda \subseteq V_{\lambda - 2}$.
:::

::: proof
Let $hv = \lambda v$. By the module rule $h(ev) - e(hv) = [h, e]v = 2ev$, so $h(ev) = \lambda ev + 2ev = (\lambda + 2)ev$. In the same way $h(fv) = f(hv) + [h, f]v = (\lambda - 2)fv$.
:::

::: lean prop:sltw-raise-lower
:::

Only the brackets are used, so the proposition holds for modules of any dimension, over any field. The vector $ev$ may be $0$. The proposition does not say that $\lambda + 2$ is a weight.

## Vectors that e kills

::: definition def:sltw-primitive (Primitive vector)
A **primitive vector** of weight $\lambda$ in a module $V$ over $\mathfrak{sl}_2$ is a nonzero $v \in V$ with $hv = \lambda v$ and $ev = 0$.
:::

::: lean def:sltw-primitive
:::

In the module of polynomials of degree $m$, the monomial $x^m$ is a primitive vector of weight $m$. Many books say highest weight vector or maximal vector.

::: proposition prop:sltw-primitive-exists (Primitive vectors exist)
Every nonzero module $V$ of finite dimension over $\mathfrak{sl}_2(\mathbb{C})$ contains a primitive vector.
:::

::: proof
Since $\mathbb{C}$ is algebraically closed, $h$ has an eigenvector $v$, with $hv = \lambda v$. By @prop:sltw-raise-lower the vectors $v, ev, e^2v, \dots$ lie in $V_\lambda, V_{\lambda+2}, V_{\lambda+4}, \dots$. The numbers $\lambda + 2j$ are different from each other. Eigenvectors for different eigenvalues are linearly independent, so at most $\dim V$ of the vectors $e^jv$ are not $0$. Let $j$ be the largest index with $e^jv \ne 0$. Then $e^jv$ is a primitive vector of weight $\lambda + 2j$.
:::

::: lean prop:sltw-primitive-exists
:::

::: example ex:sltw-primitive-adjoint (Primitive vectors in two modules)
In the [[adjoint-representation|adjoint module]] of $\mathfrak{sl}_2$ the weights are $2, 0, -2$, with the weight vectors $e, h, f$. Since $[e, e] = 0$, $[e, h] = -2e$ and $[e, f] = h$, the kernel of $\operatorname{ad} e$ is $\mathbb{C}e$. So $e$ is the only primitive vector up to a scalar, and its weight is $2$.

In $\mathbb{C}^2 \otimes \mathbb{C}^2$ write $x, y$ for the basis of each factor, as in @eq:sltw-on-xy. The action $e(v \otimes w) = ev \otimes w + v \otimes ew$ gives $e(x \otimes x) = 0$ and $e(x \otimes y - y \otimes x) = x \otimes x - x \otimes x = 0$. So $x \otimes x$ is primitive of weight $2$, and $x \otimes y - y \otimes x$ is primitive of weight $1 - 1 = 0$.
:::

## Moving e past f

::: lemma lem:sltw-commutation (Commutation rules) {lean="none: this library has only the action on a primitive vector, not the rules for the operators"}
In the algebra of linear operators on a module $V$ over $\mathfrak{sl}_2$, for every integer $k \ge 1$,
$$ [h, f^k] = -2k f^k, \qquad [e, f^k] = k f^{k-1}(h - k + 1) . $$ {#eq:sltw-commutation}
:::

::: proof
Both rules use the identity $[a, bc] = [a, b]c + b[a, c]$ for operators, and induction on $k$. For $k = 1$ they are $[h, f] = -2f$ and $[e, f] = h$.

Suppose they hold for $k$. For the first, $[h, f^{k+1}] = [h, f^k]f + f^k[h, f] = -2kf^{k+1} - 2f^{k+1} = -2(k+1)f^{k+1}$. For the second,
$$ [e, f^{k+1}] = [e, f^k]f + f^k[e, f] = kf^{k-1}(h - k + 1)f + f^kh . $$
Since $hf = fh - 2f = f(h - 2)$, the first term is $kf^k(h - 2 - k + 1) = kf^k(h - k - 1)$. The sum is $f^k(kh - k(k + 1) + h) = (k + 1)f^k(h - k)$, which is the rule for $k + 1$.
:::

The proof uses no division, so the lemma holds over every field. On a primitive vector $v$ of weight $\lambda$ the term $f^kev$ is $0$, and the second rule becomes
$$ e f^k v = k(\lambda - k + 1) f^{k-1} v . $$ {#eq:sltw-ef-primitive}
Over $\mathbb{C}$ the coefficient $k(\lambda - k + 1)$ is $0$ for some $k \ge 1$ only if $\lambda = k - 1$, an integer that is at least $0$.

For a test, take $v = x^3$ and $k = 2$. Then $f^2v = 6xy^2$ and $e(6xy^2) = 12x^2y$. The formula gives $2(3 - 1)f(x^3) = 4 \cdot 3x^2y = 12x^2y$.

::: check chk:sltw-weights
1. Let $v$ have weight $5$. What are the weights of $f^3v$ and $e^2fv$, if these vectors are not $0$?
2. Is $x^2y$ a primitive vector? Is $x^3 + x^2$?
3. Compute $ef^4v$ for a primitive vector $v$ of weight $3$.
:::
