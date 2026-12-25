---
title: What the theorem does not say
---

"In a monoidal category all diagrams of associators commute." People say this, and it is false. Here is a diagram with one object and two arrows. Take $\mathsf{Vect}_K(\mathbb{Z}/2, \omega)$ with the sign of @prop:mnct-z2, and suppose that we have made it skeletal, so that isomorphic objects are equal. Let $T$ be the object $K_1$. Then $(T \otimes T) \otimes T$ and $T \otimes (T \otimes T)$ are both the object $T$. The associator $\alpha_{T, T, T}$ is a map $T \to T$, and so is $1_T$. If we identify $K_1 \otimes K_1$ with $K_0$ and $K_0 \otimes K_1$ and $K_1 \otimes K_0$ with $K_1$ by $x \otimes y \mapsto xy$, then $\alpha_{T, T, T}$ is multiplication by $-1$. So the two arrows are different if $1 \neq -1$ in $K$.

This does not contradict the coherence theorem. The arrows $\alpha_{T, T, T}$ and $1_T$ are images of formal morphisms, but not of two formal morphisms between the same words. The two words $(t \otimes t) \otimes t$ and $t \otimes (t \otimes t)$ have the same value by accident.

## Formal and accidental

Two ways lead out of the theorem. In the first, two different words have the same object as value. In the second, a map in the diagram is not built from $\alpha$, $\lambda$ and $\rho$.

::: example ex:mlch-not-formal (A diagram that is not formal)
In the category of $K$-spaces let $V$ have dimension at least $2$. The exchange map $\sigma \colon V \otimes V \to V \otimes V$, $x \otimes y \mapsto y \otimes x$, is an isomorphism that is given by a formula. Still $\sigma \neq 1$, because $\sigma(e_1 \otimes e_2) = e_2 \otimes e_1$. The coherence theorem says that the only formal morphism $a \otimes a \to a \otimes a$ is the identity. So $\sigma$ is not formal. The plain words show why: $\sigma$ exchanges the two letters, and formal morphisms keep the order. For exchange maps we need other axioms and another theorem, and this is the subject of Chapter 5.
:::

## A skeleton that is not strict

In @ex:mlch-matrices a skeleton of the finite-dimensional spaces was strict. Can we always choose a skeleton and make the tensor product on it strictly associative? The first counterexample is about infinite sets. Mac Lane's book has it with the name of John Isbell [@maclane1998, Chapter VII].

Let $\mathcal{S}$ be a skeleton of the category of all sets that are finite or countable. It has one infinite object $N$, and we may take $N = \mathbb{N}$. The set $N \times N$ is countable and infinite. So in $\mathcal{S}$ each product of $N$ with itself is again the object $N$, with some choice of projections.

::: proposition prop:mlch-isbell (Isbell's example)
Choose products in $\mathcal{S}$: for all objects $A$ and $B$ an object $A \times B$ with projections to $A$ and to $B$. Then there are maps $f, g, h \colon N \to N$ with $f \times (g \times h) \neq (f \times g) \times h$. So for no choice of the products and of the associator is $(\mathcal{S}, \times)$ a strict monoidal category.
:::

::: proof
Here $N \times N = N$. Let $p, q \colon N \to N$ be the chosen projections of this product. For $f, g \colon N \to N$ the map $f \times g \colon N \to N$ is the only one with $p \circ (f \times g) = f \circ p$ and $q \circ (f \times g) = g \circ q$. The maps $p$ and $q$ are surjective, since each pair of elements comes from an element of $N$.

Suppose that $f \times (g \times h) = (f \times g) \times h$ for all $f$, $g$ and $h$. We compose with $p$. The left-hand side gives $f \circ p$ and the right-hand side gives $(f \times g) \circ p$. Since $p$ is surjective, $f = f \times g$. Now we compose with $q$. The left-hand side gives $(g \times h) \circ q$ and the right-hand side gives $h \circ q$. So $g \times h = h$ for all $g$ and $h$. Together $f = f \times g = g$ for all $f, g \colon N \to N$. This is false, since there are different maps $N \to N$.

If $\alpha$ is an identity, then its naturality is the equation $f \times (g \times h) = (f \times g) \times h$. So $\alpha$ cannot be an identity for any choice.
:::

::: example ex:mlch-isbell-numbers (One place where the two sides differ)
We choose a bijection. Each number $k + 1 \ge 1$ is $2^m (2n + 1)$ for exactly one pair $(m, n)$. Let $k = 2^m(2n + 1) - 1$ stand for the pair $(m, n)$. So $0$ stands for $(0, 0)$, $1$ for $(1, 0)$, and $2$ for $(0, 1)$. Let $f(n) = n + 1$ and $g(n) = 2n$. The number $2$ stands for $(0, 1)$, and $f \times g$ sends this pair to $(1, 2)$. The number of $(1, 2)$ is $2 \cdot 5 - 1 = 9$. But $f(2) = 3$ and $g(2) = 4$, so $f \times g$ is neither $f$ nor $g$. The left half of @fig:mlch-isbell shows this step.

Now take $h = 1$ and look at the number $2$ again. For $f \times (g \times 1)$ we apply $f$ to $0$ and $g \times 1$ to $1$. The number $1$ stands for $(1, 0)$, and $g \times 1$ sends this to $(2, 0)$, which has the number $3$. So we get $(1, 3)$, the number $13$. For $(f \times g) \times 1$ we apply $f \times g$ to $0$, which stands for $(0, 0)$. This gives $(1, 0)$, the number $1$. The second entry stays $1$. So we get $(1, 1)$, the number $5$.
:::

::: figure fig:mlch-isbell {fig=f14-mlch-isbell width=0.95}
Isbell's example with $f(n) = n + 1$ and $g(n) = 2n$. Left: the number in the column $m$ and the row $n$ stands for the pair $(m, n)$, and it is $2^m(2n + 1) - 1$. The map $f \times g$ moves one column to the right and doubles the row, so it sends $2$ to $9$. Right: the two products of $f$, $g$ and $1$ at the number $2$. One gives $13$ and the other gives $5$.
:::

## Strict and skeletal at the same time

The example with sets uses infinite sets. For the second counterexample we need only spaces of dimension $1$ and one sign. By @thm:mlch-strictification the category $\mathsf{Vect}_K(\mathbb{Z}/2, \omega)$ is equivalent to a strict one. It is also equivalent to a skeletal one, as every category is (@thm:eqv-skeleton). Both at once is too much.

::: proposition prop:mlch-skeletal (Strict or skeletal)
Let $K$ be a field of characteristic different from $2$, and let $\omega$ be the normalized 3-cocycle of $\mathbb{Z}/2$ with $\omega(1, 1, 1) = -1$ of @prop:mnct-z2. Then $\mathsf{Vect}_K(\mathbb{Z}/2, \omega)$ is not monoidally equivalent to a monoidal category that is strict and skeletal.
:::

::: proof
Let $(F, \varphi, \varphi_0)$ be a monoidal equivalence from $\mathcal{C} = \mathsf{Vect}_K(\mathbb{Z}/2, \omega)$ to a strict skeletal category $\mathcal{D}$. We show that $\omega$ is a coboundary, against @prop:mnct-z2.

Let $m_{a, b} \colon K_a \otimes K_b \to K_{a + b}$ be the isomorphism $x \otimes y \mapsto xy$. By the definition of $\alpha^\omega$,
$$ m_{a, b + c} \circ (1 \otimes m_{b, c}) \circ \alpha = \omega(a, b, c) \; m_{a + b, c} \circ (m_{a, b} \otimes 1) $$ {#eq:mlch-m-omega}
as maps $(K_a \otimes K_b) \otimes K_c \to K_{a + b + c}$. Put $D_a = F(K_a)$. The isomorphism $\mu_{a, b} = F(m_{a, b}) \circ \varphi_{K_a, K_b}$ goes from $D_a \otimes D_b$ to $D_{a + b}$. Since $\mathcal{D}$ is skeletal, $D_a \otimes D_b = D_{a + b}$, and $\mu_{a, b}$ is an automorphism of $D_{a + b}$. The functor $F$ is full and faithful, and the endomorphisms of $K_{a + b}$ are the scalars. So $\mu_{a, b} = F(\beta(a, b) \cdot 1)$ for exactly one $\beta(a, b) \in K^\times$. We write $[t]$ for $F(t \cdot 1)$, an endomorphism of any $D_a$. Then $[s] \circ [t] = [st]$.

*Scalars pass through the product.* We claim that $[t] \otimes 1 = [t]$ and $1 \otimes [t] = [t]$ as endomorphisms of $D_a \otimes D_b = D_{a + b}$. The naturality of $\varphi$ for $t \cdot 1_{K_a}$ gives
$$ \mu_{a, b} \circ ([t] \otimes 1) = F(m_{a, b} \circ (t \cdot 1)) \circ \varphi_{K_a, K_b} = [t] \circ \mu_{a, b} . $$
All endomorphisms of $D_{a + b}$ have the form $[s]$, so they commute. We cancel $\mu_{a, b}$ and get the first claim. The second is proved in the same way.

*The equation for $\beta$.* We apply $F$ to @eq:mlch-m-omega and compose with the maps $\varphi$. The first equation of @def:mcc-monoidal-functor with $\alpha = 1$ in $\mathcal{D}$, and the naturality of $\varphi$ for the maps $m$, turn this into
$$ \mu_{a, b + c} \circ (1 \otimes \mu_{b, c}) = [\omega(a, b, c)] \circ \mu_{a + b, c} \circ (\mu_{a, b} \otimes 1) . $$
By the claim this says $\beta(a, b + c) \, \beta(b, c) = \omega(a, b, c) \, \beta(a + b, c) \, \beta(a, b)$. So
$$ \omega(a, b, c) = \frac{\beta(b, c) \, \beta(a, b + c)}{\beta(a + b, c) \, \beta(a, b)} , $$
and this is the coboundary of $\beta$. By @prop:mnct-z2, $\omega$ is not a coboundary if the characteristic of $K$ is not $2$.
:::

In characteristic $2$ we have $-1 = 1$, so $\omega$ is the constant $1$ and the proof finds no contradiction. We saw the reason for the proposition in @ex:mlch-graded-strict. The strict category there had $T \otimes T$ and the unit as two different objects, isomorphic by $\theta$, and the sign was in $\theta$. A skeletal category has no room for it.

::: pitfall pit:mlch-strict
"Each monoidal category is strict" is true up to equivalence only. You may replace $\mathcal{C}$ by a strict category when you prove a statement that monoidal equivalences preserve. You may not assume that a given category with given objects is strict, and you may not make it skeletal at the same time.
:::

::: check chk:mlch-limits
1. In the proof of @prop:mlch-isbell, why does the argument not work for a skeleton of the finite sets?
2. Use the numbering of @ex:mlch-isbell-numbers. Find $(f \times g)(5)$.
3. Is the diagram with the arrows $\alpha_{V, V, V}$ and $\alpha_{V, V, V} \circ (\sigma \otimes 1_V)$ in $K$-spaces formal?
4. Where does the proof of @prop:mlch-skeletal use that $\mathcal{D}$ is strict, and where that it is skeletal?
:::
