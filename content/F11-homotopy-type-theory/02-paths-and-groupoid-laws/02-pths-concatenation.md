---
title: Concatenation and its laws
---

F7 defines two operations on paths, $\mathrm{trans}$ and $\mathrm{sym}$, and proves their laws (@prop:idty-trans, @prop:idty-symm, @thm:idty-groupoid). This section gives them the short names of homotopy type theory and looks at the laws one level higher. The exact definition matters, because it decides which laws hold by definition.

::: definition def:pths-concatenation (Concatenation and inverse) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $A$ be a type and $x, y, z : A$. For $p : x = y$ and $q : y = z$, the **path concatenation** $p \bullet q : x = z$ is $\mathrm{trans}(p, q)$ of @prop:idty-trans. It is defined by based path induction on $q$ (@thm:mltt-based-induction), with the computation rule
$$p \bullet \mathrm{refl}_y \equiv p.$$
For $p : x = y$, the inverse $p^{-1} : y = x$ is $\mathrm{sym}(p)$ of @prop:idty-symm. It is defined by path induction on $p$, with $\mathrm{refl}_x^{-1} \equiv \mathrm{refl}_x$.
:::

We read $p \bullet q$ as "first $p$, then $q$". This is the opposite of the order of composition of functions.

In particular $\mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}$. But $\mathrm{refl}_x \bullet q$ is stuck for a variable $q$, since the rule fires only when the second path is $\mathrm{refl}$.

::: pitfall pit:pths-book-concatenation (The book of 2013 has a different concatenation)
The book [@hottbook2013, Section 2.1] defines $p \bullet q$ by induction on both paths. Then only $\mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}$ holds by definition, and both unit laws need a path. Here the right unit law holds by definition, and the left one needs a path. In a formula that you copy from the book, a correction path for the right unit law is $\mathrm{refl}$ here. One for the left unit law stays. Some texts define $\bullet$ by induction on the first path. Then $\mathrm{refl} \bullet q \equiv q$, and the two unit laws change roles.
:::

The laws of @thm:idty-groupoid are paths. We give names to the two that we use most. The left unit law is a path
$$\mathrm{lu}_q : \mathrm{refl}_y \bullet q = q$$
for each $q : y = z$. It is defined by based path induction on $q$: for $q \equiv \mathrm{refl}_y$ the left side is $\mathrm{refl}_y \bullet \mathrm{refl}_y \equiv \mathrm{refl}_y$, and we set $\mathrm{lu}_{\mathrm{refl}_y} := \mathrm{refl}_{\mathrm{refl}_y}$. The associativity law is a path
$$\mathrm{assoc}_{p,q,r} : p \bullet (q \bullet r) = (p \bullet q) \bullet r$$
for $p : w = x$, $q : x = y$ and $r : y = z$. It is defined by based path induction on $r$. For $r \equiv \mathrm{refl}_y$ both sides are $p \bullet q$ by the computation rule, and we set $\mathrm{assoc}_{p,q,\mathrm{refl}_y} := \mathrm{refl}_{p \bullet q}$.

The other laws of @thm:idty-groupoid give paths $p \bullet p^{-1} = \mathrm{refl}_x$, $p^{-1} \bullet p = \mathrm{refl}_y$ and $(p^{-1})^{-1} = p$. Each is defined by path induction on $p$, with the value $\mathrm{refl}$ at $\mathrm{refl}$.

## Laws between laws

A law such as $\mathrm{assoc}$ is a path between paths, so we can ask for laws between such 2-paths. With four paths there are five ways to put the brackets, and $\mathrm{assoc}$ connects them in a pentagon. A chain of two $\mathrm{assoc}$ steps and a chain of three go between the same two corners, and the next result says that they are equal (@fig:pths-pentagon).

To state it we need $\mathrm{ap}$ of F7 (@prop:idty-ap): a function $F$ sends a path $e : u = u'$ to $\mathrm{ap}_F(e) : F(u) = F(u')$, with $\mathrm{ap}_F(\mathrm{refl}_u) \equiv \mathrm{refl}_{F(u)}$.

::: proposition prop:pths-pentagon (Pentagon) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $p : v = w$, $q : w = x$, $r : x = y$ and $s : y = z$. Write $L(u) := p \bullet u$ for $u : w = z$ and $R(t) := t \bullet s$ for $t : v = y$. Then the composite of the two steps
$$\mathrm{assoc}_{p, q, r \bullet s} \bullet \mathrm{assoc}_{p \bullet q, r, s}$$
is equal to the composite of the three steps
$$\bigl(\mathrm{ap}_L(\mathrm{assoc}_{q,r,s}) \bullet \mathrm{assoc}_{p, q \bullet r, s}\bigr) \bullet \mathrm{ap}_R(\mathrm{assoc}_{p,q,r}).$$
Both are 2-paths from $p \bullet (q \bullet (r \bullet s))$ to $((p \bullet q) \bullet r) \bullet s$.
:::

::: figure fig:pths-pentagon {fig=f11-pths-pentagon width=0.95}
The pentagon of @prop:pths-pentagon. The two steps along the top pass through $(p \bullet q) \bullet (r \bullet s)$. The three steps along the bottom pass through $p \bullet ((q \bullet r) \bullet s)$ and $(p \bullet (q \bullet r)) \bullet s$. Each arrow is one step of $\mathrm{assoc}$.
:::

The proof uses induction on two of the four paths. We do induction on $s$ first. Four of the five $\mathrm{assoc}$ steps have $s$ or $r \bullet s$ as their last path, and $\mathrm{assoc}$ computes when its last path is $\mathrm{refl}$. The fifth step, $\mathrm{assoc}_{p,q,r}$, needs the induction on $r$.

::: proof
Fix $p$ and $q$. We prove the statement for all $y$ and $r : x = y$, and for all $z$ and $s : y = z$. For fixed $y$ and $r$, based path induction on $s$ lets us take $z \equiv y$ and $s \equiv \mathrm{refl}_y$.

With $s \equiv \mathrm{refl}_y$ the two-step side computes as follows. First $r \bullet \mathrm{refl} \equiv r$, so its first step is $\mathrm{assoc}_{p,q,r}$. Its second step is $\mathrm{assoc}_{p \bullet q, r, \mathrm{refl}} \equiv \mathrm{refl}$. So the two-step side is $\mathrm{assoc}_{p,q,r} \bullet \mathrm{refl} \equiv \mathrm{assoc}_{p,q,r}$.

On the three-step side, $\mathrm{assoc}_{q,r,\mathrm{refl}} \equiv \mathrm{refl}$, so $\mathrm{ap}_L(\mathrm{refl}) \equiv \mathrm{refl}$. The middle step is $\mathrm{assoc}_{p, q \bullet r, \mathrm{refl}} \equiv \mathrm{refl}$. The function $R$ is now $\lambda t.\, t \bullet \mathrm{refl}$, and $t \bullet \mathrm{refl} \equiv t$ holds under the $\lambda$, so $R \equiv \mathrm{id}$. So the three-step side is $(\mathrm{refl} \bullet \mathrm{refl}) \bullet \mathrm{ap}_{\mathrm{id}}(\mathrm{assoc}_{p,q,r}) \equiv \mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(\mathrm{assoc}_{p,q,r})$.

The term $\mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(e)$ does not compute for a variable $e$. So we do a second induction. The remaining goal is a statement for all $y$ and $r : x = y$. By based path induction on $r$ we may take $y \equiv x$ and $r \equiv \mathrm{refl}_x$. Then $\mathrm{assoc}_{p,q,\mathrm{refl}} \equiv \mathrm{refl}_{p \bullet q}$. The two-step side is $\mathrm{refl}_{p \bullet q}$. The three-step side is $\mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(\mathrm{refl}) \equiv \mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}_{p \bullet q}$. So $\mathrm{refl}_{\mathrm{refl}_{p \bullet q}}$ proves the goal.
:::

@exr:pths-pentagon-one replaces the second induction by the laws $\mathrm{lu}$ and $\mathrm{ap}_{\mathrm{id}}(e) = e$.

## Cancellation

In a group, $g h = g k$ gives $h = k$. Paths have the same law, and the proof is one path induction.

::: proposition prop:pths-cancel (Cancellation) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $x, y, z$ be elements of a type $A$.

1. For $p : x = y$ and $q, r : y = z$, each $h : p \bullet q = p \bullet r$ gives a path $q = r$.
2. For $q, r : x = y$ and $p : y = z$, each $h : q \bullet p = r \bullet p$ gives a path $q = r$.
3. For $p : x = y$ and $q : y = x$, each $h : p \bullet q = \mathrm{refl}_x$ gives a path $q = p^{-1}$.
:::

::: proof
1. We prove the statement for all $y$ and $p : x = y$, and for all $q$, $r$ and $h$. By based path induction on $p$ we may take $p \equiv \mathrm{refl}_x$. Then $h : \mathrm{refl} \bullet q = \mathrm{refl} \bullet r$, and $(\mathrm{lu}_q^{-1} \bullet h) \bullet \mathrm{lu}_r : q = r$.
2. We prove the statement for all $z$ and $p : y = z$, with $q$ and $r$ fixed. By based path induction on $p$ we may take $p \equiv \mathrm{refl}_y$. Then $q \bullet \mathrm{refl} \equiv q$ and $r \bullet \mathrm{refl} \equiv r$, so $h$ itself has the type $q = r$. No correction path is needed.
3. By @thm:idty-groupoid there is a path $c : p \bullet p^{-1} = \mathrm{refl}_x$. Then $h \bullet c^{-1} : p \bullet q = p \bullet p^{-1}$, and part 1 gives $q = p^{-1}$.
:::

Parts 1 and 2 of the proof are not mirror images, and the reason is the definition of $\bullet$. In part 2 the induction makes the path $p$ disappear by computation. In part 1 it leaves $\mathrm{refl} \bullet q$, and $\mathrm{lu}$ has to remove it.

::: check chk:pths-concatenation
1. Which of these terms compute to a shorter term for a variable path $p : x = y$: $p \bullet \mathrm{refl}_y$, $\mathrm{refl}_x \bullet p$, $(p \bullet \mathrm{refl}_y)^{-1}$?
2. What is $\mathrm{lu}_{\mathrm{refl}_y}$, and why is it well typed?
3. For $p : x = y$ and $q : y = z$, describe a path $((p \bullet q) \bullet q^{-1}) \bullet p^{-1} = \mathrm{refl}_x$, and name the laws that it uses.
:::
