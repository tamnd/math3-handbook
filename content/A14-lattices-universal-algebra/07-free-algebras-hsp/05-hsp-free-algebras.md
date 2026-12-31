---
title: Free algebras of a class
---

::: definition def:hsp-free-algebra (Free algebra of a class) {lean="none: Mathlib has FreeGroup and FreeAbelianGroup at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Let $\mathcal{K}$ be a class and $X$ a nonempty set disjoint from the symbols of $\mathcal{L}$. Let
$$ \theta_{\mathcal{K}}(X) = \{ (s, t) \in T(X)^2 : \mathcal{K} \models s \approx t \} . $$
The algebra $F_{\mathcal{K}}(X) = T(X)/\theta_{\mathcal{K}}(X)$ is the **free algebra of the class** $\mathcal{K}$ over $X$. We write $\bar{t}$ for the class $t/\theta_{\mathcal{K}}(X)$, and $F_A(X)$ and $\theta_A(X)$ when $\mathcal{K} = \{A\}$.
:::

The relation $\theta_{\mathcal{K}}(X)$ is a subset of $T(X)^2$ by separation, so it is a set, although $\mathcal{K}$ may be a proper class. It is the intersection of the kernels of all homomorphisms $h \colon T(X) \to A$ with $A \in \mathcal{K}$. So it is a congruence, and for $\mathcal{K} = \varnothing$ it is $T(X)^2$. By definition, $\theta_{\mathcal{K}}(X_\omega) = \operatorname{Id} \mathcal{K}$. By @lem:hsp-identities-preserved, $\theta_{\mathsf{V}(\mathcal{K})}(X) = \theta_{\mathcal{K}}(X)$, so $F_{\mathsf{V}(\mathcal{K})}(X) = F_{\mathcal{K}}(X)$.

::: theorem thm:hsp-free-universal (The free algebra of a class) {lean="none: Mathlib has FreeGroup.lift for groups at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Let $\mathcal{K}$ be a class and $X$ a nonempty set as above.

1. $F_{\mathcal{K}}(X) \in \mathsf{SP}(\mathcal{K})$.
2. Let $A \in \mathsf{V}(\mathcal{K})$ and let $f \colon X \to A$ be a map. Exactly one homomorphism $g \colon F_{\mathcal{K}}(X) \to A$ has $g(\bar{x}) = f(x)$ for all $x \in X$.
3. If some member of $\mathcal{K}$ has at least two elements, then the map $x \mapsto \bar{x}$ is injective on $X$.
:::

::: proof
(1) Let $N = T(X)^2 \setminus \theta_{\mathcal{K}}(X)$. For each $p = (s, t) \in N$ there are $A \in \mathcal{K}$ and a homomorphism $h \colon T(X) \to A$ with $h(s) \ne h(t)$. Choose such a pair $(A_p, h_p)$ for each $p$, as in @rem:hsp-witnesses. By @prop:alc-product-universal there is a homomorphism $h \colon T(X) \to \prod_{p \in N} A_p$ with kernel $\bigcap_{p \in N} \ker h_p$. This intersection contains $\theta_{\mathcal{K}}(X)$, by the definition of $\theta_{\mathcal{K}}(X)$. It contains no $p \in N$, since $h_p$ separates the two terms of $p$. So $\ker h = \theta_{\mathcal{K}}(X)$, and by @thm:alc-isomorphism (1), $F_{\mathcal{K}}(X)$ is isomorphic to the subalgebra $h(T(X))$ of the product. When $N = \varnothing$, the product has one element.

(2) Let $k \colon T(X) \to A$ be the homomorphism that extends $f$ (@lem:hsp-term-universal). If $(s, t) \in \theta_{\mathcal{K}}(X)$, then $A \models s \approx t$ by @lem:hsp-identities-preserved, so $k(s) = k(t)$. Thus $\theta_{\mathcal{K}}(X) \subseteq \ker k$. By @lem:alc-factor-through there is a homomorphism $g$ with $g \circ \nu = k$, where $\nu$ is the natural map. Then $g(\bar{x}) = k(x) = f(x)$. If $g'$ is another such homomorphism, then $g \circ \nu$ and $g' \circ \nu$ agree on $X$. So they are equal by @lem:hsp-term-universal, and $g = g'$ since $\nu$ is onto.

(3) Let $x \ne y$ in $X$, and let $A \in \mathcal{K}$ have elements $a \ne b$. Let $h \colon T(X) \to A$ be the homomorphism with $h(x) = a$ and $h(z) = b$ for all $z \ne x$. Then $h(x) \ne h(y)$, so $(x, y) \notin \theta_{\mathcal{K}}(X)$.
:::

If each member of $\mathcal{K}$ has one element, then so does $F_{\mathcal{K}}(X)$, and the elements $\bar{x}$ coincide. Part (2) is the reason for the name: $F_{\mathcal{K}}(X)$ is free over $X$ for the class $\mathsf{V}(\mathcal{K})$, through the map $x \mapsto \bar{x}$. @fig:hsp-free shows this universal property.

::: figure fig:hsp-free {fig=a14-hsp-free width=0.6}
The universal property of @thm:hsp-free-universal. The map $f$ extends to $k$ on the term algebra. Since $A$ satisfies the identities of $\mathcal{K}$, the map $k$ factors through the natural map $\nu$ to $F_{\mathcal{K}}(X)$.
:::

::: proposition prop:hsp-free-identities (The free algebra holds the identities) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Let $\mathcal{K}$ be a class, $X$ a nonempty set as above, and $s, t \in T(X)$. These are equivalent:

(a) $\mathcal{K} \models s \approx t$;

(b) $\bar{s} = \bar{t}$ in $F_{\mathcal{K}}(X)$;

(c) $F_{\mathcal{K}}(X) \models s \approx t$.

If $X$ is infinite, then $\operatorname{Id} F_{\mathcal{K}}(X) = \operatorname{Id} \mathcal{K}$.
:::

::: proof
(a) and (b) are equivalent by the definition of $\theta_{\mathcal{K}}(X)$. (a) implies (c) by @thm:hsp-free-universal (1) and @lem:hsp-identities-preserved. (c) implies (b): apply the natural map $\nu \colon T(X) \to F_{\mathcal{K}}(X)$, which is a homomorphism.

Let $X$ be infinite. By @thm:hsp-free-universal (1) and @lem:hsp-identities-preserved, $\operatorname{Id} \mathcal{K} \subseteq \operatorname{Id} F_{\mathcal{K}}(X)$. Let $F_{\mathcal{K}}(X) \models s \approx t$ with $s, t \in T(X_n)$. Choose an injective map $\rho \colon X_n \to X$, with finitely many choices. By @lem:hsp-renaming, $F_{\mathcal{K}}(X) \models \bar\rho(s) \approx \bar\rho(t)$. So $\mathcal{K} \models \bar\rho(s) \approx \bar\rho(t)$ by (c) and (a), and $\mathcal{K} \models s \approx t$ by @lem:hsp-renaming again.
:::

::: example ex:hsp-free-groups (Free groups)
Let $\mathrm{Grp} = \operatorname{Mod} \Sigma_{\mathrm{Grp}}$ be the variety of the groups. Then $F_{\mathrm{Grp}}(X)$ is isomorphic to the free group on $X$ of @def:pres-free-group. Indeed, $F_{\mathrm{Grp}}(X)$ is a group by @thm:hsp-free-universal (1). Part (2) gives a homomorphism $g$ from $F_{\mathrm{Grp}}(X)$ to the free group with $g(\bar{x}) = x$. @thm:pres-universal gives a homomorphism $\varphi$ back with $\varphi(x) = \bar{x}$. The composite $g \circ \varphi$ fixes each $x$, so it is the identity by the uniqueness in @thm:pres-universal. The composite $\varphi \circ g$ fixes each $\bar{x}$, so it is the identity by the uniqueness in part (2).

The last claim of @prop:hsp-free-identities needs an infinite $X$. The reduced words in one letter $x$ are the powers $x^n$ with $n \in \mathbb{Z}$, so the free group on $\{x\}$ is abelian. By the isomorphism above, $F_{\mathrm{Grp}}(\{x\})$ is abelian too, so it satisfies $xy \approx yx$. The permutations $(1\,2)$ and $(2\,3)$ of $\{1, 2, 3\}$ do not commute, so $\mathrm{Grp}$ does not satisfy $xy \approx yx$.
:::

::: check chk:hsp-free-algebras

1. Let $\mathcal{K} = \{\mathbb{Z}/2\}$, the group, and $X = \{x\}$. How many elements has $F_{\mathcal{K}}(X)$?
2. Let $\mathcal{K} = \{\mathbf{2}\}$, the lattice, and $X = \{x, y\}$. List the elements of $F_{\mathcal{K}}(X)$.
:::
