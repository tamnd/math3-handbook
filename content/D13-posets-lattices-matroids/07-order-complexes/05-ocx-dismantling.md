---
title: Taking a poset apart
---

Some elements of a poset can be removed without a change of the count $\tilde{\chi}$ of its order complex. This section finds them, removes them one at a time, and studies the posets that shrink to one element in this way. Such posets also have a fixed point property for order-preserving maps.

Let $x$ be an element of a poset $P$. An *upper cover* of $x$ is an element $u$ with $x \lessdot u$, and a *lower cover* is an element $v$ with $v \lessdot x$. We call $x$ *removable* when it has exactly one upper cover or exactly one lower cover. Many authors call these elements irreducible [@gargantiniottina2020]. We avoid that word, because a join-irreducible element of a lattice (@def:dml-join-irreducible) has exactly one lower cover, and the two notions differ outside lattices.

The finite poset $P$ makes the condition simple. Each $z > x$ lies above an upper cover of $x$: take a maximal chain of the interval $[x, z]$, and its second element. So $x$ has exactly one upper cover $u$ if and only if the set $\{z \in P : z > x\}$ has the least element $u$. Then every $z > x$ satisfies $z \ge u$.

::: proposition prop:ocx-irreducible (Removing one element) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Let $x$ be a removable element of a finite poset $P$. Then
$$ \tilde{\chi}\bigl( \Delta(P) \bigr) = \tilde{\chi}\bigl( \Delta(P \setminus \{x\}) \bigr) . $$
:::

::: proof
First let $x$ have exactly one upper cover $u$. The faces of $\Delta(P)$ that do not contain $x$ are the faces of $\Delta(P \setminus \{x\})$. We show that the faces that contain $x$ add $0$ to $\tilde{\chi}$. Let $C$ be a chain with $x \in C$ and $u \notin C$. Each element of $C$ below $x$ is below $u$. Each element of $C$ above $x$ is above $u$, as shown before the proposition. So $C \cup \{u\}$ is a chain. The map $C \mapsto C \cup \{u\}$ is a bijection from the chains that contain $x$ and not $u$ onto the chains that contain both $x$ and $u$, with the inverse $D \mapsto D \setminus \{u\}$. The two chains of a pair have dimensions that differ by $1$, so their terms cancel.

If $x$ has exactly one lower cover, apply the first case to the dual poset. It has the same chains, so the same order complex.
:::

::: definition def:ocx-dismantlable (Dismantlable poset) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
A finite nonempty poset $P$ with $n$ elements is a **dismantlable poset** if its elements can be listed as $x_1, \dots, x_n$ as follows. For each $i < n$, the element $x_i$ is removable in the subposet $P \setminus \{x_1, \dots, x_{i-1}\}$.
:::

So a dismantlable poset can be taken apart down to the one element $x_n$, with a removable element at each step. A poset with one element is dismantlable. A poset with a greatest element $\hat{1}$ is dismantlable: remove first a maximal element of $P \setminus \{\hat{1}\}$, whose only upper cover is $\hat{1}$, and repeat. The *crown* with four elements $a, b < c, d$ and no other relations is not dismantlable, since each of its elements has two upper covers or two lower covers.

::: corollary cor:ocx-dismantlable-euler (A dismantlable poset counts zero) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
If $P$ is dismantlable, then $\tilde{\chi}(\Delta(P)) = 0$.
:::

::: proof
By @prop:ocx-irreducible, each step of the list keeps $\tilde{\chi}$. At the end one element is left, and a point has $\tilde{\chi} = 0$.
:::

So if the open interval $(s, t)$ of a poset is dismantlable, then $\mu(s, t) = 0$ by @thm:ocx-hall. The order complex of the four-element crown is a cycle with four segments, with $\tilde{\chi} = -1 + 4 - 4 = -1$. This is not $0$, so the corollary gives a second proof that the crown is not dismantlable.

::: example ex:ocx-dismantle (A poset with six elements taken apart)
Let $P$ have the elements $a$, $b$, $c$, $d$, $e$, $f$, with the covers $a, b \lessdot c$, $a, b \lessdot d$, $c, d \lessdot e$ and $d \lessdot f$. Its lower four elements form a crown, and $e$ lies above all of them. $P$ has no least and no greatest element, and no element is comparable to all others.

1. The element $f$ has the one lower cover $d$. Remove it.
2. Now $c$ has the one upper cover $e$. Remove it.
3. Now $a$ has the one upper cover $d$. Remove it, and then $b$ for the same reason.
4. The chain $d < e$ is left. Remove $e$, and $d$ is left.

So $P$ is dismantlable, with the list $f, c, a, b, e, d$, and $\tilde{\chi}(\Delta(P)) = 0$. The direct count agrees: $\Delta(P)$ has $6$ vertices, $11$ segments and $6$ triangles, and $-1 + 6 - 11 + 6 = 0$. @fig:ocx-dismantle shows the first steps. The crown in $P$ is not removed as a whole: the element $e$ above it makes $c$ removable.
:::

::: figure fig:ocx-dismantle {fig=d13-ocx-dismantle width=0.95}
The poset of @ex:ocx-dismantle and the first three steps of its dismantling, from left to right. In each picture the marked element is removable, and it is the next element to be removed.
:::

## Fixed points

A map $f : P \to P$ is *order-preserving* if $x \le y$ implies $f(x) \le f(y)$. A poset $P$ has the *fixed point property* if every order-preserving map $f : P \to P$ has a fixed point, an element $x$ with $f(x) = x$. A nonempty chain has it: start at the least element $x$, and note $x \le f(x) \le f(f(x)) \le \dots$, which stops at a fixed point. The crown does not have it (@exr:ocx-crown).

::: theorem thm:ocx-rival (Rival's fixed point theorem) {lean="none: Mathlib has order-preserving maps as `OrderHom` and fixed points of monotone maps on complete lattices, not this theorem; planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Every finite nonempty dismantlable poset has the fixed point property.
:::

::: proof
We use induction on the number of elements. A poset with one element has the property. Let $P$ have $n \ge 2$ elements, and let $x = x_1$ be the first element of a list as in @def:ocx-dismantlable. Then $Q = P \setminus \{x\}$ is dismantlable, with the list $x_2, \dots, x_n$. By induction, $Q$ has the fixed point property.

First let $x$ have exactly one upper cover $u$. Define $r : P \to Q$ by $r(x) = u$ and $r(y) = y$ for $y \ne x$. We show that $r$ is order-preserving. Let $y < z$. If neither is $x$, then $r(y) < r(z)$. If $y = x$, then $z \ge u$ by the remark before @prop:ocx-irreducible, so $r(y) = u \le z = r(z)$. If $z = x$, then $y < x < u$, so $r(y) = y < u = r(z)$.

Let $f : P \to P$ be order-preserving. The map $g : Q \to Q$, $g(y) = r(f(y))$, is order-preserving, so it has a fixed point $y \in Q$ with $r(f(y)) = y$. If $f(y) \ne x$, then $f(y) = r(f(y)) = y$, and $y$ is a fixed point of $f$. If $f(y) = x$, then $y = r(x) = u$, so $f(u) = x$. Since $x < u$, we get $f(x) \le f(u) = x$. Apply $f$ again and again:
$$ x \ge f(x) \ge f^2(x) \ge f^3(x) \ge \dots . $$
A finite poset has no infinite strictly decreasing chain, so $f^{k+1}(x) = f^k(x)$ for some $k$. Then $f^k(x)$ is a fixed point of $f$.

If $x$ has exactly one lower cover, apply the first case to the dual poset. It has the same order-preserving maps and the same fixed points, and the same list shows that it is dismantlable.
:::

The proof shows more than the statement: if $x$ is removable and $P \setminus \{x\}$ has the fixed point property, then so does $P$. The theorem is due to Rival [@rival1976]. We follow the statement in [@gargantiniottina2020]. The poset of @ex:ocx-dismantle therefore has the fixed point property. The program `examples/D13/ordercomplex` checks the theorem on all posets with at most six elements, with a search for maps without a fixed point.

::: check chk:ocx-dismantling

1. Which elements of the fence $a < b > c < d > e$ are removable?
2. Let $P$ have a least element. Show that $P$ is dismantlable.
3. In @ex:ocx-dismantle, list the six triangles of $\Delta(P)$.
:::
