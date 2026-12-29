---
title: Pointed types and loop spaces
---

The loops at one point of a type form a type with a composition, and the loops between loops form another. In topology the second homotopy group of a space is commutative. This section proves the corresponding statement in type theory: any two 2-loops commute up to a 3-path.

## Pointed types and loop spaces

::: definition def:pths-pointed (Pointed types and pointed maps) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
A **pointed type** is a pair $(A, a)$ of a type $A : \mathcal{U}$ and a point $a : A$. The type of pointed types is $\mathcal{U}_\bullet := \sum_{A : \mathcal{U}} A$. A **pointed map** $(A, a) \to (B, b)$ is a pair $(f, f_0)$ of a function $f : A \to B$ and a path $f_0 : f(a) = b$.
:::

A pointed map keeps the base point up to a given path $f_0$, and $f_0$ is part of the data.

::: definition def:pths-loops (Loop spaces) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
The **loop space of a type** $A$ at $a$ is the pointed type
$$\Omega(A, a) := (a = a, \mathrm{refl}_a).$$
The iterated loop spaces are $\Omega^0(A, a) := (A, a)$ and $\Omega^{n+1}(A, a) := \Omega^n(\Omega(A, a))$. A pointed map $(f, f_0) : (A, a) \to (B, b)$ gives the pointed map $\Omega(f) : \Omega(A, a) \to \Omega(B, b)$ with
$$\Omega(f)(q) := \bigl(f_0^{-1} \bullet \mathrm{ap}_f(q)\bigr) \bullet f_0,$$
and with the path $\Omega(f)(\mathrm{refl}_a) \equiv f_0^{-1} \bullet f_0 = \mathrm{refl}_b$ of @thm:idty-groupoid as its second part.
:::

The points of $\Omega(A, a)$ are loops, and its base point is the loop that stands still. The second loop space $\Omega^2(A, a)$ is the type $\mathrm{refl}_a = \mathrm{refl}_a$ with the base point $\mathrm{refl}_{\mathrm{refl}_a}$. Its elements are 2-loops. Concatenation is an operation on $\Omega(A, a)$, with the unit $\mathrm{refl}_a$ and the inverse $q \mapsto q^{-1}$, and with the laws of @thm:idty-groupoid as paths.

The formula for $\Omega(f)$ moves the loop $\mathrm{ap}_f(q)$ from $f(a)$ to $b$ by the conjugation of @fig:pths-conjugation. For $f_0 \equiv \mathrm{refl}_b$ the formula gives $\Omega(f)(q) \equiv \mathrm{refl} \bullet \mathrm{ap}_f(q)$, which is $\mathrm{ap}_f(q)$ only up to $\mathrm{lu}$.

## Whiskering

To compose 2-paths side by side we need two operations that put a 2-path next to a path. Let $a, b, c : A$.

::: definition def:pths-whiskering (Whiskering) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
1. Let $p, q : a = b$, $\alpha : p = q$ and $r : b = c$. The right **whiskering** $\alpha \bullet_r r : p \bullet r = q \bullet r$ is defined by based path induction on $r$, with $\alpha \bullet_r \mathrm{refl}_b := \alpha$.
2. Let $q : a = b$, $r, s : b = c$ and $\beta : r = s$. The left whiskering $q \bullet_l \beta : q \bullet r = q \bullet s$ is defined by based path induction on $q$, for all $r$, $s$ and $\beta$, with
$$\mathrm{refl}_a \bullet_l \beta := (\mathrm{lu}_r \bullet \beta) \bullet \mathrm{lu}_s^{-1}.$$
:::

The two cases differ because of the definition of $\bullet$. For the right whiskering the base case is well typed with no correction: $p \bullet \mathrm{refl} \equiv p$ and $q \bullet \mathrm{refl} \equiv q$, so $\alpha$ itself has the type $p \bullet \mathrm{refl} = q \bullet \mathrm{refl}$. For the left whiskering the base case needs a 2-path $\mathrm{refl} \bullet r = \mathrm{refl} \bullet s$. The paths $\mathrm{lu}_r$ and $\mathrm{lu}_s^{-1}$ are the correction paths at the two ends. When $r \equiv s \equiv \mathrm{refl}_a$, both corrections are $\mathrm{refl}$, since $\mathrm{lu}_{\mathrm{refl}} \equiv \mathrm{refl}$, and then
$$\mathrm{refl}_a \bullet_l \beta \equiv (\mathrm{refl} \bullet \beta) \bullet \mathrm{refl} \equiv \mathrm{refl} \bullet \beta.$$

## Two horizontal composites

Let $p, q : a = b$ and $r, s : b = c$, with $\alpha : p = q$ and $\beta : r = s$. There are two ways to go from $p \bullet r$ to $q \bullet s$: change $p$ first and then $r$, or change $r$ first and then $p$.
$$\alpha \star \beta := (\alpha \bullet_r r) \bullet (q \bullet_l \beta), \qquad \alpha \star' \beta := (p \bullet_l \beta) \bullet (\alpha \bullet_r s).$$

::: lemma lem:pths-interchange (The two horizontal composites agree) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
For $\alpha : p = q$ and $\beta : r = s$ as above, $\alpha \star \beta = \alpha \star' \beta$.
:::

::: proof
We use four inductions, each based. By induction on $\alpha$ we take $q \equiv p$ and $\alpha \equiv \mathrm{refl}_p$. By induction on $\beta$ we take $s \equiv r$ and $\beta \equiv \mathrm{refl}_r$. The goal is now
$$(\mathrm{refl}_p \bullet_r r) \bullet (p \bullet_l \mathrm{refl}_r) = (p \bullet_l \mathrm{refl}_r) \bullet (\mathrm{refl}_p \bullet_r r),$$
for all $c$ and $r : b = c$, and for all $b$ and $p : a = b$. By based path induction on $r$ we take $c \equiv b$ and $r \equiv \mathrm{refl}_b$. Then $\mathrm{refl}_p \bullet_r \mathrm{refl}_b \equiv \mathrm{refl}_p$. Write $W := p \bullet_l \mathrm{refl}_{\mathrm{refl}_b}$. The goal is $\mathrm{refl} \bullet W = W \bullet \mathrm{refl}$, and the right side is $W$. By based path induction on $p$ we take $b \equiv a$ and $p \equiv \mathrm{refl}_a$. Then
$$W \equiv (\mathrm{lu}_{\mathrm{refl}} \bullet \mathrm{refl}) \bullet \mathrm{lu}_{\mathrm{refl}}^{-1} \equiv (\mathrm{refl} \bullet \mathrm{refl}) \bullet \mathrm{refl} \equiv \mathrm{refl}.$$
So both sides are $\mathrm{refl}$, and $\mathrm{refl}$ proves the goal.
:::

## The Eckmann-Hilton argument

In $\Omega^2(A, a)$ all four paths $p, q, r, s$ are $\mathrm{refl}_a$. Then the horizontal composites become the two orders of the vertical composite, up to the unit law. @fig:pths-eckmann-hilton draws the steps.

::: theorem thm:pths-eckmann-hilton (Eckmann-Hilton) {lean="none: a synthetic statement on 2-loops; Mathlib has the algebraic form of this section as EckmannHilton.mul_comm"}
For $\alpha, \beta : \Omega^2(A, a)$ there is a path $\alpha \bullet \beta = \beta \bullet \alpha$.
:::

::: proof
Take $p \equiv q \equiv r \equiv s \equiv \mathrm{refl}_a$. We compute the two horizontal composites, and we name each place where a unit law of $\mathrm{refl}$ enters.

1. Right whiskering by $\mathrm{refl}$ computes by its definition: $\alpha \bullet_r \mathrm{refl}_a \equiv \alpha$ and $\beta$ is not touched.
2. Left whiskering by $\mathrm{refl}$ computes, since $\mathrm{lu}_{\mathrm{refl}} \equiv \mathrm{refl}$: $\mathrm{refl}_a \bullet_l \beta \equiv \mathrm{refl} \bullet \beta$.
3. So $\alpha \star \beta \equiv \alpha \bullet (\mathrm{refl} \bullet \beta)$ and $\alpha \star' \beta \equiv (\mathrm{refl} \bullet \beta) \bullet \alpha$.
4. The left unit law one level up is a 3-path $\mathrm{lu}_\beta : \mathrm{refl} \bullet \beta = \beta$ in the type $\mathrm{refl}_a = \mathrm{refl}_a$. It removes the leftover $\mathrm{refl}$.

Now chain the paths:
$$\alpha \bullet \beta = \alpha \bullet (\mathrm{refl} \bullet \beta) \equiv \alpha \star \beta = \alpha \star' \beta \equiv (\mathrm{refl} \bullet \beta) \bullet \alpha = \beta \bullet \alpha.$$
The first step is $\mathrm{ap}$ of $t \mapsto \alpha \bullet t$ on $\mathrm{lu}_\beta^{-1}$. The middle step is @lem:pths-interchange. The last step is $\mathrm{ap}$ of $t \mapsto t \bullet \alpha$ on $\mathrm{lu}_\beta$.
:::

::: figure fig:pths-eckmann-hilton {fig=f11-pths-eckmann-hilton width=1.0}
The steps that move $\alpha$ around $\beta$ in $\Omega^2(A, a)$. All sides are $\mathrm{refl}_a$, and composition goes from bottom to top. First $\alpha \bullet \beta$, then $\alpha \star \beta$ side by side, then $\alpha \star' \beta$ by @lem:pths-interchange, and at the end $\beta \bullet \alpha$.
:::

The proof needs $\Omega^2$: a loop has room in one direction only, and a 2-loop has a square with two directions. For each numeral $n \ge 2$ the pointed type $\Omega^n(A, a)$ computes to $\Omega^2(\Omega^{n-2}(A, a))$. So the same argument shows that its elements commute up to paths.

The algebra behind the proof is older than type theory. It needs two operations on a set with an interchange law, and units that may differ.

::: proposition prop:pths-eckmann-hilton-sets (Eckmann-Hilton for two operations on a set) {lean="none: Mathlib has the commutativity as EckmannHilton.mul_comm; no tie in math3-lean yet"}
Let $X$ be a set with two operations $\ast$ and $\circ$. Let $e$ be a two-sided unit of $\ast$, and $e'$ a two-sided unit of $\circ$. Suppose that
$$(a \circ b) \ast (c \circ d) = (a \ast c) \circ (b \ast d)$$
for all $a, b, c, d \in X$. Then $e = e'$, the two operations are equal, and they are commutative and associative.
:::

::: proof
First $e = e \ast e = (e \circ e') \ast (e' \circ e) = (e \ast e') \circ (e' \ast e) = e' \circ e' = e'$, by the units and the interchange law. Then $a \ast b = (a \circ e) \ast (e \circ b) = (a \ast e) \circ (e \ast b) = a \circ b$. So the two operations are one operation, and we write it as juxtaposition. Then $ab = (ea)(be) = (eb)(ae) = ba$ by the interchange law with $(a, b, c, d) := (e, a, b, e)$. At last $(ab)c = (ab)(ec) = (ae)(bc) = a(bc)$.
:::

In Mathlib, `EckmannHilton.mul_comm` covers only the commutativity, and the same file proves the other claims as `EckmannHilton.one`, `EckmannHilton.mul` and `EckmannHilton.mul_assoc`. The proof of @thm:pths-eckmann-hilton has $\bullet$ and $\star$ as the two operations. @exr:pths-interchange proves the interchange law for 2-paths, and @exr:pths-interchange-count counts the pairs of operations on small sets.

::: check chk:pths-loops
1. Let $(f, f_0) : (A, a) \to (B, b)$ be pointed with $f_0 \equiv \mathrm{refl}_b$. Compute $\Omega(f)(\mathrm{refl}_a)$.
2. Let $p : a = b$, $r : b = c$ and $\alpha := \mathrm{refl}_p$. What is $\mathrm{refl}_p \bullet_r r$ when $r \equiv \mathrm{refl}_b$?
3. In $\Omega^2(A, a)$, compute $\alpha \star \mathrm{refl}_{\mathrm{refl}_a}$ by the definitions.
:::
