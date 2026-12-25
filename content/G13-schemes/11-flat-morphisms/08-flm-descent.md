---
title: Descent
---

## Gluing with one ring

Let $f_1, \dots, f_r$ generate the unit ideal of a ring $A$. A module over $A$ can be glued from modules $N_i$ over the rings $A_{f_i}$, because sheaves can be glued. The data are isomorphisms over the rings $A_{f_if_j}$, and the condition is on the rings $A_{f_if_jf_l}$. We put all this in one ring: let $B = \prod_i A_{f_i}$ and $N = \prod_i N_i$. The map $A \to B$ is faithfully flat, because $\coprod_i D(f_i) \to \operatorname{Spec} A$ is flat and surjective (@thm:flt-faithful). Also
$$ B \otimes_A B = \prod_{i, j} A_{f_if_j}, \qquad B \otimes_A B \otimes_A B = \prod_{i, j, l} A_{f_if_jf_l} . $$
Can we do the same for *every* faithfully flat map $A \to B$, for example for $\mathbb{R} \to \mathbb{C}$? Here $\operatorname{Spec} \mathbb{R}$ is one point, and there is nothing to glue in the Zariski topology.

In this section $A \to B$ is a homomorphism of rings, and all tensor products are over $A$. We write $B^{\otimes n}$ for $B \otimes \dots \otimes B$ with $n$ factors.

## The Amitsur complex

Let $M$ be an $A$-module. For $0 \le i \le n$ let $e_i : M \otimes B^{\otimes n} \to M \otimes B^{\otimes (n + 1)}$ be the map that puts a $1$ after the first $i$ factors of $B$:
$$ e_i(m \otimes b_1 \otimes \dots \otimes b_n) = m \otimes b_1 \otimes \dots \otimes b_i \otimes 1 \otimes b_{i + 1} \otimes \dots \otimes b_n . $$
Let $d = \sum_{i = 0}^{n} (-1)^ie_i$. We have $e_je_i = e_ie_{j - 1}$ for $i < j$, so the terms of $d \circ d$ cancel in pairs, and $d \circ d = 0$. The sequence
$$ 0 \to M \xrightarrow{d} M \otimes B \xrightarrow{d} M \otimes B \otimes B \xrightarrow{d} \cdots $$ {#eq:flm-amitsur}
is the **Amitsur complex** of $M$ for $A \to B$. Its first two maps are $m \mapsto m \otimes 1$ and $m \otimes b \mapsto m \otimes 1 \otimes b - m \otimes b \otimes 1$.

::: theorem thm:flm-amitsur (The Amitsur complex is exact) {lean="none: Mathlib has no Amitsur complex"}
Let $A \to B$ be faithfully flat and $M$ an $A$-module. Then the sequence @eq:flm-amitsur is exact.
:::

::: proof
*First case: there is a homomorphism $\sigma : B \to A$ of $A$-algebras.* For $n \ge 0$ define
$$ h : M \otimes B^{\otimes (n + 1)} \to M \otimes B^{\otimes n}, \qquad h(m \otimes b_1 \otimes \dots \otimes b_{n + 1}) = \sigma(b_1)m \otimes b_2 \otimes \dots \otimes b_{n + 1} . $$
Then $he_0 = \operatorname{id}$ and $he_i = e_{i - 1}h$ for $i \ge 1$. On $M$ this gives $hd = \operatorname{id}$. On $M \otimes B^{\otimes n}$ with $n \ge 1$ it gives
$$ hd = \operatorname{id} + \sum_{i = 1}^{n} (-1)^ie_{i - 1}h = \operatorname{id} - dh . $$
If $dx = 0$, then $x = d(hx)$. So the sequence is exact.

*The general case.* A sequence of $A$-modules is exact if it is exact after $\otimes_A B$, because $B$ is faithfully flat (@prop:flt-faithful-module). Write $A' = B$, $B' = B \otimes_A A'$ and $M' = M \otimes_A A'$. The Amitsur complex of $M$ tensored with $A'$ is the Amitsur complex of $M'$ for $A' \to B'$, $a' \mapsto 1 \otimes a'$. This map has the section $B' \to A'$, $b \otimes a' \mapsto ba'$. So the first case applies.
:::

In particular $m \mapsto m \otimes 1$ is injective. An element $x \in M \otimes B$ comes from $M$ exactly when its two images in $M \otimes B \otimes B$ are equal. For $B = \prod_i A_{f_i}$ this is the sheaf condition for $\widetilde{M}$.

## Descent data

When does a $B$-module come from $A$? For a $B$-module $N$ the two modules $N \otimes B$ and $B \otimes N$ over $B \otimes B$ are the pullbacks of $N$ under the two projections of $\operatorname{Spec} B \times_{\operatorname{Spec} A} \operatorname{Spec} B$. If $N = M \otimes B$, then both are the pullback of $M$, so they are isomorphic in a natural way.

::: definition def:flm-descent-datum (Descent datum) {lean="none: the definition is left to a later pass, with the results that use it"}
Let $N$ be a $B$-module and $\varphi : N \otimes B \to B \otimes N$ an isomorphism of $B \otimes B$-modules. It gives three isomorphisms of $B \otimes B \otimes B$-modules
$$ \varphi_{12} = \varphi \otimes \operatorname{id} : N \otimes B \otimes B \to B \otimes N \otimes B, \qquad \varphi_{23} = \operatorname{id} \otimes \varphi : B \otimes N \otimes B \to B \otimes B \otimes N $$
and $\varphi_{13} : N \otimes B \otimes B \to B \otimes B \otimes N$, where $\varphi$ acts on the outer factors: if $\varphi(n \otimes c) = \sum_i b_i \otimes n_i$, then $\varphi_{13}(n \otimes b \otimes c) = \sum_i b_i \otimes b \otimes n_i$. If
$$ \varphi_{13} = \varphi_{23} \circ \varphi_{12} , $$ {#eq:flm-cocycle}
then $\varphi$ is a **descent datum** on $N$. A $B$-linear map $g : N \to N'$ is *compatible* with the descent data $\varphi$ and $\varphi'$ if $\varphi' \circ (g \otimes \operatorname{id}) = (\operatorname{id} \otimes g) \circ \varphi$.
:::

The condition @eq:flm-cocycle is the cocycle condition of gluing (@fig:flm-descent). For an $A$-module $M$ the module $M \otimes B$ has the *canonical descent datum*
$$ \varphi_M\bigl((m \otimes b) \otimes b'\bigr) = b \otimes (m \otimes b') . $$ {#eq:flm-canonical}
Both sides of @eq:flm-cocycle map $(m \otimes b) \otimes b' \otimes b''$ to $b \otimes b' \otimes (m \otimes b'')$.

::: figure fig:flm-descent {fig=g13-flm-descent width=0.95}
Descent for $A \to B$. Below: the rings and the maps that insert a $1$. Above: a module $N$ over $B$, its two pullbacks to $B \otimes B$ with the isomorphism $\varphi$, and its three pullbacks to $B \otimes B \otimes B$. The triangle must commute. Then $N$ comes from a module $M$ over $A$.
:::

::: theorem thm:flm-descent (Faithfully flat descent for modules) {lean="none: the proof needs the exactness of the Amitsur complex, which this library has not stated yet"}
Let $A \to B$ be faithfully flat.

1. For $A$-modules $M$ and $M'$ the map $f \mapsto f \otimes \operatorname{id}$ is a bijection from $\operatorname{Hom}_A(M, M')$ to the $B$-linear maps $M \otimes B \to M' \otimes B$ that are compatible with the canonical descent data.
2. Let $\varphi$ be a descent datum on the $B$-module $N$, and let
$$ M = \{ n \in N : \varphi(n \otimes 1) = 1 \otimes n \} . $$ {#eq:flm-descended}
Then $M$ is an $A$-submodule of $N$, and $\lambda : M \otimes B \to N$, $m \otimes b \mapsto bm$, is an isomorphism that is compatible with $\varphi_M$ and $\varphi$.
:::

::: proof
*Part 1.* Since $M' \to M' \otimes B$ is injective, $f$ is determined by $f \otimes \operatorname{id}$. Let $g$ be compatible, $m \in M$ and $g(m \otimes 1) = \sum_i m_i \otimes b_i$. The condition for the element $(m \otimes 1) \otimes 1$ is $\sum_i b_i \otimes (m_i \otimes 1) = \sum_i 1 \otimes (m_i \otimes b_i)$ in $B \otimes (M' \otimes B)$. So $\sum_i m_i \otimes b_i \otimes 1 = \sum_i m_i \otimes 1 \otimes b_i$. By @thm:flm-amitsur there is a unique $f(m) \in M'$ with $g(m \otimes 1) = f(m) \otimes 1$. The map $f$ is $A$-linear, because $g$ is. The $B$-linear maps $g$ and $f \otimes \operatorname{id}$ agree on all $m \otimes 1$, so they are equal.

*Part 2.* The map $\delta : N \to B \otimes N$, $\delta(n) = 1 \otimes n - \varphi(n \otimes 1)$, is $A$-linear with the kernel $M$. Consider the diagram with the rows
$$ 0 \to M \otimes B \to N \otimes B \xrightarrow{\delta \otimes \operatorname{id}} B \otimes N \otimes B , $$
$$ 0 \to N \xrightarrow{\iota} B \otimes N \xrightarrow{\partial} B \otimes B \otimes N , $$
where $\iota(n) = 1 \otimes n$ and $\partial(b \otimes n) = 1 \otimes b \otimes n - b \otimes 1 \otimes n$. The first row is exact, because $B$ is flat over $A$. The second row is the beginning of the Amitsur complex of the $A$-module $N$, with the factors in another order and another sign. So it is exact too. The vertical maps from the first row to the second are $\lambda$, $\varphi$ and $\varphi_{23}$.

The left square commutes: $\varphi(m \otimes b) = (1 \otimes b)\varphi(m \otimes 1) = 1 \otimes bm = \iota(\lambda(m \otimes b))$. For the right square let $\varphi(n \otimes c) = \sum_i b_i \otimes n_i$. Then
$$ \varphi_{23}(1 \otimes n \otimes c) = \sum_i 1 \otimes b_i \otimes n_i, \qquad \varphi_{23}\bigl(\varphi(n \otimes 1) \otimes c\bigr) = \varphi_{23}\varphi_{12}(n \otimes 1 \otimes c) = \sum_i b_i \otimes 1 \otimes n_i , $$
where the last equality is the cocycle condition. The difference is $\partial(\varphi(n \otimes c))$. So the right square commutes.

The maps $\varphi$ and $\varphi_{23}$ are bijective. Hence $\varphi$ maps the kernel of $\delta \otimes \operatorname{id}$ bijectively to the kernel of $\partial$. By the left square $\lambda$ is bijective. Finally
$$ \varphi\bigl(\lambda(m \otimes b) \otimes b'\bigr) = (b \otimes b')\varphi(m \otimes 1) = b \otimes b'm = (\operatorname{id} \otimes \lambda)\bigl(\varphi_M((m \otimes b) \otimes b')\bigr) , $$
so $\lambda$ is compatible with the descent data.
:::

This is **faithfully flat descent**: modules over $A$ are the same as modules over $B$ with a descent datum. The cocycle condition is necessary, as the case $B = A$ shows. There $\varphi$ is an automorphism of $N$, and @eq:flm-cocycle says $\varphi = \varphi^2$, so $\varphi = \operatorname{id}$. For $\varphi = -\operatorname{id}$ on $N = \mathbb{Z}$ we get $M = 0$, and $\lambda$ is not an isomorphism.

## Descent for schemes

If $N$ is a $B$-algebra and $\varphi$ an isomorphism of rings, then $M$ is a subring of $N$, and $\lambda$ is an isomorphism of $B$-algebras. So an affine scheme over $\operatorname{Spec} B$ with a descent datum comes from exactly one affine scheme over $\operatorname{Spec} A$. In the same way quasi-coherent sheaves descend along every faithfully flat quasi-compact morphism. We state this without proof [@grothendieck1971, Exposé VIII, Théorème 1.1]. For general schemes a descent datum need not come from a scheme over the base; see [@gortzwedhorn2010, Chapter 14].

Also properties descend. If a morphism has a good property after a faithfully flat base change, then often it has this property before. For "isomorphism" and "finite" see @exr:flm-isomorphism and @exr:flm-finite.

::: check chk:flm-descent
1. Let $x \in L$ for a field extension $L/K$, and suppose that $x \otimes 1 = 1 \otimes x$ in $L \otimes_K L$. Show that $x \in K$.
2. The map $\mathbb{Z} \to \mathbb{Q}$ is flat. For which modules $M$ is $M \to M \otimes \mathbb{Q}$ not injective? Where does the proof of @thm:flm-amitsur fail?
3. Let $B = A \times A$. What is a $B$-module, and what is a descent datum on it?
4. Let $\varphi$ be a descent datum on $N$, and let $\psi : N \to N$ be its pullback under the multiplication $B \otimes B \to B$. Show that $\psi = \operatorname{id}$.
:::
