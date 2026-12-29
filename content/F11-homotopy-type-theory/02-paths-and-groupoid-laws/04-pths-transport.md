---
title: Transport and paths over a path
---

A family $P : A \to \mathcal{U}$ is a space over $A$, with the fiber $P(x)$ above each point $x$. [[transport-along-path|Transport]] moves an element of one fiber along a path in the base to another fiber (@def:idty-transport). We write $p_*(u)$ for $\mathrm{transport}^P(p, u)$ when $P$ is clear. The rule is $(\mathrm{refl}_x)_*(u) \equiv u$, and every law below follows from this rule by path induction.

## The laws of transport

::: proposition prop:pths-transport-laws (Laws of transport) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $P, Q : A \to \mathcal{U}$, $p : x = y$, $q : y = z$ and $u : P(x)$.

1. Along a composite:
$$\mathrm{transport}^P(p \bullet q, u) = \mathrm{transport}^P(q, \mathrm{transport}^P(p, u)).$$
2. Back and forth: for $v : P(y)$,
$$\begin{aligned} \mathrm{transport}^P(p^{-1}, \mathrm{transport}^P(p, u)) &= u, \\ \mathrm{transport}^P(p, \mathrm{transport}^P(p^{-1}, v)) &= v. \end{aligned}$$
3. In a composite family: for $f : B \to A$, $e : b = b'$ in $B$ and $w : P(f(b))$,
$$\mathrm{transport}^{P \circ f}(e, w) = \mathrm{transport}^{P}(\mathrm{ap}_f(e), w).$$
4. Along a family of maps: for $g : \prod_{x : A} \bigl(P(x) \to Q(x)\bigr)$,
$$\mathrm{transport}^Q(p, g(x, u)) = g(y, \mathrm{transport}^P(p, u)).$$
:::

::: proof
Parts 1 and 2 are in @prop:idty-transport. In part 1 we use based path induction on $q$. For $q \equiv \mathrm{refl}_y$ both sides compute to $p_*(u)$, since $p \bullet \mathrm{refl} \equiv p$, so $\mathrm{refl}$ proves it. In part 2, part 3 and part 4 we use path induction on $p$ or on $e$. In the second path of part 2 we prove the statement for all $v : P(y)$, since $y$ moves. For $\mathrm{refl}$, both sides compute to the same term: to $u$ and $v$ in part 2, since $\mathrm{refl}^{-1} \equiv \mathrm{refl}$. They compute to $w$ in part 3, since $\mathrm{ap}_f(\mathrm{refl}) \equiv \mathrm{refl}$, and to $g(x, u)$ in part 4. So $\mathrm{refl}$ proves each of them.
:::

By part 2, the map $p_* : P(x) \to P(y)$ has the two-sided inverse $(p^{-1})_*$. So it is an equivalence: the data of @def:idty-equivalence are $(p^{-1})_*$ as left inverse and as right inverse, with the two paths of part 2.

::: example ex:pths-vectors (Vectors along a path of lengths)
Fix a type $B$. Define $\mathrm{Vec} : \mathbb{N} \to \mathcal{U}$ by recursion: $\mathrm{Vec}(0) := \mathbf{1}$ and $\mathrm{Vec}(\mathrm{succ}(n)) := B \times \mathrm{Vec}(n)$. Define $\mathrm{add}(m, n)$ by recursion on $n$: $\mathrm{add}(m, 0) := m$ and $\mathrm{add}(m, \mathrm{succ}(n)) := \mathrm{succ}(\mathrm{add}(m, n))$. Then $\mathrm{add}(m, 0) \equiv m$, but $\mathrm{add}(0, n)$ is stuck for a variable $n$.

Induction on $n$ gives paths $z(n) : \mathrm{add}(0, n) = n$, with $z(0) := \mathrm{refl}_0$ and $z(\mathrm{succ}(n)) := \mathrm{ap}_{\mathrm{succ}}(z(n))$. So a vector $v : \mathrm{Vec}(\mathrm{add}(0, n))$ gives $z(n)_*(v) : \mathrm{Vec}(n)$. For a variable $n$ the two types are not judgmentally equal. So $v$ itself is not an element of $\mathrm{Vec}(n)$, and we transport it.

For a numeral the transport computes. For $n \equiv 2$ we have $\mathrm{add}(0, 2) \equiv 2$ and $z(2) \equiv \mathrm{ap}_{\mathrm{succ}}(\mathrm{ap}_{\mathrm{succ}}(\mathrm{refl}_0)) \equiv \mathrm{refl}_2$. So $z(2)_*(v) \equiv v$. For $\mathrm{succ}(n)$ part 3 gives $z(\mathrm{succ}(n))_*(v) = \mathrm{transport}^{\mathrm{Vec} \circ \mathrm{succ}}(z(n), v)$, a transport along the shorter path $z(n)$.
:::

## Paths over a path

::: definition def:pths-over (Path over a path) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $P : A \to \mathcal{U}$, $p : x = y$, $u : P(x)$ and $v : P(y)$. The type of the **paths over a path** $p$ from $u$ to $v$ is
$$u =^P_p v := \bigl(\mathrm{transport}^P(p, u) = v\bigr).$$
:::

Over $\mathrm{refl}_x$ we get $u =^P_{\mathrm{refl}} v \equiv (u = v)$, a plain path in the fiber. For $f : \prod_{x : A} P(x)$, the path $\mathrm{apd}_f(p)$ of @def:pths-apd is an element of $f(x) =^P_p f(y)$. So a dependent function sends a path in the base to a path over it. @exr:pths-over-concat composes a path over $p$ with a path over $q$ to a path over $p \bullet q$. @fig:pths-over draws a path over a path.

::: figure fig:pths-over {fig=f11-pths-over width=0.7}
A path over a path. The base $A$ is drawn at the bottom, with a path $p$ from $x$ to $y$. The fibers $P(x)$ and $P(y)$ stand above $x$ and $y$. Transport moves $u$ to $p_*(u)$ in $P(y)$. A path over $p$ from $u$ to $v$ is a path from $p_*(u)$ to $v$ in $P(y)$, drawn as one curve from $u$ to $v$.
:::

## Transport in families of paths

Many proofs need the transport of a path. The fiber of $z \mapsto f(z) = g(z)$ over $z$ is a type of paths, and transport conjugates.

::: theorem thm:pths-transport-paths (Transport in families of paths) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $f, g : A \to B$ and $p : x = y$ in $A$.

1. For $u : f(x) = g(x)$,
$$\mathrm{transport}^{z \mapsto f(z) = g(z)}(p, u) = \bigl(\mathrm{ap}_f(p)^{-1} \bullet u\bigr) \bullet \mathrm{ap}_g(p).$$
2. For $a : A$ and $q : a = x$, $\mathrm{transport}^{z \mapsto a = z}(p, q) \equiv q \bullet p$.
3. For $a : A$ and $q : x = a$, $\mathrm{transport}^{z \mapsto z = a}(p, q) = p^{-1} \bullet q$.
4. For $q : x = x$, $\mathrm{transport}^{z \mapsto z = z}(p, q) = (p^{-1} \bullet q) \bullet p$.
:::

::: proof
1. By based path induction on $p$ we may take $p \equiv \mathrm{refl}_x$. The left side is $u$. On the right, $\mathrm{ap}_f(\mathrm{refl}) \equiv \mathrm{refl}$, $\mathrm{refl}^{-1} \equiv \mathrm{refl}$ and $\mathrm{ap}_g(\mathrm{refl}) \equiv \mathrm{refl}$. So the right side is $(\mathrm{refl} \bullet u) \bullet \mathrm{refl} \equiv \mathrm{refl} \bullet u$. The path $\mathrm{lu}_u^{-1} : u = \mathrm{refl} \bullet u$ proves the goal.
2. Transport in $z \mapsto a = z$ is defined by based path induction on $p$, with the motive $z \mapsto a = z$ and the value $q$ at $\mathrm{refl}_x$ (@def:idty-transport). The concatenation $q \bullet p$ is defined by based path induction on $p$ with the same motive and the same value at $\mathrm{refl}_x$ (@def:pths-concatenation). So the two sides are the same term.
3. By based path induction on $p$, the left side is $q$ and the right side is $\mathrm{refl} \bullet q$. The path $\mathrm{lu}_q^{-1}$ proves the goal.
4. By based path induction on $p$, the left side is $q$ and the right side is $(\mathrm{refl} \bullet q) \bullet \mathrm{refl} \equiv \mathrm{refl} \bullet q$. Again $\mathrm{lu}_q^{-1}$ proves the goal.
:::

In part 1 the two bracketings differ by $\mathrm{assoc}$ for a variable $p$, and both compute to $\mathrm{refl} \bullet u$ at $\mathrm{refl}$. Part 2 is the only part that holds by definition, and later chapters often choose the family $z \mapsto a = z$ for this reason. @exr:pths-transport-fixed-end treats the family $z \mapsto f(z) = b$, which contains part 3.

Part 4 says that transport of a loop is conjugation, as in @fig:pths-conjugation. In the fundamental group of G5 the same conjugation gives the change of base point (@thm:fgrp-basepoint).

::: figure fig:pths-conjugation {fig=f11-pths-conjugation width=0.7}
Transport of a loop. A loop $q$ at $x$ and a path $p$ from $x$ to $y$. The loop $(p^{-1} \bullet q) \bullet p$ at $y$ goes back along $p$ to $x$, around $q$, and forth along $p$ to $y$.
:::

::: check chk:pths-transport
1. Let $q : a = x$ and $p : x = y$. Compute $\mathrm{transport}^{z \mapsto a = z}(p, q)$ when $p \equiv \mathrm{refl}_x$, and say which rule you use.
2. What is the type $u =^P_p v$ when $P$ is the constant family with value $B$?
3. Let $q : x = x$ be a loop and $p := q$. What does part 4 of @thm:pths-transport-paths give for the transport of $q$ along itself?
:::
