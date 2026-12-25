---
title: Ends and coends as limits
---

Integrals over a box can be computed one variable at a time. Do ends and coends have such a rule?

## The definitions and existence

Let $T \colon \mathcal{C}^{\mathrm{op}} \times \mathcal{C} \to \mathcal{E}$ be a functor. By @def:kan-coend a wedge from $e$ to $T$ is a family $w_c \colon e \to T(c, c)$ with
$$ T(c, f) \circ w_c = T(f, c') \circ w_{c'} \colon e \to T(c, c') \qquad \text{for each } f \colon c \to c' . $$ {#eq:cody-wedge}
The end $\int_c T(c, c)$ is the universal wedge: each wedge factors through it in exactly one way (@fig:cody-wedge). The [[coend]] $\int^c T(c, c)$ is the universal cowedge. A coend of $T$ is an end of $T^{\mathrm{op}}$ with values in $\mathcal{E}^{\mathrm{op}}$, so each statement about ends has a dual for coends.

::: figure fig:cody-wedge {fig=f14-cody-wedge width=0.8}
The universal wedge of a functor $T$. The inner square is the condition @eq:cody-wedge for the end. For a second wedge $v$ exactly one dashed arrow $u$ makes the triangles commute for all objects $c$.
:::

::: proposition prop:cody-existence (Ends as equalizers)
Let $\mathcal{C}$ be small, and let $\mathcal{E}$ have products and equalizers. Then each $T \colon \mathcal{C}^{\mathrm{op}} \times \mathcal{C} \to \mathcal{E}$ has an end, the equalizer of two morphisms
$$ \prod_{c} T(c, c) \rightrightarrows \prod_{f \colon c \to c'} T(c, c') . $$ {#eq:cody-equalizer}
A functor that keeps products and equalizers keeps ends. Dually, coends exist if $\mathcal{E}$ has coproducts and coequalizers, and a functor that keeps colimits keeps coends.
:::

::: proof
At $f$ the two morphisms have the components $T(c, f) \circ \operatorname{pr}_c$ and $T(f, c') \circ \operatorname{pr}_{c'}$. A family $(w_c)$ from $e$ equalizes them exactly if @eq:cody-wedge holds. So a universal wedge is the same as an equalizer (@def:lim-equalizer), and a functor that keeps the products and the equalizer keeps it.
:::

For sets, a left adjoint such as $S \times -$ keeps colimits (@prop:adj-exponential, @thm:adj-preserves-limits). So
$$ S \times \int^c T(c, c) \cong \int^c S \times T(c, c) . $$ {#eq:cody-product-rule}

## Morphisms into an end and out of a coend

::: proposition prop:cody-hom (Hom and ends)
Let $\mathcal{E}$ be locally small, let $T \colon \mathcal{C}^{\mathrm{op}} \times \mathcal{C} \to \mathcal{E}$ be a functor and $X$ an object of $\mathcal{E}$. If the end or the coend of $T$ exists, then
$$ \mathcal{E} \Bigl( X, \int_c T(c, c) \Bigr) \cong \int_c \mathcal{E}(X, T(c, c)) , \qquad \mathcal{E} \Bigl( \int^c T(c, c), X \Bigr) \cong \int_c \mathcal{E}(T(c, c), X) , $$ {#eq:cody-hom}
and both bijections are natural in $X$.
:::

::: proof
The end of $(c', c) \mapsto \mathcal{E}(X, T(c', c))$ in $\mathsf{Set}$ is the set of the families $(w_c)$ with @eq:cody-wedge, so it is the set of the wedges from $X$ to $T$. By the universal property, $u \mapsto (w_c \circ u)_c$ is a bijection from $\mathcal{E}(X, \int_c T(c, c))$ to this set. So the families form a set also if $\mathcal{C}$ is large. The bijection is natural in $X$. The second statement is the first one for $\mathcal{E}^{\mathrm{op}}$. The functor in its end is $(c', c) \mapsto \mathcal{E}(T(c, c'), X)$.
:::

## Parameters and Fubini's theorem

::: theorem thm:cody-fubini (Parameters and Fubini)
1. Let $T \colon \mathcal{A}^{\mathrm{op}} \times \mathcal{A} \times \mathcal{D} \to \mathcal{E}$ be a functor, and suppose that all ends $S(d) = \int_a T(a, a, d)$ exist, with the wedges $w^d$. Then there is exactly one way to make $S$ a functor $\mathcal{D} \to \mathcal{E}$ such that each $w_a^d \colon S(d) \to T(a, a, d)$ is natural in $d$.
2. Let $T \colon \mathcal{A}^{\mathrm{op}} \times \mathcal{A} \times \mathcal{B}^{\mathrm{op}} \times \mathcal{B} \to \mathcal{E}$ be a functor, and suppose that $S(b', b) = \int_a T(a, a, b', b)$ exists for all $b'$ and $b$. Then
$$ \int_{(a, b)} T(a, a, b, b) \cong \int_b \int_a T(a, a, b, b) . $$ {#eq:cody-fubini}
Here the left end is over $\mathcal{A} \times \mathcal{B}$. One side exists if and only if the other side exists.
3. If also $\int_b T(a', a, b, b)$ exists for all $a'$ and $a$, then
$$ \int_a \int_b T(a, a, b, b) \cong \int_b \int_a T(a, a, b, b) , $$ {#eq:cody-interchange}
and again one side exists if and only if the other one does.

The dual statements hold for coends.
:::

::: proof
*Part 1.* Let $k \colon d \to d'$. The family $T(a, a, k) \circ w_a^d$ is a wedge from $S(d)$ to $T(-, -, d')$, because $T(a, f, d') \circ T(a, a, k) = T(a, a', k) \circ T(a, f, d)$ and the same holds for the first variable. So there is exactly one $S(k)$ with
$$ w_a^{d'} \circ S(k) = T(a, a, k) \circ w_a^d \qquad \text{for all } a . $$ {#eq:cody-parameter}
This is the naturality of $w_a$. The identity of $S(d)$ satisfies the equation for $k = 1_d$, and $S(k') \circ S(k)$ satisfies the one for $k' \circ k$. So uniqueness shows that $S$ is a functor.

*Part 2.* By part 1, $S$ is a functor on $\mathcal{B}^{\mathrm{op}} \times \mathcal{B}$. We write $w_a^{b', b} \colon S(b', b) \to T(a, a, b', b)$ for its wedges. We show that for each object $e$ the rule
$$ v_{a, b} = w_a^{b, b} \circ u_b $$ {#eq:cody-fubini-rule}
is a bijection from the wedges $u_b \colon e \to S(b, b)$ over $\mathcal{B}$ to the wedges $v_{a, b} \colon e \to T(a, a, b, b)$ over $\mathcal{A} \times \mathcal{B}$. The rule commutes with composition by a morphism $e' \to e$, so it sends universal wedges to universal wedges.

Let $v$ be a wedge over $\mathcal{A} \times \mathcal{B}$. For a fixed $b$ the morphisms $(f, 1_b)$ show that $(v_{a, b})_a$ is a wedge over $\mathcal{A}$. So there is exactly one $u_b$ with @eq:cody-fubini-rule. We show that $u$ is a wedge over $\mathcal{B}$. For $g \colon b \to b'$ we have, by @eq:cody-parameter,
$$ w_a^{b, b'} \circ S(b, g) \circ u_b = T(a, a, b, g) \circ w_a^{b, b} \circ u_b = T(a, a, b, g) \circ v_{a, b} , $$
and in the same way $w_a^{b, b'} \circ S(g, b') \circ u_{b'} = T(a, a, g, b') \circ v_{a, b'}$. The two right-hand sides are equal, by the wedge condition of $v$ for $(1_a, g)$. A morphism into the end $S(b, b')$ is determined by its composites with all $w_a^{b, b'}$. So $S(b, g) \circ u_b = S(g, b') \circ u_{b'}$.

Conversely, let $u$ be a wedge over $\mathcal{B}$ and define $v$ by @eq:cody-fubini-rule. The same computation, read from right to left, gives the wedge condition of $v$ for $(1_a, g)$. The condition for $(f, 1_b)$ holds since $w^{b, b}$ is a wedge. For $f \colon a \to a'$ and $g \colon b \to b'$ we combine the two:
$$ \begin{aligned} T(a, f, b, g) \circ v_{a, b} &= T(a, f, b, b') \circ T(a, a, b, g) \circ v_{a, b} = T(a, f, b, b') \circ T(a, a, g, b') \circ v_{a, b'} \\ &= T(a, a', g, b') \circ T(a, f, b', b') \circ v_{a, b'} = T(a, a', g, b') \circ T(f, a', b', b') \circ v_{a', b'} . \end{aligned} $$
The last term is $T(f, a', g, b') \circ v_{a', b'}$. So $v$ is a wedge over $\mathcal{A} \times \mathcal{B}$.

*Part 3.* Both sides are $\int_{(a, b)} T(a, a, b, b)$, by part 2 for $T$ and for $T$ with the variables exchanged.
:::

The categories $\mathcal{A}$ and $\mathcal{B}$ can be large here.

::: check chk:cody-ends
1. Let $\mathcal{C}$ have only identity morphisms. What are $\int_c T(c, c)$ and $\int^c T(c, c)$?
2. Write @eq:cody-equalizer for $\mathcal{C} = \mathsf{B}G$ and $\mathcal{E} = \mathsf{Set}$, and describe the end as a set.
3. In part 2 of @thm:cody-fubini, where does the proof use that $S(b, b')$ is an end also for $b \neq b'$?
:::
