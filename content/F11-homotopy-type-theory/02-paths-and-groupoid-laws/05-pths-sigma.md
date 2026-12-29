---
title: Paths in pairs and in products
---

A point of $\sum_{x : A} P(x)$ is a point $x$ of the base with a point $u$ of the fiber above it. A path between two such points should move the base point along a path $p$, and move the fiber point along a path over $p$. This section proves that this is exactly what a path in a $\Sigma$-type is, and computes transport in a family of function types.

## Paths in a type of pairs

Fix $P : A \to \mathcal{U}$ and write $S := \sum_{x : A} P(x)$. For $w, w' : S$ we name the type of the pairs of a path and a path over it:
$$\mathrm{Pair}(w, w') := \sum_{p : \mathrm{pr}_1(w) = \mathrm{pr}_1(w')} \mathrm{pr}_2(w) =^P_p \mathrm{pr}_2(w').$$

::: theorem thm:pths-sigma-paths (Paths in a Σ-type) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
For $w, w' : S$ there are maps $\mathrm{split} : (w = w') \to \mathrm{Pair}(w, w')$ and $\mathrm{pair}^{=} : \mathrm{Pair}(w, w') \to (w = w')$ that are inverse to each other up to paths. So $(w = w') \simeq \mathrm{Pair}(w, w')$. The map $\mathrm{split}$ is defined by $\mathrm{split}(\mathrm{refl}_w) := (\mathrm{refl}, \mathrm{refl})$, and $\mathrm{pair}^{=}(\mathrm{refl}_x, \mathrm{refl}_u) := \mathrm{refl}_{(x, u)}$.
:::

::: proof
*The map split.* We define $\mathrm{split}(e)$ for $e : w = w'$ by based path induction on $e$. For $e \equiv \mathrm{refl}_w$ we need an element of $\mathrm{Pair}(w, w)$. Its first part is $\mathrm{refl}_{\mathrm{pr}_1(w)}$. Its second part must have the type $(\mathrm{refl})_*(\mathrm{pr}_2(w)) = \mathrm{pr}_2(w)$, and this type is $\mathrm{pr}_2(w) = \mathrm{pr}_2(w)$ by the rule of transport. So $\mathrm{refl}_{\mathrm{pr}_2(w)}$ fits.

*The map pair.* By the eliminator of $\Sigma$ on $w$ and on $w'$ (@sec:mltt-pi-sigma) we may take $w \equiv (x, u)$ and $w' \equiv (y, v)$. By the eliminator of $\Sigma$ on the argument we may also take a pair $(p, q)$ with $p : x = y$ and $q : p_*(u) = v$. The goal is $(x, u) = (y, v)$, for all $y$, $p$, $v$ and $q$. By based path induction on $p$ we take $p \equiv \mathrm{refl}_x$. Then $q : u = v$. By based path induction on $q$ we take $q \equiv \mathrm{refl}_u$, and the goal is $(x, u) = (x, u)$. We set $\mathrm{pair}^{=}(\mathrm{refl}_x, \mathrm{refl}_u) := \mathrm{refl}_{(x, u)}$.

*First composite.* We show $\mathrm{pair}^{=}(\mathrm{split}(e)) = e$ for $e : w = w'$. By based path induction on $e$, the goal is $\mathrm{pair}^{=}(\mathrm{refl}, \mathrm{refl}) = \mathrm{refl}_w$, for every $w : S$. The term $\mathrm{pair}^{=}$ computes only on pairs, so we use the eliminator of $\Sigma$ on $w$ and take $w \equiv (x, u)$. Then the left side is $\mathrm{refl}_{(x, u)}$ by definition, and $\mathrm{refl}$ proves the goal.

*Second composite.* We show $\mathrm{split}(\mathrm{pair}^{=}(r)) = r$ for $r : \mathrm{Pair}(w, w')$. As in the definition of $\mathrm{pair}^{=}$, we may take $w \equiv (x, u)$, $w' \equiv (y, v)$ and $r \equiv (p, q)$, and then $p \equiv \mathrm{refl}_x$ and $q \equiv \mathrm{refl}_u$. The left side is $\mathrm{split}(\mathrm{refl}_{(x, u)}) \equiv (\mathrm{refl}_x, \mathrm{refl}_u)$, which is the right side. So $\mathrm{refl}$ proves the goal.

So $\mathrm{pair}^{=}$ is a left inverse and a right inverse of $\mathrm{split}$, with the two families of paths built above. These are the data of @def:idty-equivalence.
:::

The first part of $\mathrm{split}(e)$ is $\mathrm{ap}_{\mathrm{pr}_1}(e)$ up to a path. This is one path induction on $e$. The proof never needed this formula, and so every composite computed.

A special case is the lift of a path. For $p : x = y$ and $u : P(x)$ the pair $(p, \mathrm{refl}_{p_*(u)})$ is an element of $\mathrm{Pair}((x, u), (y, p_*(u)))$. So
$$\mathrm{pair}^{=}(p, \mathrm{refl}_{p_*(u)}) : (x, u) = (y, p_*(u))$$
is a path in $S$ above $p$. Here above $p$ means that $\mathrm{ap}_{\mathrm{pr}_1}$ sends the path to $p$ up to a path. This follows from the formula above and $\mathrm{split}(\mathrm{pair}^{=}(p, q)) = (p, q)$. In the picture of @fig:pths-over, it is the curve from $u$ to $p_*(u)$.

::: example ex:pths-constant-pair (The pair (p, refl) in a constant family)
Let $P$ be the constant family with value $B$, so that $S$ is the product $A \times B$. Take $p : x = y$ and $b : B$. The lift of $p$ is a path $(x, b) = (y, p_*(b))$. Its end is not $(y, b)$ by definition, since $p_*(b)$ is stuck for a variable $p$, even though the family does not change. For $p \equiv \mathrm{refl}_x$ the end is $(x, b)$, since $(\mathrm{refl})_*(b) \equiv b$. @exr:pths-transport-const gives a path $p_*(b) = b$ for every $p$. With it, the pair of $p$ and this path is an element of $\mathrm{Pair}((x, b), (y, b))$, and $\mathrm{pair}^{=}$ gives a path $(x, b) = (y, b)$ above $p$.
:::

For a product the second part of a pair becomes a plain path, and $(a, b) = (a', b')$ is equivalent to $(a = a') \times (b = b')$. The two maps are $e \mapsto (\mathrm{ap}_{\mathrm{pr}_1}(e), \mathrm{ap}_{\mathrm{pr}_2}(e))$ and the pairing of two paths by induction on both. @exr:pths-product asks you to write out the proof.

## Transport in a family of functions

Let $P, Q : A \to \mathcal{U}$. The family $z \mapsto (P(z) \to Q(z))$ has functions in its fibers. To move $f : P(x) \to Q(x)$ along $p : x = y$, we can only take $v : P(y)$ back to $P(x)$, apply $f$, and move the result forward.

::: proposition prop:pths-transport-functions (Transport of a function) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $P, Q : A \to \mathcal{U}$, $p : x = y$ and $f : P(x) \to Q(x)$. Then there is a path in $P(y) \to Q(y)$
$$\mathrm{transport}^{z \mapsto P(z) \to Q(z)}(p, f) = \lambda v.\, \mathrm{transport}^Q\bigl(p, f(\mathrm{transport}^P(p^{-1}, v))\bigr).$$
:::

::: proof
By based path induction on $p$ we may take $p \equiv \mathrm{refl}_x$. The left side is $f$. On the right, $\mathrm{refl}^{-1} \equiv \mathrm{refl}$ and both transports compute, so the right side is $\lambda v.\, f(v)$. This is $f$ by the rule $\eta$ for functions. So $\mathrm{refl}_f$ proves the goal.
:::

The proof gives a path between two functions with no function extensionality, since the rule $\eta$ is judgmental.

::: check chk:pths-sigma
1. In @thm:pths-sigma-paths, what is $\mathrm{split}(\mathrm{refl}_{(x, u)})$?
2. Let $P$ be a family over $\mathbf{2}$ and $p := \mathrm{refl}_{0_{\mathbf{2}}}$. What is the type of the second part of an element of $\mathrm{Pair}((0_{\mathbf{2}}, u), (0_{\mathbf{2}}, v))$ whose first part is $p$?
3. In @prop:pths-transport-functions, take $Q$ to be the constant family with value $C$. Write the right side.
:::
