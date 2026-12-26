---
title: Monoids and their modules
---

A [[monoid-object|monoid object]] $(M, \mu, \eta)$ has a product $\mu \colon M \otimes M \to M$ and a unit $\eta \colon I \to M$ (@def:mcc-monoid-object). In sets it is a monoid, in abelian groups a ring, and in vector spaces an algebra (@thm:mcc-monoid-objects). A monoid acts on sets, and a ring acts on modules. What is the common definition?

## Modules

Throughout the chapter we leave out the maps $\alpha$, $\lambda$ and $\rho$ in formulas, as @cor:mlch-diagrams allows. So $\mu \circ (\mu \otimes 1) = \mu \circ (1 \otimes \mu)$ is the associative law, and $\mu \circ (\eta \otimes 1) = 1 = \mu \circ (1 \otimes \eta)$ are the unit laws. @fig:hpfm-monoid-axioms shows them as pictures.

::: figure fig:hpfm-monoid-axioms {fig=f14-hpfm-monoid-axioms width=0.95}
Top: the associative law and the unit laws of a monoid. A dot where two strands meet is $\mu$, and a ring at the end of a strand is $\eta$. Bottom: the laws of a comonoid (@sec:hpfm-coalgebras) are the same pictures upside down.
:::

::: definition def:hpfm-module (Module over a monoid object)
Let $(M, \mu, \eta)$ be a monoid object of a monoidal category $\mathcal{C}$. A left **module over a monoid object** $M$ is an object $X$ of $\mathcal{C}$ with a morphism $a \colon M \otimes X \to X$, the *action*, such that
$$ a \circ (\mu \otimes 1_X) = a \circ (1_M \otimes a) , \qquad a \circ (\eta \otimes 1_X) = 1_X . $$ {#eq:hpfm-module}
A morphism of modules $f \colon (X, a) \to (Y, b)$ is a morphism $f \colon X \to Y$ with $f \circ a = b \circ (1_M \otimes f)$. The modules form the category $\mathsf{Mod}_M(\mathcal{C})$.
:::

In sets the two laws read $(mn) x = m(nx)$ and $1x = x$, so a module over $M$ is a set with an action of $M$. In abelian groups a module over a ring $R$ is a left $R$-module, and in vector spaces a module over $K[G]$ is a representation of $G$. For each object $X$ there is a free module $M \otimes X$.

::: proposition prop:hpfm-free-module (Free modules)
Let $M$ be a monoid object and $X$ an object of $\mathcal{C}$. Then $(M \otimes X, \, \mu \otimes 1_X)$ is a module. For each module $(Y, b)$ and each morphism $f \colon X \to Y$ in $\mathcal{C}$ there is exactly one morphism of modules $\hat{f} \colon M \otimes X \to Y$ with $\hat{f} \circ (\eta \otimes 1_X) = f$, namely $\hat{f} = b \circ (1_M \otimes f)$.
:::

::: proof
The two laws of @eq:hpfm-module for $\mu \otimes 1_X$ are the associative law and the first unit law of $M$, with the strand $X$ on the right. The morphism $\hat{f} = b \circ (1 \otimes f)$ is a morphism of modules, since
$$ \hat{f} \circ (\mu \otimes 1_X) = b \circ (\mu \otimes 1_Y) \circ (1 \otimes 1 \otimes f) = b \circ (1 \otimes b) \circ (1 \otimes 1 \otimes f) = b \circ (1 \otimes \hat{f}) . $$
The first step is an interchange, and the second one is the law of $(Y, b)$. Also $\hat{f} \circ (\eta \otimes 1_X) = b \circ (\eta \otimes 1_Y) \circ f = f$.

Now let $h$ be any morphism of modules with $h \circ (\eta \otimes 1_X) = f$. By the second unit law $1_{M \otimes X} = (\mu \otimes 1_X) \circ (1 \otimes \eta \otimes 1_X)$. Hence
$$ h = h \circ (\mu \otimes 1_X) \circ (1 \otimes \eta \otimes 1_X) = b \circ (1 \otimes h) \circ (1 \otimes \eta \otimes 1_X) = b \circ (1 \otimes f) . $$
:::

F6 has this in another form. The functor $T(X) = M \otimes X$ is a [[monad|monad]], and @eq:hpfm-module says that $(X, a)$ is an algebra of $T$ (@def:mnd-algebra). The proposition is then the theorem on free algebras, @thm:mnd-eilenberg-moore.

## Functors send monoids to monoids

The group algebra passes from monoids in sets to monoids in vector spaces. The next proposition covers all such passages.

::: proposition prop:hpfm-lax-monoid (Lax functors keep monoids and modules)
Let $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ be a lax monoidal functor, $(M, \mu, \eta)$ a monoid object of $\mathcal{C}$ and $(X, a)$ a module over $M$.

1. $F(M)$ is a monoid object with the product $F(\mu) \circ \varphi_{M, M}$ and the unit $F(\eta) \circ \varphi_0$.
2. $F(X)$ is a module over $F(M)$ with the action $F(a) \circ \varphi_{M, X}$.
3. If $f$ is a morphism of monoid objects or of modules over $M$, then so is $F(f)$.
:::

::: proof
We prove the laws of part 2. Those of part 1 are the case $X = M$, $a = \mu$, and the second unit law, which is the mirror image of the first. The first law of @eq:hpfm-module holds since
$$ \begin{aligned} F(a) \circ \varphi_{M, X} \circ (F(\mu) \varphi_{M, M} \otimes 1) &= F(a) \circ F(\mu \otimes 1_X) \circ \varphi_{M \otimes M, X} \circ (\varphi_{M, M} \otimes 1) \\ &= F(a) \circ F(1_M \otimes a) \circ \varphi_{M, M \otimes X} \circ (1 \otimes \varphi_{M, X}) \\ &= F(a) \circ \varphi_{M, X} \circ (1 \otimes F(a) \varphi_{M, X}) . \end{aligned} $$
The first and the last step use that $\varphi$ is natural. The middle step uses the law of $X$ and the first axiom of a lax functor (@def:mcc-monoidal-functor). For the unit,
$$ F(a) \circ \varphi_{M, X} \circ (F(\eta) \varphi_0 \otimes 1) = F(a \circ (\eta \otimes 1_X)) \circ \varphi_{I, X} \circ (\varphi_0 \otimes 1) = 1_{F(X)} , $$
by naturality, the unit law of $X$ and the unit axiom of $F$. For part 3 let $f \colon (X, a) \to (Y, b)$ be a morphism of modules. Then $F(f) \circ F(a) \circ \varphi_{M, X} = F(b) \circ F(1 \otimes f) \circ \varphi_{M, X} = F(b) \circ \varphi_{M, Y} \circ (1 \otimes F(f))$. For monoid objects replace $1 \otimes f$ by $f \otimes f$, and note $F(f) \circ F(\eta) \circ \varphi_0 = F(\eta') \circ \varphi_0$.
:::

::: example ex:hpfm-lax-monoid (Two functors)
1. The free vector space functor $X \mapsto K^{(X)}$ is strong monoidal (@prop:mcc-free-strong). It sends a monoid $M$ to the monoid algebra $K[M] = K^{(M)}$ with $e_m e_n = e_{mn}$, and a set with an action of $M$ to a module over $K[M]$. We write $m$ for the basis vector $e_m$.
2. For a group $G$ the functor $V \mapsto V^G$ from $\operatorname{Rep}_K(G)$ to vector spaces is lax monoidal, since $v \otimes w$ is fixed if $v$ and $w$ are. So if $G$ acts on a finite-dimensional algebra by automorphisms, then the fixed elements form an algebra.
:::

## The universal monoid

How many morphisms $M^{\otimes 3} \to M^{\otimes 2}$ can we build from $\mu$ and $\eta$? The laws say that some pictures are equal. We now find a category in which only these pictures are equal.

Let $\mathsf{Ord}$ be the category with the objects $n = 0, 1, 2, \dots$, where $n$ stands for the ordered set $\{1, \dots, n\}$. A morphism $f \colon m \to n$ is a map that preserves the order: $i \le j$ implies $f(i) \le f(j)$. For $f \colon m \to n$ and $f' \colon m' \to n'$ let $f \oplus f' \colon m + m' \to n + n'$ be $f$ on the first $m$ elements and $f'$, moved by $n$, on the others. This makes $\mathsf{Ord}$ a strict monoidal category with the unit object 0.

There is exactly one map $n \to 1$ for each $n$. So the object 1 with $2 \to 1$ and $0 \to 1$ is a monoid object: each law compares two maps to 1. A map $f \colon m \to n$ is given by the sizes $k_1, \dots, k_n \ge 0$ of the sets $f^{-1}(1), \dots, f^{-1}(n)$, with $k_1 + \dots + k_n = m$, since the sets lie one after the other.

::: example ex:hpfm-four-maps (The four maps from 3 to 2)
The sizes are $(3, 0)$, $(2, 1)$, $(1, 2)$ and $(0, 3)$. As trees, each value $j$ is a root with $k_j$ leaves:
$$ \mu_3 \otimes \eta , \qquad \mu \otimes 1 , \qquad 1 \otimes \mu , \qquad \eta \otimes \mu_3 , \qquad \text{where } \mu_3 = \mu \circ (\mu \otimes 1) . $$
In a monoid they send $(x, y, z)$ to $(xyz, 1)$, $(xy, z)$, $(x, yz)$ and $(1, xyz)$.
:::

In a monoid object $M$ let $\mu_0 = \eta$ and $\mu_{k + 1} = \mu \circ (\mu_k \otimes 1_M)$. So $\mu_k \colon M^{\otimes k} \to M$ multiplies $k$ factors, with $\mu_1 = 1_M$ and $\mu_2 = \mu$.

::: lemma lem:hpfm-associativity (Products of products)
For $k_1, \dots, k_n \ge 0$ and $k = k_1 + \dots + k_n$ we have $\mu_n \circ (\mu_{k_1} \otimes \dots \otimes \mu_{k_n}) = \mu_k$.
:::

::: proof
First let $n = 2$. We prove $\mu \circ (\mu_j \otimes \mu_k) = \mu_{j + k}$ by induction on $k$. For $k = 0$ the left side is $\mu \circ (1 \otimes \eta) \circ \mu_j = \mu_j$. For the step,
$$ \mu \circ (\mu_j \otimes \mu_{k + 1}) = \mu \circ (1 \otimes \mu) \circ (\mu_j \otimes \mu_k \otimes 1) = \mu \circ (\mu \otimes 1) \circ (\mu_j \otimes \mu_k \otimes 1) = \mu \circ (\mu_{j + k} \otimes 1) = \mu_{j + k + 1} . $$
Now we use induction on $n$. For $n = 0$ both sides are $\eta$. For the step let $k' = k_1 + \dots + k_n$. Since $\mu_{n + 1} = \mu \circ (\mu_n \otimes 1)$, the left side for $n + 1$ is $\mu \circ (\mu_{k'} \otimes \mu_{k_{n + 1}})$ by the assumption, and this is $\mu_{k' + k_{n + 1}}$ by the case $n = 2$.
:::

::: theorem thm:hpfm-universal-monoid (The universal monoid)
Let $(M, \mu, \eta)$ be a monoid object of a strict monoidal category $\mathcal{C}$. There is exactly one strict monoidal functor $E \colon \mathsf{Ord} \to \mathcal{C}$ that sends the object 1 to $M$, the map $2 \to 1$ to $\mu$ and the map $0 \to 1$ to $\eta$. If $f \colon m \to n$ has the sizes $k_1, \dots, k_n$, then
$$ E(f) = \mu_{k_1} \otimes \mu_{k_2} \otimes \dots \otimes \mu_{k_n} . $$ {#eq:hpfm-universal}
:::

::: proof
*Uniqueness.* Let $E$ be such a functor. The morphism $\mu_k$ of the monoid object 1 in $\mathsf{Ord}$ is a map $k \to 1$, so it is the only map $k \to 1$. A map $f$ with the sizes $k_1, \dots, k_n$ is the sum $\mu_{k_1} \oplus \dots \oplus \mu_{k_n}$ of such maps. A strict monoidal functor keeps $\otimes$ and composition, so it sends $\mu_k$ in $\mathsf{Ord}$ to $\mu_k$ in $\mathcal{C}$, and @eq:hpfm-universal follows.

*Existence.* Define $E(n) = M^{\otimes n}$ and define $E(f)$ by @eq:hpfm-universal. The identity of $n$ has the sizes $1, \dots, 1$, so $E(1_n) = 1$. The sizes of $f \oplus f'$ are those of $f$ followed by those of $f'$, so $E(f \oplus f') = E(f) \otimes E(f')$. The values on $2 \to 1$ and $0 \to 1$ are $\mu$ and $\eta$. Now let $f \colon m \to n$ have the sizes $k_1, \dots, k_n$ and let $g \colon n \to p$ have the sizes $l_1, \dots, l_p$. The set $(g \circ f)^{-1}(1)$ is the union of $f^{-1}(1), \dots, f^{-1}(l_1)$, so its size is $k_1 + \dots + k_{l_1}$. The factor number 1 of $E(g) \circ E(f)$ is
$$ \mu_{l_1} \circ (\mu_{k_1} \otimes \dots \otimes \mu_{k_{l_1}}) = \mu_{k_1 + \dots + k_{l_1}} $$
by @lem:hpfm-associativity. The other factors are the same with the next groups of sizes. So $E(g) \circ E(f) = E(g \circ f)$.
:::

If $\mathcal{C}$ is not strict, apply the theorem in an equivalent strict category (@thm:mlch-strictification). The way back is strong monoidal (@thm:mnct-equivalence). This gives a strong monoidal functor $\mathsf{Ord} \to \mathcal{C}$.

A picture built from $\mu$ and $\eta$ is thus the image of a map in $\mathsf{Ord}$, and we read this map by following each strand from the top to the bottom. Two pictures are equal in all monoids exactly if they give the same map. So exactly four morphisms $M^{\otimes 3} \to M^{\otimes 2}$ can be built from $\mu$ and $\eta$, those of @ex:hpfm-four-maps. In a special monoid some of the four can be equal.

There is also a normal form. Each $f \colon m \to n$ is in exactly one way a surjection $m \to r$ followed by an injection $r \to n$, where $r$ is the number of values of $f$. The surjection consists of the products and the injection of the units, as in @fig:hpfm-ordinals. So each picture of a monoid can be redrawn with all products first and all units last.

::: figure fig:hpfm-ordinals {fig=f14-hpfm-ordinals width=0.95}
The map $f \colon 5 \to 4$ with the sizes $(2, 0, 3, 0)$. Left: the map with arrows. Middle: the same map as a surjection $5 \to 2$ followed by an injection $2 \to 4$. Right: the string diagram. All products stand above all units.
:::

::: check chk:hpfm-monoids
1. What is a module over the one-element monoid in sets?
2. Which map $4 \to 2$ in $\mathsf{Ord}$ belongs to the picture $\mu \circ (\mu \otimes 1) \circ (1 \otimes \eta \otimes 1)$ next to a product $\mu$?
3. How many morphisms $n \to 1$ and how many morphisms $1 \to n$ does $\mathsf{Ord}$ have?
:::
