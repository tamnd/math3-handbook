---
title: The Hopf fibration
---

Now apply the construction of Hopf to the circle. The circle is a $0$-connected H-space by @prop:hfib-circle-h-space, and $S^2 \equiv \Sigma S^1$ by @def:hits-spheres. So we get a family of circles over the $2$-sphere, and its total space is $S^1 * S^1 \simeq S^3$. The long exact sequence then computes $\pi_2(S^2)$.

Fix these data for the section. Let $\mu$ be the product of @prop:hfib-circle-h-space, and let $H : S^2 \to \mathcal{U}_0$ be the family of @thm:hfib-hopf-construction for $(S^1, \mathrm{base}, \mu)$. Put $E := \sum_{x : S^2} H(x)$, pointed at $(\mathrm{N}, \mathrm{base})$, and let $p := \mathrm{pr}_1 : E \to S^2$, pointed by $\mathrm{refl}$. The family $H$, or the map $p$, is the **Hopf fibration of types**. Let $\varphi$ and $\psi$ be the maps of @prop:eqvt-fibre-projection between $\mathrm{fib}_p(\mathrm{N})$ and $H(\mathrm{N}) \equiv S^1$, and let $\delta$ be the map of @sec:hfib-fibres for $p$.

::: theorem thm:hfib-hopf (The Hopf fibration) {lean="none: Lean has no higher inductive types, and univalence is false in Lean, so this family of types has no counterpart there"}
With these data:

1. The map $\psi : S^1 \to \mathrm{fib}_p(\mathrm{N})$ is a pointed map, pointed by $\mathrm{refl}$, and an equivalence. So $S^1 \to E \to S^2$ is a fiber sequence with first map $u \mapsto (\mathrm{N}, u)$.
2. There is an equivalence $g : E \simeq S^3$, and $E$ is $2$-connected.
3. The map $d := \varphi \circ \delta : \Omega(S^2, \mathrm{N}) \to S^1$ sends $q$ to $\mathrm{transport}^H(\mathrm{refl} \bullet q, \mathrm{base})$. The connecting map $\partial_1 : \pi_2(S^2) \to \pi_1(\mathrm{fib}_p(\mathrm{N}))$ and the homomorphism
$$ \pi_1(d) = \pi_1(\varphi) \circ \partial_1 : \pi_2(S^2) \to \pi_1(S^1) $$
are isomorphisms of groups. So is the inverse map $\partial_1^{-1} \circ \pi_1(\psi) : \pi_1(S^1) \to \pi_2(S^2)$.

The proof uses the univalence axioms for $\mathcal{U}_0$ and $\mathcal{U}_1$, and function extensionality.
:::

::: proof
Part 1. The base point of $\mathrm{fib}_p(\mathrm{N})$ is $((\mathrm{N}, \mathrm{base}), \mathrm{refl})$, and $\psi(\mathrm{base}) \equiv ((\mathrm{N}, \mathrm{base}), \mathrm{refl})$. So $\psi$ is pointed by $\mathrm{refl}$. It is an equivalence by @prop:eqvt-fibre-projection, and $\mathrm{pr}_1(\psi(u)) \equiv (\mathrm{N}, u)$.

Part 2. The circle is $0$-connected by @cor:trnc-spheres. So its translations are equivalences, and part 2 of @thm:hfib-hopf-construction gives $E \simeq S^1 * S^1$. @cor:hits-join-circles gives $S^1 * S^1 \simeq S^3$, and $g$ is the composite. By @thm:trnc-join-connectivity with $n = m = 0$, the join $S^1 * S^1$ is $2$-connected. An equivalence $E \simeq S^1 * S^1$ gives an equivalence $\lVert E \rVert_2 \simeq \lVert S^1 * S^1 \rVert_2$ by @lem:trnc-functor, so $\lVert E \rVert_2$ is contractible as well.

Part 3. By definition $\delta(q) \equiv ((\mathrm{N}, \mathrm{base}), \mathrm{refl} \bullet q)$, and $\varphi$ transports the second entry along the path, so $d(q) \equiv \mathrm{transport}^H(\mathrm{refl} \bullet q, \mathrm{base})$. Since $\varphi(\psi(u)) \equiv u$, the map $\varphi$ is pointed by $\mathrm{refl}$, and it is an equivalence. Look at the part
$$ \pi_2(E) \to \pi_2(S^2) \xrightarrow{\ \partial_1\ } \pi_1(\mathrm{fib}_p(\mathrm{N})) \to \pi_1(E) $$
of the sequence of @thm:hfib-long-exact for $p$. The groups $\pi_2(E)$ and $\pi_1(E)$ are trivial by part 2 of the theorem and part 2 of @prop:scir-vanishing. So the kernel of $\partial_1$ is trivial, and a homomorphism with a trivial kernel is injective. The image of $\partial_1$ is the kernel of a map into a trivial group, so it is all of $\pi_1(\mathrm{fib}_p(\mathrm{N}))$. So $\partial_1$ is an isomorphism. The map $\pi_1(\varphi)$ is a bijection because $\varphi$ is a pointed equivalence, and a homomorphism by part 5 of @prop:scir-groups. The same part gives $\pi_1(\varphi \circ \delta) = \pi_1(\varphi) \circ \pi_1(\delta)$, and $\pi_1(\delta) \equiv \partial_1$. Last, $\pi_1(\psi)$ is the inverse of $\pi_1(\varphi)$, since $\varphi \circ \psi \equiv \mathrm{id}$.
:::

With part 2 of @cor:scir-circle-groups, the composite of $\pi_1(d)$ and the map $\lvert r \rvert_0 \mapsto \mathrm{encode}(\mathrm{base}, r)$ is an isomorphism $\pi_2(S^2) \cong \mathbb{Z}$. In words, a $2$-loop $q$ at $\mathrm{N}$ is a loop of loops. Transport in $H$ along each loop of the family moves the point $\mathrm{base}$ of the fiber, and these points form a loop in $S^1$. Its winding number is the integer of $q$.

::: corollary cor:hfib-sphere-groups (Groups of the 2-sphere) {lean="none: Lean has no higher inductive types, and univalence is false in Lean, so homotopy groups of types have no counterpart there"}

1. There is an isomorphism of groups $\pi_2(S^2, \mathrm{N}) \cong \mathbb{Z}$.
2. For each $k \ge 3$ there is an isomorphism of groups $\pi_k(S^2, \mathrm{N}) \cong \pi_k(S^3, \mathrm{N})$.

The proof uses the univalence axioms for $\mathcal{U}_0$ and $\mathcal{U}_1$, and function extensionality.
:::

::: proof
Part 1 is the composite above.

Part 2 has three steps. Let $k \ge 3$. Step 1 (exactness). Look at the part
$$ \pi_k(\mathrm{fib}_p(\mathrm{N})) \to \pi_k(E) \xrightarrow{\ \pi_k(p)\ } \pi_k(S^2) \xrightarrow{\ \partial_{k-1}\ } \pi_{k-1}(\mathrm{fib}_p(\mathrm{N})) $$
of the sequence for $p$. By part 1 of the theorem, $\pi_j(\mathrm{fib}_p(\mathrm{N})) \cong \pi_j(S^1)$, which is trivial for $j \ge 2$ by part 3 of @cor:scir-circle-groups. Here $j = k$ and $j = k - 1$ are at least $2$. So $\pi_k(p)$ has a trivial kernel and all of $\pi_k(S^2)$ as its image, and it is an isomorphism $\pi_k(E) \cong \pi_k(S^2)$.

Step 2 (the equivalence $g$). Point $S^3$ at $s := g(\mathrm{N}, \mathrm{base})$. Then $g$ is a pointed equivalence, pointed by $\mathrm{refl}$, so $\pi_k(g)$ is an isomorphism $\pi_k(E) \cong \pi_k(S^3, s)$.

Step 3 (moving the base point). For $x : S^3$ let $T(x) := \pi_k(S^3, x)$. Transport in $T$ along a path $s = x$ is a bijection, and a homomorphism by path induction. So we have a map $\tau$ from $s = \mathrm{N}$ to the type $I$ of isomorphisms $T(s) \cong T(\mathrm{N})$. The type $I$ is a set: it is a subtype of the functions between two sets, and the condition is a proposition (@thm:ntyp-closure). So $\tau$ factors through $\lVert s = \mathrm{N} \rVert_0$ by @prop:trnc-universal. That type is contractible: @thm:trnc-paths gives $\lVert s = \mathrm{N} \rVert_0 \simeq (\lvert s \rvert_1 = \lvert \mathrm{N} \rvert_1)$, and $\lVert S^3 \rVert_1$ is contractible because $S^3$ is $2$-connected (@cor:trnc-spheres, @lem:trnc-connected-lower). The value of the factored map at the center is an isomorphism $T(s) \cong T(\mathrm{N})$. The three steps compose to part 2.
:::

Step 3 gives a chosen isomorphism, not merely one. This matters when later chapters compute with it. For $k = 3$, part 2 reduces $\pi_3(S^2)$ to $\pi_3(S^3)$, which @sec:hfib-classical takes up again.

::: check chk:hfib-hopf

1. Which part of the long exact sequence shows that $\partial_1$ is surjective?
2. Why does the proof of part 2 of the corollary need $k \ge 3$?
3. In Step 3, why is it not enough to know that merely $s = \mathrm{N}$?
:::
