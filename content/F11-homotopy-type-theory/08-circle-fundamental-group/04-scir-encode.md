---
title: The loops of the circle
---

We now prove that the loops of the circle are the integers. The first proof is the encode-decode method of @def:pths-codes with the code family of @def:scir-cover. Encoding a path transports $\mathrm{zero}$ along it, and decoding an integer $z$ gives the power $\mathrm{loop}^z$. The second proof reads the result off @prop:scir-cover-contractible.

## Two lemmas

Many statements about the circle are propositions. For them, the value at $\mathrm{base}$ is enough.

::: lemma lem:scir-prop-induction (Induction into propositions) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Let $P : S^1 \to \mathcal{U}_j$ be a family of propositions and $b : P(\mathrm{base})$. There is $s : \prod_{x : S^1} P(x)$ with $s(\mathrm{base}) \equiv b$.
:::

::: proof
Circle induction (@def:hits-circle) needs $b$ and a path $\mathrm{transport}^P(\mathrm{loop}, b) = b$. Both sides are elements of the proposition $P(\mathrm{base})$, so there is such a path.
:::

The second lemma computes transport in $\mathrm{code}$ along a power of $\mathrm{loop}$. It uses the paths $\tau$ and $\tau'$ of @eq:scir-tau and the addition of @eq:scir-add.

::: lemma lem:scir-transport-powers (Transport along powers) {lean="none: Lean has no higher inductive types and no univalence, so this family has no counterpart there"}
For $z, w : \mathbb{Z}$ there is a path $\mathrm{transport}^{\mathrm{code}}(\mathrm{loop}^w, z) = z + w$.
:::

::: proof
Write $T(p, z) := \mathrm{transport}^{\mathrm{code}}(p, z)$. By part 1 of @prop:pths-transport-laws, $T(p \bullet q, z) = T(q, T(p, z))$. We use induction on $w$ for all $z$.

- $w \equiv \mathrm{zero}$: $T(\mathrm{refl}, z) \equiv z \equiv z + \mathrm{zero}$.
- $w \equiv \mathrm{pos}(0)$: $T(\mathrm{loop}, z) = \mathrm{succ}(z)$ by $\tau(z)$.
- $w \equiv \mathrm{pos}(n+1)$: $T(\mathrm{loop}^{\mathrm{pos}(n)} \bullet \mathrm{loop}, z) = T(\mathrm{loop}, T(\mathrm{loop}^{\mathrm{pos}(n)}, z))$. By the hypothesis and $\tau$ this is $\mathrm{succ}(z + \mathrm{pos}(n)) \equiv z + \mathrm{pos}(n+1)$.
- $w \equiv \mathrm{neg}(0)$: $T(\mathrm{loop}^{-1}, z) = \mathrm{pred}(z)$ by $\tau'(z)$.
- $w \equiv \mathrm{neg}(n+1)$: in the same way, $T(\mathrm{loop}^{\mathrm{neg}(n)} \bullet \mathrm{loop}^{-1}, z) = \mathrm{pred}(z + \mathrm{neg}(n)) \equiv z + \mathrm{neg}(n+1)$.
:::

## The encode-decode proof

The plan of the proof has four steps.

1. Define $\mathrm{decode}(x) : \mathrm{code}(x) \to (\mathrm{base} = x)$ by circle induction, with $z \mapsto \mathrm{loop}^z$ at $\mathrm{base}$.
2. Check (E1): $\mathrm{decode}(\mathrm{base}, \mathrm{zero})$ is $\mathrm{refl}$.
3. Check (E2) at $\mathrm{base}$ with @lem:scir-transport-powers, and extend it to all $x$ by @lem:scir-prop-induction, since $\mathrm{code}(x)$ is a set.
4. Conclude with @lem:pths-encode-decode.

::: theorem thm:scir-loops (The loops of the circle) {lean="none: Lean has no higher inductive types; the classical theorem is tied at thm:fgrp-circle of Volume G5"}
For each $x : S^1$ the map $\mathrm{encode}(x, -) : (\mathrm{base} = x) \to \mathrm{code}(x)$, $p \mapsto \mathrm{transport}^{\mathrm{code}}(p, \mathrm{zero})$, is an equivalence. At $x \equiv \mathrm{base}$ it is an equivalence
$$ \Omega(S^1, \mathrm{base}) \simeq \mathbb{Z}, $$
whose inverse sends $z$ to $\mathrm{loop}^z$. The proof uses the univalence axiom for $\mathcal{U}_0$ and function extensionality.
:::

::: proof
Step 1. Let $R(x) := \mathrm{code}(x) \to (\mathrm{base} = x)$, and let $d_0 : R(\mathrm{base})$ be $z \mapsto \mathrm{loop}^z$. For circle induction we need a path $\mathrm{transport}^R(\mathrm{loop}, d_0) = d_0$. By @prop:pths-transport-functions and part 2 of @thm:pths-transport-paths, $\mathrm{transport}^R(\mathrm{loop}, d_0)$ is equal to the function
$$ v \mapsto \mathrm{loop}^{\mathrm{transport}^{\mathrm{code}}(\mathrm{loop}^{-1}, v)} \bullet \mathrm{loop} . $$
For each $v : \mathbb{Z}$, apply $z \mapsto \mathrm{loop}^z \bullet \mathrm{loop}$ to $\tau'(v)$. This gives a path to $\mathrm{loop}^{\mathrm{pred}(v)} \bullet \mathrm{loop}$, and part 1 of @lem:scir-powers gives a path from there to $\mathrm{loop}^v$. Function extensionality turns these paths into a path of functions. Circle induction gives $\mathrm{decode} : \prod_{x : S^1} R(x)$ with $\mathrm{decode}(\mathrm{base}, z) \equiv \mathrm{loop}^z$.

Step 2. $\mathrm{decode}(\mathrm{base}, \mathrm{zero}) \equiv \mathrm{loop}^{\mathrm{zero}} \equiv \mathrm{refl}$. So (E1) holds by a judgement.

Step 3. First, each $\mathrm{code}(x)$ is a set. The family $x \mapsto \mathrm{isSet}(\mathrm{code}(x))$ is a family of propositions by part 5 of @thm:ntyp-closure. Its fiber over $\mathrm{base}$ is $\mathrm{isSet}(\mathbb{Z})$, and $\mathbb{Z}$ has decidable equality, so it is a set by @thm:ntyp-hedberg, as in @sec:ntyp-hedberg. @lem:scir-prop-induction gives the claim for all $x$.

Now let $Q(x) := \prod_{c : \mathrm{code}(x)} \mathrm{encode}(x, \mathrm{decode}(x, c)) = c$. Each path type in the set $\mathrm{code}(x)$ is a proposition, so $Q(x)$ is a proposition by part 4 of @thm:ntyp-closure. At $\mathrm{base}$, the claim is $\mathrm{transport}^{\mathrm{code}}(\mathrm{loop}^z, \mathrm{zero}) = z$ for each $z$. @lem:scir-transport-powers gives a path to $\mathrm{zero} + z$, and $\mathrm{zero} + z = z$ by @sec:scir-homotopy-groups. @lem:scir-prop-induction gives $Q(x)$ for all $x$. This is (E2).

Step 4. By @lem:pths-encode-decode, $\mathrm{encode}(x, -)$ is an equivalence with inverse $\mathrm{decode}(x, -)$. At $\mathrm{base}$ the inverse is $z \mapsto \mathrm{loop}^z$.

Univalence enters through $\mathrm{ua}(\mathrm{succ})$ in $\mathrm{code}$ and through $\tau$. Function extensionality enters in steps 1 and 3.
:::

The second proof needs no $\mathrm{decode}$. It uses the fundamental theorem of identity types.

::: proof
Second proof. Apply @thm:eqvt-fundamental-identity to the type $S^1$, the point $\mathrm{base}$, the family $\mathrm{code}$ and the element $\mathrm{zero} : \mathrm{code}(\mathrm{base})$. Its second statement, that $\sum_{x : S^1} \mathrm{code}(x)$ is contractible, is @prop:scir-cover-contractible. So the first statement holds: each family of maps $(\mathrm{base} = x) \to \mathrm{code}(x)$ that sends $\mathrm{refl}$ to $\mathrm{zero}$ is a family of equivalences. The maps $\mathrm{encode}(x, -)$ are such a family, since $\mathrm{transport}^{\mathrm{code}}(\mathrm{refl}, \mathrm{zero}) \equiv \mathrm{zero}$.

At $\mathrm{base}$, the map $z \mapsto \mathrm{loop}^z$ is a right inverse of $\mathrm{encode}(\mathrm{base}, -)$ by @lem:scir-transport-powers and $\mathrm{zero} + z = z$. A right inverse of an equivalence is its inverse.
:::

The two proofs share the code family and its transport. The first one checks paths over $\mathrm{loop}$ by hand. The second one moves this work into the flattening lemma and into the paths $c(z)$ of the line $L$.

::: example ex:scir-encode-steps (Encoding a loop)
Let $p := (\mathrm{loop} \bullet \mathrm{loop}) \bullet \mathrm{loop}^{-1}$. Part 1 of @prop:pths-transport-laws splits the transport into three steps:
$$ \begin{aligned} \mathrm{encode}(\mathrm{base}, p) &= T\bigl(\mathrm{loop}^{-1}, T(\mathrm{loop}, T(\mathrm{loop}, \mathrm{zero}))\bigr) \\ &= T\bigl(\mathrm{loop}^{-1}, T(\mathrm{loop}, \mathrm{pos}(0))\bigr) = T\bigl(\mathrm{loop}^{-1}, \mathrm{pos}(1)\bigr) = \mathrm{pos}(0) . \end{aligned} $$
Here $T(q, z) := \mathrm{transport}^{\mathrm{code}}(q, z)$. The first step splits the transport. The next two steps are $\tau(\mathrm{zero})$ and $\tau(\mathrm{pos}(0))$, and the last one is $\tau'(\mathrm{pos}(1))$ with $\mathrm{pred}(\mathrm{pos}(1)) \equiv \mathrm{pos}(0)$. So $p$ encodes to $1$, and by @thm:scir-loops $p = \mathrm{loop}^{\mathrm{pos}(0)} \equiv \mathrm{loop}$. @fig:scir-encode shows the lift of $p$ to the floors of the stair.
:::

::: figure fig:scir-encode {fig=f11-scir-encode width=0.85}
The lift of the loop $\mathrm{loop} \bullet \mathrm{loop} \bullet \mathrm{loop}^{-1}$ to the universal cover. The fiber over $\mathrm{base}$ is the column of integers. Each forward trip around the circle moves the point up one floor, and the backward trip moves it down. The lift starts at $0$ and stops at $1$, so the loop encodes to $1$.
:::

## The groups of the circle

::: corollary cor:scir-circle-groups (The homotopy groups of the circle) {lean="none: Lean has no higher inductive types; the classical theorem is tied at thm:fgrp-circle of Volume G5"}

1. The circle $S^1$ is a $1$-type.
2. The addition of @eq:scir-add makes $\mathbb{Z}$ a group with the unit $\mathrm{zero}$. The map $\lvert p \rvert_0 \mapsto \mathrm{encode}(\mathrm{base}, p)$ is an isomorphism of groups $\pi_1(S^1, \mathrm{base}) \cong \mathbb{Z}$, and it sends $\lvert \mathrm{loop} \rvert_0$ to $1 := \mathrm{pos}(0)$.
3. For each $k \ge 2$ the group $\pi_k(S^1, \mathrm{base})$ is trivial.

The proof uses the univalence axiom for $\mathcal{U}_0$ and function extensionality.
:::

::: proof
Part 1. By @lem:ntyp-loops-level at the level $0$, it is enough that $x = x$ is a set for each $x : S^1$. This is a family of propositions by part 5 of @thm:ntyp-closure. At $\mathrm{base}$, the type $\mathrm{base} = \mathrm{base}$ is equivalent to the set $\mathbb{Z}$ by @thm:scir-loops, so it is a set by part 2 of @thm:ntyp-closure. @lem:scir-prop-induction gives the claim for each $x$.

Part 2. The type $\mathrm{base} = \mathrm{base}$ is a set, so $\lvert \cdot \rvert_0$ is an equivalence onto $\pi_1(S^1, \mathrm{base})$ by @cor:trnc-of-ntype. Compose its inverse with $\mathrm{encode}(\mathrm{base}, -)$. This gives an equivalence $E : \pi_1(S^1, \mathrm{base}) \simeq \mathbb{Z}$ with the inverse $D(z) := \lvert \mathrm{loop}^z \rvert_0$. By part 2 of @lem:scir-powers and part 1 of @prop:scir-groups,
$$ D(z + w) = \lvert \mathrm{loop}^z \bullet \mathrm{loop}^w \rvert_0 = D(z) \cdot D(w), \qquad D(\mathrm{zero}) \equiv \lvert \mathrm{refl} \rvert_0 . $$
So $D$ is a bijection that takes $+$ to the product of the group $\pi_1(S^1, \mathrm{base})$. Each group law of $+$ follows from the law in $\pi_1(S^1, \mathrm{base})$. For example, $D((z + w) + u)$ and $D(z + (w + u))$ are both equal to $D(z) \cdot D(w) \cdot D(u)$, and $D$ is injective. The inverse of $z$ is $E(D(z)^{-1})$. So $(\mathbb{Z}, +, \mathrm{zero})$ is a group, and $D$ and $E$ are inverse isomorphisms. Finally $E(\lvert \mathrm{loop} \rvert_0) = \mathrm{transport}^{\mathrm{code}}(\mathrm{loop}, \mathrm{zero}) = \mathrm{succ}(\mathrm{zero}) \equiv \mathrm{pos}(0)$ by $\tau$.

Part 3. By part 1 and part 1 of @prop:scir-vanishing with $n = 1$.
:::

We did not prove the group laws of $+$ by arithmetic on $\mathbb{Z}$. They came from the groupoid laws of paths, through the bijection $D$. Induction on $z$ with part 3 of @lem:scir-powers gives $\mathrm{loop}^z \bullet \mathrm{loop}^w = \mathrm{loop}^w \bullet \mathrm{loop}^z$. Through $D$ this shows that $\pi_1(S^1, \mathrm{base})$ and $(\mathbb{Z}, +)$ are commutative.

::: check chk:scir-encode

1. Why does (E1) hold by a judgement here, while (E2) needs a proof?
2. In step 3 of the proof, why is it enough to check $Q(\mathrm{base})$?
3. Use @thm:scir-loops to decide whether $\mathrm{loop} \bullet \mathrm{loop}^{-1} \bullet \mathrm{loop}$ is equal to $\mathrm{loop}$.
:::
