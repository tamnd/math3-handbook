---
title: Paths in sums and in ℕ by codes
---

Path induction lets us use a path, but it does not tell us which paths there are. A family into a universe can show that a path type is empty, as in @prop:mltt-true-false. We want more: a full description of the path type. The method is to guess the identity type in advance, as a family of "codes" defined by recursion, and to prove that the guess is right. This section sets up the method in a fixed order of steps. Chapters 7, 8 and 10 use the same steps for truncations, the circle and the spheres.

## The method

::: definition def:pths-codes (Codes and the encode-decode method) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $A$ be a type and $a_0 : A$. A code family at $a_0$ consists of

1. a family $\mathrm{code} : A \to \mathcal{U}$,
2. a center $c_0 : \mathrm{code}(a_0)$,
3. a map $\mathrm{decode} : \prod_{x : A} \bigl(\mathrm{code}(x) \to (a_0 = x)\bigr)$.

The encode map is $\mathrm{encode}(x, p) := \mathrm{transport}^{\mathrm{code}}(p, c_0)$, for $x : A$ and $p : a_0 = x$. The **encode-decode method** proves the two conditions

- (E1) a path $\mathrm{decode}(a_0, c_0) = \mathrm{refl}_{a_0}$,
- (E2) a path $\mathrm{encode}(x, \mathrm{decode}(x, c)) = c$ for all $x : A$ and $c : \mathrm{code}(x)$,

and concludes with @lem:pths-encode-decode.
:::

We choose the family, the center and $\mathrm{decode}$. Then transport fixes $\mathrm{encode}$.

::: lemma lem:pths-encode-decode (Encode and decode are inverse) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
For a code family at $a_0$ with (E1) and (E2), the map $\mathrm{encode}(x, -) : (a_0 = x) \to \mathrm{code}(x)$ is an equivalence for each $x : A$, with $\mathrm{decode}(x, -)$ as left and right inverse.
:::

::: proof
First, $\mathrm{decode}(x, \mathrm{encode}(x, p)) = p$ for all $x$ and $p : a_0 = x$. By based path induction on $p$ we may take $x \equiv a_0$ and $p \equiv \mathrm{refl}_{a_0}$. Then $\mathrm{encode}(a_0, \mathrm{refl}) \equiv c_0$ by the rule of transport, and the goal is $\mathrm{decode}(a_0, c_0) = \mathrm{refl}_{a_0}$. This is (E1). Second, (E2) says that $\mathrm{decode}(x, -)$ is a right inverse. So $\mathrm{decode}(x, -)$ is a left and a right inverse, and these are the data of @def:idty-equivalence.
:::

The proof of the lemma uses only path induction on $p$, so the work of each application lies in (E1) and (E2). In each application below we follow the same six steps.

1. Define $\mathrm{code}$ by recursion on $x$, with a universe as the target (@sec:mltt-universes).
2. Choose $c_0$.
3. Define $\mathrm{decode}$ by induction on $x$, and inside each case by induction on $c$ when $c$ lies in an inductive type.
4. Prove (E1). Often it holds by $\mathrm{refl}$.
5. Prove (E2) by induction on $x$ and on $c$. Here the laws of transport (@prop:pths-transport-laws) compute $\mathrm{encode}$.
6. Read off the identity type from @lem:pths-encode-decode.

## Paths in a sum

::: theorem thm:pths-coproduct (Paths in a sum type) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $A, B : \mathcal{U}$ and $a_0 : A$. For $a : A$ and $b : B$,
$$\bigl(\mathrm{inl}(a_0) = \mathrm{inl}(a)\bigr) \simeq (a_0 = a), \qquad \bigl(\mathrm{inl}(a_0) = \mathrm{inr}(b)\bigr) \simeq \mathbf{0}.$$
In the same way, for $b_0 : B$ we have $(\mathrm{inr}(b_0) = \mathrm{inr}(b)) \simeq (b_0 = b)$ and $(\mathrm{inr}(b_0) = \mathrm{inl}(a)) \simeq \mathbf{0}$.
:::

::: proof
We follow the six steps, with $A + B$ in place of $A$ and $\mathrm{inl}(a_0)$ as the base point.

1. Define $\mathrm{code} : A + B \to \mathcal{U}$ by recursion on the sum (@sec:mltt-data): $\mathrm{code}(\mathrm{inl}(a)) := (a_0 = a)$ and $\mathrm{code}(\mathrm{inr}(b)) := \mathbf{0}$. Both values lie in $\mathcal{U}$, since $A : \mathcal{U}$.
2. The center is $c_0 := \mathrm{refl}_{a_0} : \mathrm{code}(\mathrm{inl}(a_0))$.
3. Define $\mathrm{decode}$ by induction on $x : A + B$. For $x \equiv \mathrm{inl}(a)$ and $c : a_0 = a$, set $\mathrm{decode}(\mathrm{inl}(a), c) := \mathrm{ap}_{\mathrm{inl}}(c)$. For $x \equiv \mathrm{inr}(b)$ we have $c : \mathbf{0}$, and the eliminator of $\mathbf{0}$ gives an element of any type.
4. (E1) holds by $\mathrm{refl}$: $\mathrm{decode}(\mathrm{inl}(a_0), \mathrm{refl}_{a_0}) \equiv \mathrm{ap}_{\mathrm{inl}}(\mathrm{refl}) \equiv \mathrm{refl}$.
5. For (E2) we use induction on $x$. For $x \equiv \mathrm{inl}(a)$ and $c : a_0 = a$, based path induction on $c$ lets us take $c \equiv \mathrm{refl}_{a_0}$. Then $\mathrm{encode}(\mathrm{inl}(a_0), \mathrm{decode}(\mathrm{inl}(a_0), \mathrm{refl})) \equiv \mathrm{encode}(\mathrm{inl}(a_0), \mathrm{refl}) \equiv \mathrm{refl}$, so $\mathrm{refl}$ proves it. For $x \equiv \mathrm{inr}(b)$ the code $c$ lies in $\mathbf{0}$, and the eliminator of $\mathbf{0}$ proves the goal.
6. @lem:pths-encode-decode gives $(\mathrm{inl}(a_0) = x) \simeq \mathrm{code}(x)$, and the two cases of $x$ are the two claims.

The statements for $\mathrm{inr}(b_0)$ follow by the same steps, with the roles of $\mathrm{inl}$ and $\mathrm{inr}$ exchanged.
:::

By @thm:pths-coproduct, $\mathrm{inl}(a) \ne \mathrm{inr}(b)$, and $\mathrm{ap}_{\mathrm{inl}}$ is an equivalence $(a_0 = a) \simeq (\mathrm{inl}(a_0) = \mathrm{inl}(a))$: it is $\mathrm{decode}$, and $\mathrm{encode}$ is its left and right inverse, with the two paths of the proof of @lem:pths-encode-decode.

## Paths in the natural numbers

For $\mathbb{N}$ the base point varies, so we define the codes for all pairs at once.

::: proposition prop:pths-nat-codes (Codes for the natural numbers) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Define $\mathrm{code} : \mathbb{N} \to \mathbb{N} \to \mathcal{U}$ by recursion on both arguments:
$$\mathrm{code}(0, 0) := \mathbf{1}, \quad \mathrm{code}(\mathrm{succ}(m), 0) := \mathbf{0}, \quad \mathrm{code}(0, \mathrm{succ}(n)) := \mathbf{0},$$
and $\mathrm{code}(\mathrm{succ}(m), \mathrm{succ}(n)) := \mathrm{code}(m, n)$. Then $(m = n) \simeq \mathrm{code}(m, n)$ for all $m, n : \mathbb{N}$. In particular $(\mathrm{succ}(m) = \mathrm{succ}(n)) \simeq (m = n)$ and $(0 = \mathrm{succ}(n)) \simeq \mathbf{0}$.
:::

::: proof
Fix $m$. We apply the method at $a_0 := m$ with the family $\mathrm{code}(m, -)$, and write $\mathrm{encode}_m(n, p) := \mathrm{transport}^{\mathrm{code}(m, -)}(p, r(m))$.

1. The family is $\mathrm{code}(m, -)$, defined above.
2. The center $r(m) : \mathrm{code}(m, m)$ is defined by induction on $m$: $r(0) := \star$ and $r(\mathrm{succ}(m)) := r(m)$. The second clause is well typed, since $\mathrm{code}(\mathrm{succ}(m), \mathrm{succ}(m)) \equiv \mathrm{code}(m, m)$.
3. Define $\mathrm{decode}(m, n, c) : m = n$ by induction on $m$ and then on $n$. Set $\mathrm{decode}(0, 0, c) := \mathrm{refl}_0$. In the two mixed cases $c : \mathbf{0}$, and the eliminator of $\mathbf{0}$ gives a value. Set $\mathrm{decode}(\mathrm{succ}(m), \mathrm{succ}(n), c) := \mathrm{ap}_{\mathrm{succ}}(\mathrm{decode}(m, n, c))$.
4. (E1) is a path $\mathrm{decode}(m, m, r(m)) = \mathrm{refl}_m$, by induction on $m$. For $0$ both sides are $\mathrm{refl}_0$. For $\mathrm{succ}(m)$ the left side is $\mathrm{ap}_{\mathrm{succ}}(\mathrm{decode}(m, m, r(m)))$. The induction hypothesis is a path $h : \mathrm{decode}(m, m, r(m)) = \mathrm{refl}_m$, and $\mathrm{ap}$ of $\mathrm{ap}_{\mathrm{succ}}$ on $h$ ends at $\mathrm{ap}_{\mathrm{succ}}(\mathrm{refl}_m) \equiv \mathrm{refl}_{\mathrm{succ}(m)}$.
5. (E2) is a path $\mathrm{encode}_m(n, \mathrm{decode}(m, n, c)) = c$ for all $n$ and $c$. We prove it by induction on $m$, with the statement for all $n$ and $c$ as the motive, and inside each case by induction on $n$. For $(0, 0)$ we have $c : \mathbf{1}$, and by induction on $\mathbf{1}$ we take $c \equiv \star$. The left side is $\mathrm{encode}_0(0, \mathrm{refl}_0) \equiv r(0) \equiv \star$. In the mixed cases $c : \mathbf{0}$, and the eliminator of $\mathbf{0}$ proves the goal. For $(\mathrm{succ}(m), \mathrm{succ}(n))$ write $q := \mathrm{decode}(m, n, c) : m = n$. Then
$$\begin{aligned} \mathrm{encode}_{\mathrm{succ}(m)}(\mathrm{succ}(n), \mathrm{ap}_{\mathrm{succ}}(q)) &\equiv \mathrm{transport}^{\mathrm{code}(\mathrm{succ}(m), -)}(\mathrm{ap}_{\mathrm{succ}}(q), r(m)) \\ &= \mathrm{transport}^{\mathrm{code}(\mathrm{succ}(m), \mathrm{succ}(-))}(q, r(m)) \\ &\equiv \mathrm{transport}^{\mathrm{code}(m, -)}(q, r(m)) \equiv \mathrm{encode}_m(n, q). \end{aligned}$$
The middle step is part 3 of @prop:pths-transport-laws with $f := \mathrm{succ}$. The next step holds because the two families agree by the last clause of $\mathrm{code}$, under the $\lambda$. The induction hypothesis for $m$ gives $\mathrm{encode}_m(n, q) = c$.
6. @lem:pths-encode-decode gives $(m = n) \simeq \mathrm{code}(m, n)$. For the special cases, $\mathrm{code}(\mathrm{succ}(m), \mathrm{succ}(n)) \equiv \mathrm{code}(m, n)$ and $\mathrm{code}(0, \mathrm{succ}(n)) \equiv \mathbf{0}$. For the first case, go from $\mathrm{succ}(m) = \mathrm{succ}(n)$ to $\mathrm{code}(m, n)$ by $\mathrm{encode}$, and then to $m = n$ by $\mathrm{decode}$. The map back is the $\mathrm{encode}$ of $m = n$, followed by the $\mathrm{decode}$ of $\mathrm{succ}(m) = \mathrm{succ}(n)$. In both composites each pair of $\mathrm{encode}$ and $\mathrm{decode}$ cancels up to a path, so the two maps are inverse to each other.
:::

::: example ex:pths-two-three (Codes show that 2 is not 3)
The code of the pair $(2, 3)$ computes in three steps: $\mathrm{code}(2, 3) \equiv \mathrm{code}(1, 2) \equiv \mathrm{code}(0, 1) \equiv \mathbf{0}$. So $\mathrm{encode}_2(3, -)$ is a function $(2 = 3) \to \mathbf{0}$. A type checker accepts this type because the target reduces. For the pair $(3, 3)$ the code computes to $\mathbf{1}$, so $3 = 3$ is equivalent to $\mathbf{1}$, and every path $3 = 3$ is equal to $\mathrm{refl}_3$. For $p : 3 = 3$ we have $p = \mathrm{decode}(3, 3, \mathrm{encode}_3(3, p))$, the code $\mathrm{encode}_3(3, p)$ is $\star$ up to a path, and $\mathrm{decode}(3, 3, \star) = \mathrm{refl}_3$ by (E1).
:::

The same holds for every $n$, since $\mathrm{code}(n, n) \simeq \mathbf{1}$ by induction on $n$. Chapter 5 proves it for every type with decidable equality.

::: check chk:pths-codes
1. In the proof of @thm:pths-coproduct, compute $\mathrm{encode}(\mathrm{inl}(a_0), \mathrm{refl}_{\mathrm{inl}(a_0)})$, and name the rule that you use.
2. Compute $\mathrm{code}(4, 2)$ in steps.
3. Why does the method for $\mathbb{N}$ fix $m$ before it uses @lem:pths-encode-decode?
:::
