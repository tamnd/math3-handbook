---
title: Comonoids and coalgebras
---

Turn the pictures of a monoid upside down. You get an object with a map $C \to C \otimes C$ that splits it and a map $C \to I$ that deletes it. In sets we know such maps, $x \mapsto (x, x)$ and the map to a point. What are they in vector spaces?

## Comonoids

::: definition def:hpfm-comonoid (Comonoid object)
A **comonoid object** $(C, \Delta, \varepsilon)$ of a monoidal category $\mathcal{C}$ is an object $C$ with morphisms $\Delta \colon C \to C \otimes C$, the *coproduct*, and $\varepsilon \colon C \to I$, the *counit*, such that
$$ (\Delta \otimes 1) \circ \Delta = (1 \otimes \Delta) \circ \Delta , \qquad (\varepsilon \otimes 1) \circ \Delta = 1_C = (1 \otimes \varepsilon) \circ \Delta . $$ {#eq:hpfm-comonoid}
A morphism of comonoids $f \colon C \to D$ is a morphism with $\Delta_D \circ f = (f \otimes f) \circ \Delta_C$ and $\varepsilon_D \circ f = \varepsilon_C$. In a symmetric monoidal category, $C$ is *cocommutative* if $\sigma \circ \Delta = \Delta$.
:::

The first law is *coassociativity*. A comonoid in $\mathcal{C}$ is a monoid in the opposite category $\mathcal{C}^{\mathrm{op}}$. So each result on monoids gives one on comonoids. For example, an oplax functor (@def:mnct-oplax) sends comonoids to comonoids, by @prop:hpfm-lax-monoid. In sets the definition gives nothing new.

::: proposition prop:hpfm-set-comonoid (Copying is the only choice)
Let $\mathcal{C}$ be a category with finite products, with the product as the tensor product. Each object $X$ has exactly one comonoid structure, with the diagonal $\Delta = (1_X, 1_X) \colon X \to X \times X$ and the map $\varepsilon \colon X \to 1$. It is cocommutative, and each morphism of $\mathcal{C}$ is a morphism of comonoids.
:::

::: proof
There is only one map $\varepsilon \colon X \to 1$. The unit maps $1 \times X \to X$ and $X \times 1 \to X$ are the projections. So the counit laws say that both components of $\Delta \colon X \to X \times X$ are $1_X$, and $\Delta$ must be the diagonal. For the diagonal, both sides of the coassociative law are the map $X \to X \times X \times X$ with three components $1_X$. Exchanging two equal components changes nothing, so $\Delta$ is cocommutative. For $f \colon X \to Y$ both $\Delta \circ f$ and $(f \times f) \circ \Delta$ have the components $f$ and $f$.
:::

## Coalgebras

::: definition def:hpfm-coalgebra (Coalgebra)
A **coalgebra** over a field $K$ is a comonoid object of $(\mathsf{Vect}_K, \otimes, K)$. So it is a vector space $C$ with linear maps $\Delta \colon C \to C \otimes C$ and $\varepsilon \colon C \to K$ that satisfy @eq:hpfm-comonoid.
:::

::: example ex:hpfm-coalgebras (Three coalgebras)
1. *Sets.* For a set $S$ the space $K^{(S)}$ with the basis $S$ is a coalgebra with $\Delta(s) = s \otimes s$ and $\varepsilon(s) = 1$. It is the image of the comonoid $S$ under the free vector space functor.
2. *Matrices.* The space of $n \times n$ matrices with the basis $e_{ij}$ is a coalgebra with
$$ \Delta(e_{ij}) = \sum_k e_{ik} \otimes e_{kj} , \qquad \varepsilon(e_{ij}) = \delta_{ij} . $$
Both sides of the coassociative law are $\sum_{k, l} e_{ik} \otimes e_{kl} \otimes e_{lj}$. The first counit law is $\sum_k \delta_{ik} e_{kj} = e_{ij}$. For $n \ge 2$ it is not cocommutative.
3. *Divided powers.* The space with the basis $d_0, d_1, d_2, \dots$ is a coalgebra with $\Delta(d_n) = \sum_{i = 0}^n d_i \otimes d_{n - i}$, $\varepsilon(d_0) = 1$ and $\varepsilon(d_n) = 0$ for $n \ge 1$. In characteristic 0 you can read $d_n$ as $x^n / n!$, as we see in @sec:hpfm-bialgebras.
:::

## Sweedler's notation

In a coalgebra $\Delta(c)$ is a finite sum $\sum_i a_i \otimes b_i$, and the indices soon hide the calculation. **Sweedler notation** leaves them out and writes
$$ \Delta(c) = \sum c_1 \otimes c_2 . $$
The symbols $c_1$ and $c_2$ are not elements that $c$ determines. They only have a meaning inside the sum, and only in an expression that is linear in each of them. If $B \colon C \times C \to V$ is bilinear, then $\sum B(c_1, c_2)$ is the value at $\Delta(c)$ of the linear map $C \otimes C \to V$ that belongs to $B$.

By coassociativity we can write $\sum c_1 \otimes c_2 \otimes c_3$ for the common value of $\sum \Delta(c_1) \otimes c_2$ and $\sum c_1 \otimes \Delta(c_2)$, and so on for more factors. The counit laws are
$$ \sum \varepsilon(c_1) c_2 = c = \sum c_1 \varepsilon(c_2) . $$ {#eq:hpfm-counit-sweedler}
So a factor $\varepsilon(c_i)$ in a longer sum disappears, and the later numbers move down by one. For instance, $\sum c_1 \otimes \varepsilon(c_2) c_3 = \sum c_1 \otimes c_2$.

## Convolution

What do we get from linear maps on $C$? If $f$ and $g$ are linear forms, then $c \mapsto \sum f(c_1) g(c_2)$ is a linear form again. More generally, split with $\Delta$, apply $f$ and $g$, and multiply.

::: proposition prop:hpfm-convolution (Convolution)
Let $(C, \Delta, \varepsilon)$ be a comonoid and $(M, \mu, \eta)$ a monoid in a monoidal category $\mathcal{C}$.

1. The set $\operatorname{Hom}(C, M)$ is a monoid with the product $f * g = \mu \circ (f \otimes g) \circ \Delta$ and the unit $\eta \circ \varepsilon$.
2. If $u \colon M \to M'$ is a morphism of monoids and $v \colon C' \to C$ one of comonoids, then $u \circ (f * g) \circ v = (u f v) * (u g v)$, and $u \circ \eta \circ \varepsilon \circ v$ is the unit of $\operatorname{Hom}(C', M')$.
3. If $C$ is a coalgebra and $A$ an algebra, then $\operatorname{Hom}(C, A)$ is an algebra. In particular $C^* = \operatorname{Hom}(C, K)$ is an algebra with the unit $\varepsilon$.
:::

::: proof
1. Both $(f * g) * h$ and $f * (g * h)$ are a product of three factors after $f \otimes g \otimes h$ after a coproduct with three factors:
$$ \mu \circ (\mu \otimes 1) \circ (f \otimes g \otimes h) \circ (\Delta \otimes 1) \circ \Delta = \mu \circ (1 \otimes \mu) \circ (f \otimes g \otimes h) \circ (1 \otimes \Delta) \circ \Delta . $$
For the unit, $(\eta \varepsilon) * f = \mu \circ (\eta \otimes 1) \circ f \circ (\varepsilon \otimes 1) \circ \Delta = f$, and the other side is the same.
2. We have $u \circ \mu = \mu' \circ (u \otimes u)$ and $\Delta \circ v = (v \otimes v) \circ \Delta'$. Put both into $u \circ \mu \circ (f \otimes g) \circ \Delta \circ v$. The statement on units is $u \circ \eta = \eta'$ and $\varepsilon \circ v = \varepsilon'$.
3. The product $(f * g)(c) = \sum f(c_1) g(c_2)$ is linear in $f$ and in $g$.
:::

The product $f * g$ is the **convolution of linear maps**. For $C = K^{(S)}$ we have $(f * g)(s) = f(s) g(s)$, so $C^*$ is the algebra of all functions on $S$. For the divided powers $(f * g)(d_n) = \sum_i f(d_i) g(d_{n - i})$. If we write $f$ as the power series $\sum_n f(d_n) t^n$, then this is the product of power series, and $C^* \cong K[[t]]$.

## Group-like elements

@ex:hpfm-two-groups found the group inside its algebra. We now do this in each coalgebra.

::: definition def:hpfm-grouplike (Group-like element)
An element $g$ of a coalgebra $C$ is a **group-like element** if $\Delta(g) = g \otimes g$ and $\varepsilon(g) = 1$. The set of these elements is $G(C)$.
:::

If $\Delta(g) = g \otimes g$, then $g = \varepsilon(g) g$ by @eq:hpfm-counit-sweedler. So the second condition is the same as $g \neq 0$.

::: proposition prop:hpfm-grouplike (Different group-like elements are independent)
The set $G(C)$ is linearly independent. In particular $G(K^{(S)}) = S$.
:::

::: proof
Suppose that $G(C)$ is dependent, and take a dependent subset with the smallest number of elements. Then one of its elements $g$ is a combination $g = \sum_{i = 1}^n c_i g_i$ of the others, and $g_1, \dots, g_n$ are independent. Apply $\Delta$ to both sides:
$$ \sum_i c_i \, g_i \otimes g_i = \Delta(g) = g \otimes g = \sum_{i, j} c_i c_j \, g_i \otimes g_j . $$
The set $g_1, \dots, g_n$ is part of a basis $B$ of $C$ (@thm:fld-basis-exists), so $C = K^{(B)}$. By @prop:mcc-free-strong the elements $b \otimes b'$ with $b, b' \in B$ form a basis of $C \otimes C$. In particular the $g_i \otimes g_j$ are independent. So $c_i c_j = 0$ for $i \neq j$ and $c_i^2 = c_i$. Not all $c_i$ are 0, since $g \neq 0$. Hence one $c_i$ is 1 and the others are 0, and $g = g_i$. This contradicts that $g$ is different from $g_1, \dots, g_n$.

In $K^{(S)}$ all $s \in S$ are group-like and form a basis. A further group-like element would be independent of them, which is impossible.
:::

::: check chk:hpfm-coalgebras
1. Compute $\sum c_1 \otimes c_2 \otimes c_3$ for $c = d_2$ in the divided powers.
2. Find $f * g$ for $f, g \in C^*$, where $C$ is the space of $2 \times 2$ matrices and $f(e_{ij}) = g(e_{ij}) = 1$ for all $i, j$.
3. Is $e_{11}$ group-like in the coalgebra of $2 \times 2$ matrices?
:::
