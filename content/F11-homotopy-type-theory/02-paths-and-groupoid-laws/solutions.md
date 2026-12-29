---
title: Solutions
---

## Check yourself

::: answer chk:pths-opening
1. Only the loop that runs once around and then once back shrinks. The other two loops run around the hole once and twice, and no deformation in the plane with the hole removes a turn.
2. The filling has the type $p \bullet q = r \bullet s$. Both sides are paths $a = d$, so $\alpha$ is a 2-path.
3. No. If the rules gave an element of $p = q$ for all $p$ and $q$, they would prove uniqueness of identity proofs. The groupoid model shows that they do not (@thm:idty-hofmann-streicher).
:::

::: answer chk:pths-concatenation
1. The first and the third compute. The term $p \bullet \mathrm{refl}_y$ computes to $p$, and $(p \bullet \mathrm{refl}_y)^{-1}$ computes to $p^{-1}$, which is stuck. The term $\mathrm{refl}_x \bullet p$ is stuck at once.
2. It is $\mathrm{refl}_{\mathrm{refl}_y}$. Its type must be $\mathrm{refl}_y \bullet \mathrm{refl}_y = \mathrm{refl}_y$, and the left side computes to $\mathrm{refl}_y$ by the rule $p \bullet \mathrm{refl} \equiv p$.
3. First $\mathrm{assoc}_{p, q, q^{-1}}^{-1}$, moved by $\mathrm{ap}$ of $t \mapsto t \bullet p^{-1}$, gives a path to $(p \bullet (q \bullet q^{-1})) \bullet p^{-1}$. Then the inverse law $q \bullet q^{-1} = \mathrm{refl}_y$, moved by $\mathrm{ap}$ of $t \mapsto (p \bullet t) \bullet p^{-1}$, gives a path to $(p \bullet \mathrm{refl}) \bullet p^{-1} \equiv p \bullet p^{-1}$. At last the inverse law for $p$ gives $\mathrm{refl}_x$. The laws are $\mathrm{assoc}$, the inverse law twice and the right unit law by definition.
:::

::: answer chk:pths-action
1. It is a loop $f(y) = f(y)$, since $\mathrm{ap}_f(p^{-1}) : f(y) = f(x)$ and $\mathrm{ap}_f(p) : f(x) = f(y)$.
2. $\mathrm{apd}_f(p) : \mathrm{transport}^P(p, f(x)) = f(y)$, a path in $B$. For a variable $p$ the left side does not compute to $f(x)$.
3. The path has the type $\mathrm{refl} \bullet \mathrm{ap}_g(p) = \mathrm{ap}_f(p) \bullet \mathrm{refl}$, that is, $\mathrm{refl} \bullet \mathrm{ap}_f(p) = \mathrm{ap}_f(p)$. It is a left unit law.
:::

::: answer chk:pths-transport
1. The result is $q$, by the computation rule of transport, $\mathrm{transport}^P(\mathrm{refl}_x, u) \equiv u$. It agrees with part 2 of @thm:pths-transport-paths, since $q \bullet \mathrm{refl}_x \equiv q$.
2. It is $\mathrm{transport}^P(p, u) = v$, a path in $B$. It is not $u = v$ by definition, but @exr:pths-transport-const gives a path $c : \mathrm{transport}^P(p, u) = u$, so the two types are equivalent. The maps $t \mapsto c^{-1} \bullet t$ and $t \mapsto c \bullet t$ go in the two directions, and $\mathrm{assoc}$, the inverse laws and $\mathrm{lu}$ show that each is a left and a right inverse of the other.
3. It gives $\mathrm{transport}^{z \mapsto z = z}(q, q) = (q^{-1} \bullet q) \bullet q$. With the inverse law and $\mathrm{lu}$, the right side is equal to $q$.
:::

::: answer chk:pths-sigma
1. $(\mathrm{refl}_x, \mathrm{refl}_u)$. The definition gives $(\mathrm{refl}_{\mathrm{pr}_1(x, u)}, \mathrm{refl}_{\mathrm{pr}_2(x, u)})$, and the projections compute on the pair.
2. The type $(\mathrm{refl})_*(u) = v$, which is $u = v$ in $P(0_{\mathbf{2}})$ by the rule of transport.
3. $\lambda v.\, \mathrm{transport}^{z \mapsto C}\bigl(p, f(\mathrm{transport}^P(p^{-1}, v))\bigr)$. The outer transport is in a constant family. It does not compute for a variable $p$, but @exr:pths-transport-const removes it up to a path.
:::

::: answer chk:pths-loops
1. $\Omega(f)(\mathrm{refl}_a) \equiv (\mathrm{refl}^{-1} \bullet \mathrm{ap}_f(\mathrm{refl}_a)) \bullet \mathrm{refl} \equiv \mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}_b$, here with $b \equiv f(a)$.
2. $\mathrm{refl}_p$, by the definition of the right whiskering.
3. Here $q \equiv r \equiv s \equiv \mathrm{refl}_a$ and $\beta \equiv \mathrm{refl}_{\mathrm{refl}_a}$. Then $\alpha \bullet_r \mathrm{refl}_a \equiv \alpha$ and $\mathrm{refl}_a \bullet_l \mathrm{refl} \equiv (\mathrm{refl} \bullet \mathrm{refl}) \bullet \mathrm{refl} \equiv \mathrm{refl}$, since $\mathrm{lu}_{\mathrm{refl}} \equiv \mathrm{refl}$. So $\alpha \star \mathrm{refl} \equiv \alpha \bullet \mathrm{refl} \equiv \alpha$.
:::

::: answer chk:pths-codes
1. $\mathrm{encode}(\mathrm{inl}(a_0), \mathrm{refl}) \equiv \mathrm{transport}^{\mathrm{code}}(\mathrm{refl}, c_0) \equiv c_0 \equiv \mathrm{refl}_{a_0}$, by the computation rule of transport.
2. $\mathrm{code}(4, 2) \equiv \mathrm{code}(3, 1) \equiv \mathrm{code}(2, 0) \equiv \mathbf{0}$, by the last clause twice and then the clause for $\mathrm{code}(\mathrm{succ}(m), 0)$.
3. The lemma has one base point $a_0$ and a family over $A$. For $\mathbb{N}$ the base point is $m$, so the lemma applies once for each $m$, with the family $\mathrm{code}(m, -)$ and the center $r(m)$.
:::

::: answer chk:pths-groupoid-models
1. Two: the elements that send $2$ to $3$ are $(2\,3)$ and $(1\,2\,3)$.
2. One component, since the action is transitive. The stabilizer of $0$ is $\{0\}$, so there is one arrow from $0$ to $0$.
3. The model reads $x = y$ as the set of arrows from $x$ to $y$, with only identity arrows above it. So $\ell = \ell$ has exactly one element, the identity of $\ell$.
:::

## Exercises

::: solution exr:pths-left-unit
We prove $\mathrm{refl}_x \bullet p = p$ for all $y$ and $p : x = y$. By based path induction on $p$ we take $y \equiv x$ and $p \equiv \mathrm{refl}_x$. The goal is then $\mathrm{refl}_x \bullet \mathrm{refl}_x = \mathrm{refl}_x$, and its left side computes to $\mathrm{refl}_x$ by the rule $q \bullet \mathrm{refl} \equiv q$. So $\mathrm{refl}_{\mathrm{refl}_x}$ proves the base case, and the path is $\mathrm{lu}_p$.

By the same rule $p \bullet \mathrm{refl}_y \equiv p$, so $\mathrm{refl}_x \bullet (p \bullet \mathrm{refl}_y) \equiv \mathrm{refl}_x \bullet p$ by definition, and then $\mathrm{lu}_p$ gives a path to $p$. Also $(\mathrm{refl}_x \bullet p) \bullet \mathrm{refl}_y \equiv \mathrm{refl}_x \bullet p$ by definition, so $\mathrm{refl}$ is the second path. The rule acts on the second path only.
:::

::: solution exr:pths-inverse-concat
We prove the statement for all $z$ and $q : y = z$. By based path induction on $q$ we take $q \equiv \mathrm{refl}_y$. The left side is $(p \bullet \mathrm{refl})^{-1} \equiv p^{-1}$. The right side is $\mathrm{refl}^{-1} \bullet p^{-1} \equiv \mathrm{refl} \bullet p^{-1}$. So $\mathrm{lu}_{p^{-1}}^{-1} : p^{-1} = \mathrm{refl} \bullet p^{-1}$ proves the base case, and $\mathrm{lu}$ is the correction path. An induction on $p$ helps less, since $\mathrm{refl} \bullet q$ is stuck.
:::

::: solution exr:pths-ap-const
By based path induction on $p$ we take $p \equiv \mathrm{refl}_x$. Then $\mathrm{ap}_{c_b}(\mathrm{refl}_x) \equiv \mathrm{refl}_{c_b(x)} \equiv \mathrm{refl}_b$, and $\mathrm{refl}$ proves the goal. For a variable $p$ the term $\mathrm{ap}_{c_b}(p)$ is stuck, since $\mathrm{ap}$ is defined by path induction and the eliminator computes only on $\mathrm{refl}$. So the path is not a judgmental equality.
:::

::: solution exr:pths-transport-const
1. By based path induction on $p$ we take $p \equiv \mathrm{refl}_x$. Then $\mathrm{transport}^P(\mathrm{refl}, b) \equiv b$, and we set $c_{\mathrm{refl}}(b) := \mathrm{refl}_b$.
2. By based path induction on $p$ we take $p \equiv \mathrm{refl}_x$. The left side is $\mathrm{apd}_f(\mathrm{refl}) \equiv \mathrm{refl}_{f(x)}$. The right side is $c_{\mathrm{refl}}(f(x)) \bullet \mathrm{ap}_f(\mathrm{refl}) \equiv \mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}$. So $\mathrm{refl}$ proves the goal.
:::

::: solution exr:pths-product
We prove the claim for all $w, w' : A \times B$, with $\mathrm{pr}_1(w) = \mathrm{pr}_1(w')$ and $\mathrm{pr}_2(w) = \mathrm{pr}_2(w')$ as the two factors. For pairs, the projections compute and give the types of the exercise.

1. The map $E(e) := (\mathrm{ap}_{\mathrm{pr}_1}(e), \mathrm{ap}_{\mathrm{pr}_2}(e))$.
2. The map $D$. By the eliminator of $\Sigma$ on $w$, $w'$ and the argument, we may take $w \equiv (a, b)$, $w' \equiv (a', b')$ and the pair $(s, t)$ with $s : a = a'$ and $t : b = b'$. By based path induction on $s$ and then on $t$ we take $s \equiv \mathrm{refl}_a$ and $t \equiv \mathrm{refl}_b$. We set $D(\mathrm{refl}_a, \mathrm{refl}_b) := \mathrm{refl}_{(a, b)}$.
3. $D(E(e)) = e$. By based path induction on $e$ we take $e \equiv \mathrm{refl}_w$. By the eliminator of $\Sigma$ on $w$ we take $w \equiv (a, b)$. Then $E(\mathrm{refl}) \equiv (\mathrm{refl}_a, \mathrm{refl}_b)$, and $D$ of this pair is $\mathrm{refl}_{(a, b)}$. So $\mathrm{refl}$ proves it.
4. $E(D(s, t)) = (s, t)$. With the same reductions as in step 2, $D(\mathrm{refl}, \mathrm{refl}) \equiv \mathrm{refl}$ and $E(\mathrm{refl}) \equiv (\mathrm{refl}, \mathrm{refl})$. So $\mathrm{refl}$ proves it.

So $D$ is a left inverse and a right inverse of $E$, with the families of steps 3 and 4. These are the data of @def:idty-equivalence.
:::

::: solution exr:pths-transport-fixed-end
By induction: we prove the claim for all $y$ and $p : x = y$, and take $p \equiv \mathrm{refl}_x$. The left side is $u$. The right side is $\mathrm{refl}^{-1} \bullet u \equiv \mathrm{refl} \bullet u$. So $\mathrm{lu}_u^{-1}$ proves it.

From part 1: take $g := c_b$, the constant map with value $b$. The family $z \mapsto f(z) = c_b(z)$ is $z \mapsto f(z) = b$, since $c_b(z) \equiv b$ under the $\lambda$. Part 1 gives a path from the transport to $(\mathrm{ap}_f(p)^{-1} \bullet u) \bullet \mathrm{ap}_{c_b}(p)$. Let $\kappa : \mathrm{ap}_{c_b}(p) = \mathrm{refl}_b$ be the path of @exr:pths-ap-const. The map $t \mapsto (\mathrm{ap}_f(p)^{-1} \bullet u) \bullet t$ sends $\kappa$ to a path to $(\mathrm{ap}_f(p)^{-1} \bullet u) \bullet \mathrm{refl} \equiv \mathrm{ap}_f(p)^{-1} \bullet u$. The composite of the two paths is the answer.
:::

::: solution exr:pths-transport-function-value
By induction: take $p \equiv \mathrm{refl}_x$. Then $F \equiv f$ and $p_*(u) \equiv u$, so both sides are $f(u)$, and $\mathrm{refl}$ proves it.

From the proposition: let $h$ be its path $F = \lambda v.\, p_*(f((p^{-1})_*(v)))$. The map $k \mapsto k(p_*(u))$ sends $h$ to a path $F(p_*(u)) = p_*(f((p^{-1})_*(p_*(u))))$, by the rule $\beta$. Part 2 of @prop:pths-transport-laws gives $(p^{-1})_*(p_*(u)) = u$, and the map $t \mapsto p_*(f(t))$ sends it to a path to $p_*(f(u))$. The composite of the two paths is the answer.
:::

::: solution exr:pths-over-concat
Let $\tau : (p \bullet q)_*(u) = q_*(p_*(u))$ be the path of part 1 of @prop:pths-transport-laws. Then
$$\bigl(\tau \bullet \mathrm{ap}_{q_*}(\alpha)\bigr) \bullet \beta : (p \bullet q)_*(u) = w,$$
since $\mathrm{ap}_{q_*}(\alpha) : q_*(p_*(u)) = q_*(v)$ and $\beta : q_*(v) = w$. For $p \equiv q \equiv \mathrm{refl}_x$, the proof of part 1 gives $\tau \equiv \mathrm{refl}$, and $q_* \equiv \lambda t.\, t \equiv \mathrm{id}$. So the element is $(\mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(\alpha)) \bullet \beta$, a path $u = w$. It is equal to $\alpha \bullet \beta$ by $\mathrm{lu}$ and @prop:pths-ap-laws part 4.
:::

::: solution exr:pths-loop-product
Take $a' := a$ and $b' := b$ in @exr:pths-product. Its map $E$ is an equivalence $((a, b) = (a, b)) \simeq (a = a) \times (b = b)$. Then $E(\mathrm{refl}_{(a, b)}) \equiv (\mathrm{ap}_{\mathrm{pr}_1}(\mathrm{refl}), \mathrm{ap}_{\mathrm{pr}_2}(\mathrm{refl})) \equiv (\mathrm{refl}_a, \mathrm{refl}_b)$. For loops $e$ and $e'$, part 1 of @prop:pths-ap-laws gives a path $\mathrm{ap}_{\mathrm{pr}_i}(e \bullet e') = \mathrm{ap}_{\mathrm{pr}_i}(e) \bullet \mathrm{ap}_{\mathrm{pr}_i}(e')$ for $i = 1, 2$. The map $D$ of @exr:pths-product, for the product $(a = a) \times (b = b)$, turns these two paths into a path between the two pairs.
:::

::: solution exr:pths-list-codes
1. The family is $\mathrm{code}$, defined by recursion on the first list and then on the second.
2. The center $r(l) : \mathrm{code}(l, l)$ is defined by recursion on $l$: $r(\mathrm{nil}) := \star$ and $r(\mathrm{cons}(a, l)) := (\mathrm{refl}_a, r(l))$.
3. Define $\mathrm{decode}(l, l', c) : l = l'$ by induction on $l$ and then on $l'$. For two empty lists, take $\mathrm{refl}_{\mathrm{nil}}$. In the mixed cases $c : \mathbf{0}$. For $\mathrm{cons}(a, l)$ and $\mathrm{cons}(a', l')$, write $c \equiv (e, d)$ by the eliminator of $\Sigma$, and take $e \equiv \mathrm{refl}_a$ by based path induction. Then set $\mathrm{decode} := \mathrm{ap}_{\mathrm{cons}(a, -)}(\mathrm{decode}(l, l', d))$.
4. (E1) is $\mathrm{decode}(l, l, r(l)) = \mathrm{refl}_l$, by induction on $l$. For $\mathrm{nil}$ it is $\mathrm{refl}$. For $\mathrm{cons}(a, l)$ the left side is $\mathrm{ap}_{\mathrm{cons}(a, -)}(\mathrm{decode}(l, l, r(l)))$, and $\mathrm{ap}$ of $\mathrm{ap}_{\mathrm{cons}(a, -)}$ on the induction hypothesis ends at $\mathrm{refl}$.
5. (E2) is $\mathrm{encode}_l(l', \mathrm{decode}(l, l', c)) = c$, by induction on $l$ for all $l'$ and $c$, then on $l'$. For two empty lists take $c \equiv \star$, and both sides are $\star$. The mixed cases use the eliminator of $\mathbf{0}$. For two lists $\mathrm{cons}(a, l)$ and $\mathrm{cons}(a, l')$ with $c \equiv (\mathrm{refl}_a, d)$, write $q := \mathrm{decode}(l, l', d)$. Part 3 of @prop:pths-transport-laws with $f := \mathrm{cons}(a, -)$ turns the left side into a transport along $q$ in the family $z \mapsto (a = a) \times \mathrm{code}(l, z)$. A transport in $z \mapsto C \times Q(z)$ sends $(c', w)$ to $(c', q_*(w))$, up to a path, by induction on $q$. So the left side is equal to $(\mathrm{refl}_a, \mathrm{encode}_l(l', q))$, and the induction hypothesis gives $(\mathrm{refl}_a, d)$.
6. @lem:pths-encode-decode gives $(l = l') \simeq \mathrm{code}(l, l')$. Since $\mathrm{code}(\mathrm{nil}, \mathrm{cons}(a, l)) \equiv \mathbf{0}$, a path $\mathrm{nil} = \mathrm{cons}(a, l)$ gives an element of $\mathbf{0}$.
:::

::: solution exr:pths-omega2-map
1. $\Omega(f)(q) \equiv (\mathrm{refl}^{-1} \bullet \mathrm{ap}_f(q)) \bullet \mathrm{refl} \equiv \mathrm{refl} \bullet \mathrm{ap}_f(q)$, and $\mathrm{lu}_{\mathrm{ap}_f(q)}$ is the path.
2. We prove the claim for all $b$ and $f_0 : f(a) = b$. By based path induction on $f_0$ we take $b \equiv f(a)$ and $f_0 \equiv \mathrm{refl}$. Then the left side is $\mathrm{refl} \bullet \mathrm{ap}_f(q \bullet q')$. By $\mathrm{lu}$ it is equal to $\mathrm{ap}_f(q \bullet q')$, by @prop:pths-ap-laws part 1 to $\mathrm{ap}_f(q) \bullet \mathrm{ap}_f(q')$, and by $\mathrm{lu}^{-1}$ in each factor to $(\mathrm{refl} \bullet \mathrm{ap}_f(q)) \bullet (\mathrm{refl} \bullet \mathrm{ap}_f(q'))$, which is the right side.
3. The pointed map $\Omega(f)$ has the second part $\varphi : f_0^{-1} \bullet f_0 = \mathrm{refl}_b$. So $\Omega^2(f)(\alpha) := (\varphi^{-1} \bullet \mathrm{ap}_{\Omega(f)}(\alpha)) \bullet \varphi$ for $\alpha : \mathrm{refl}_a = \mathrm{refl}_a$. Part 2 holds for every pointed map, so it holds for the pointed map $(\Omega(f), \varphi) : \Omega(A, a) \to \Omega(B, b)$. For this map it says $\Omega(\Omega(f))(\alpha \bullet \alpha') = \Omega(\Omega(f))(\alpha) \bullet \Omega(\Omega(f))(\alpha')$, which is the claim.
:::

::: solution exr:pths-interchange
The plan: four inductions on the 2-paths reduce the claim to a statement on $\mathrm{refl}_p \star \mathrm{refl}_r$. We state it for all paths $p$ and $r$ with free ends, and two more inductions make it compute.

By based path induction on $\alpha'$ we take $q' \equiv q$ and $\alpha' \equiv \mathrm{refl}_q$, and on $\beta'$ we take $s' \equiv s$ and $\beta' \equiv \mathrm{refl}_s$. By based path induction on $\alpha$ we take $q \equiv p$ and $\alpha \equiv \mathrm{refl}_p$, and on $\beta$ we take $s \equiv r$ and $\beta \equiv \mathrm{refl}_r$. Since $\mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}$, the goal is $\omega = \omega \bullet \omega$ with $\omega := \mathrm{refl}_p \star \mathrm{refl}_r$, that is,
$$\omega \equiv (\mathrm{refl}_p \bullet_r r) \bullet (p \bullet_l \mathrm{refl}_r).$$
The term $\omega$ is stuck for variable $p$ and $r$. So we prove the goal for all $b$, $c$, $p : a = b$ and $r : b = c$. This is the general form. By based path induction on $r$ we take $r \equiv \mathrm{refl}_b$, and then $\mathrm{refl}_p \bullet_r \mathrm{refl}_b \equiv \mathrm{refl}_p$. By based path induction on $p$ we take $p \equiv \mathrm{refl}_a$, and then $\mathrm{refl}_a \bullet_l \mathrm{refl}_{\mathrm{refl}_a} \equiv (\mathrm{lu}_{\mathrm{refl}} \bullet \mathrm{refl}) \bullet \mathrm{lu}_{\mathrm{refl}}^{-1} \equiv \mathrm{refl}$. So $\omega \equiv \mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}$, both sides of the goal are $\mathrm{refl}$, and $\mathrm{refl}$ proves it.

The order of the inductions matters: $\alpha'$ comes before $\alpha$, since the type of $\alpha'$ mentions $q$, and $r$ before $p$, since the type of $r$ mentions $b$.
:::

::: solution exr:pths-centralizers
The loop group at $x$ is $\{g : g x g^{-1} = x\} = \{g : g x = x g\}$, the centralizer $C_G(x)$, by @prop:pths-action-groupoid part 3. The components are the orbits, here the conjugacy classes. For $S_3$ the loop groups are $S_3$ at $e$, $\{e, (1\,2)\}$ at $(1\,2)$ and the other transpositions in the same way, and $\{e, (1\,2\,3), (1\,3\,2)\}$ at both 3-cycles, with $6$, $2$ and $3$ elements. Part 4 with $X = G$ gives the sum $|G| / |G| = 1$. For $S_4$ the centralizers have the orders $24 / 1 = 24$, $24 / 6 = 4$, $24 / 3 = 8$, $24 / 8 = 3$ and $24 / 6 = 4$. The sum is $\frac{1}{24} + \frac{1}{4} + \frac{1}{8} + \frac{1}{3} + \frac{1}{4} = \frac{1 + 6 + 3 + 8 + 6}{24} = 1$. The test TestMassFormula checks the same sum for $S_n$ with $n \le 4$.
:::

::: solution exr:pths-interchange-count
By @prop:pths-eckmann-hilton-sets each pair has $e = e'$ and $\ast = \circ$, and the operation is commutative and associative. Conversely, a commutative and associative operation with a unit satisfies $(ab)(cd) = (ac)(bd)$, so it gives a pair $(\ast, \ast)$. So the count is the number of commutative monoid structures on the set.

For $n = 1$ there is one. For $n = 2$ choose the unit $e$ in two ways, and call the other element $a$. Then only $a a$ is free, with the values $e$ or $a$. Both choices are associative and commutative: the first is the group of order 2, the second is $\{1, 0\}$ under multiplication. So the count is $2 \cdot 2 = 4$.

The program runs through all operations with a unit, $n \cdot n^{(n-1)^2}$ of them, and tests the interchange law on all pairs.

```go file=examples/F11/groupoids/groupoids.go region=interchange
// Interchange reports whether (a ∘ b) ∗ (c ∘ d) = (a ∗ c) ∘ (b ∗ d) for all a, b, c, d, with ∗ = star and
// ∘ = circ. The units of the two operations may differ.
func Interchange(star, circ Op) bool {
    n := len(star)
    for a := 0; a < n; a++ {
        for b := 0; b < n; b++ {
            for c := 0; c < n; c++ {
                for d := 0; d < n; d++ {
                    if star[circ[a][b]][circ[c][d]] != circ[star[a][c]][star[b][d]] {
                        return false
                    }
                }
            }
        }
    }
    return true
}

// InterchangePairs returns all pairs (star, circ) of operations with units on {0, ..., n-1} that satisfy the
// interchange law.
func InterchangePairs(n int) [][2]Op {
    ops := UnitalOps(n)
    var out [][2]Op
    for _, star := range ops {
        for _, circ := range ops {
            if Interchange(star, circ) {
                out = append(out, [2]Op{star, circ})
            }
        }
    }
    return out
}
```

It finds $1$, $4$ and $27$ pairs for $n = 1, 2, 3$, out of $1$, $16$ and $243^2$ pairs of operations with units. Its test checks that in each pair the units agree, the operations agree, and the operation is commutative and associative. For $n = 3$ the unit can be any of the three elements, and a permutation of the set moves one choice to another, so each unit has $27 / 3 = 9$ structures.
:::

::: solution exr:pths-pentagon-one
Let $\iota : \mathrm{ap}_{\mathrm{id}}(e) = e$ be the path of @prop:pths-ap-laws part 4, and let $\mu := \mathrm{lu}_{\mathrm{ap}_{\mathrm{id}}(e)} : \mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(e) = \mathrm{ap}_{\mathrm{id}}(e)$. Then $\iota^{-1} \bullet \mu^{-1} : e = \mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(e)$ proves the goal. With the computations in the proof of @prop:pths-pentagon, this gives the pentagon for $s \equiv \mathrm{refl}$, and so for all $s$ by the induction on $s$.

Based path induction (@thm:mltt-based-induction) proves statements of the form $\prod_{z : A} \prod_{s : y = z} C(z, s)$. The pentagon for one fixed $s$ is not of this form, since its end point $z$ is fixed. So we state the pentagon for all $z$ and $s$, with $p$, $q$ and $r$ fixed. This motive is well typed, because the types of $p$, $q$ and $r$ do not mention $z$.
:::

::: solution exr:pths-lean-eckmann-hilton
`EckmannHilton.mul_comm` takes the two unit hypotheses and the interchange law, and gives `Std.Commutative m₂`. Its field `comm` is the statement for all `a` and `b`.

```lean
import Mathlib.GroupTheory.EckmannHilton

example {X : Type} (m₁ m₂ : X → X → X) (e₁ e₂ : X)
    (h₁ : EckmannHilton.IsUnital m₁ e₁) (h₂ : EckmannHilton.IsUnital m₂ e₂)
    (distrib : ∀ a b c d, m₁ (m₂ a b) (m₂ c d) = m₂ (m₁ a c) (m₁ b d)) :
    ∀ a b, m₂ a b = m₂ b a := by
  intro a b
  exact (EckmannHilton.mul_comm h₁ h₂ distrib).comm a b
```

Each unit needs only `IsUnital` for its own operation: $e_1$ is a left and right unit of $m_1$, and $e_2$ of $m_2$. No hypothesis links the two units. The equality $e_1 = e_2$ is a consequence, `EckmannHilton.one`, and it matches the first step of the proof of @prop:pths-eckmann-hilton-sets. The proposition asks for a set, and Lean needs no such hypothesis: its equality is a proposition with proof irrelevance, so in Lean every type behaves as a set.
:::
