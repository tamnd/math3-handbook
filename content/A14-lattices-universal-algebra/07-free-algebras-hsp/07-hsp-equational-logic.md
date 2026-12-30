---
title: Equational logic
---

In this section $X$ is a nonempty set disjoint from the symbols of $\mathcal{L}$, and $\Sigma \subseteq T(X)^2$. An endomorphism $\sigma$ of $T(X)$ is determined by the terms $\sigma(x)$ (@lem:hsp-term-universal). So $\sigma(t)$ is the result of putting $\sigma(x)$ in place of each variable $x$ of $t$.

::: definition def:hsp-derivation (Derivation) {lean="none: this book found no equational logic in Mathlib at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
A *derivation* from $\Sigma$ is a finite list of identities over $X$. Each of them is in $\Sigma$ or comes from earlier ones by one of five rules:

1. reflexivity: $t \approx t$, for each term $t$;
2. symmetry: from $s \approx t$, infer $t \approx s$;
3. transitivity: from $r \approx s$ and $s \approx t$, infer $r \approx t$;
4. replacement: from $s \approx t$, infer $F(u_1, \dots, u_{i - 1}, s, u_{i + 1}, \dots, u_n) \approx F(u_1, \dots, u_{i - 1}, t, u_{i + 1}, \dots, u_n)$, for each $n$-ary $F$, each $i \leq n$ and all terms $u_j$;
5. substitution: from $s \approx t$, infer $\sigma(s) \approx \sigma(t)$, for each endomorphism $\sigma$ of $T(X)$.

We write $\Sigma \vdash s \approx t$ when a derivation from $\Sigma$ ends with $s \approx t$, and $\theta^{\vdash}_\Sigma(X)$ for the set of these pairs.
:::

Burris and Sankappanavar state replacement for one occurrence of a subterm at any depth [@burrissankappanavar1981, Chapter II, Definitions 14.13 to 14.16, pp. 93-94]. Repeated use of rule 4 gives their rule.

::: definition def:hsp-fully-invariant (Fully invariant congruence) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
A congruence $\theta$ of an algebra $A$ is **fully invariant** when $a \mathrel{\theta} b$ implies $\sigma(a) \mathrel{\theta} \sigma(b)$ for each endomorphism $\sigma$ of $A$.
:::

::: lemma lem:hsp-derivable (Derivable identities) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
$\theta^{\vdash}_\Sigma(X)$ is the least fully invariant congruence of $T(X)$ that contains $\Sigma$.
:::

::: proof
Two derivations, written one after the other, form one derivation. So rules 1 to 3 make $\theta^{\vdash}_\Sigma(X)$ an equivalence relation. Rule 4 says that the basic translations respect it, so it is a congruence by @lem:alc-one-place. Rule 5 makes it fully invariant. Let $\psi$ be a fully invariant congruence that contains $\Sigma$. By induction along a derivation, each of its lines is in $\psi$, since $\psi$ has the five closure properties. So $\theta^{\vdash}_\Sigma(X) \subseteq \psi$.
:::

::: theorem thm:hsp-completeness (Birkhoff's completeness theorem) {lean="none: this book found no equational logic in Mathlib at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
For all $s, t \in T(X)$, $\Sigma \vdash s \approx t$ exactly when $\operatorname{Mod} \Sigma \models s \approx t$. That is, $\theta^{\vdash}_\Sigma(X) = \theta_{\operatorname{Mod} \Sigma}(X)$.
:::

This is the **completeness of equational logic**.

::: proof
First, $\theta_{\mathcal{K}}(X)$ is a fully invariant congruence for each class $\mathcal{K}$. Let $(s, t) \in \theta_{\mathcal{K}}(X)$ and let $\sigma$ be an endomorphism. For $A \in \mathcal{K}$ and a homomorphism $h \colon T(X) \to A$, the map $h \circ \sigma$ is a homomorphism, so $h(\sigma(s)) = h(\sigma(t))$. So $(\sigma(s), \sigma(t)) \in \theta_{\mathcal{K}}(X)$. For $\mathcal{K} = \operatorname{Mod} \Sigma$ this congruence contains $\Sigma$, so $\theta^{\vdash}_\Sigma(X) \subseteq \theta_{\operatorname{Mod} \Sigma}(X)$ by @lem:hsp-derivable.

Conversely, let $B = T(X)/\theta^{\vdash}_\Sigma(X)$ with the natural map $\nu$. We show $B \in \operatorname{Mod} \Sigma$. Let $(u, v) \in \Sigma$ and let $h \colon T(X) \to B$ be a homomorphism. Let $Z$ be the finite set of the variables of $u$ and $v$. For each $z \in Z$ choose a term $\sigma(z)$ with $\nu(\sigma(z)) = h(z)$, and let $\sigma(x) = x$ for $x \notin Z$. Then $\nu \circ \sigma$ and $h$ agree on $Z$, so by induction on terms they agree on $u$ and $v$, also when $Z = \varnothing$. Rule 5 gives $(\sigma(u), \sigma(v)) \in \theta^{\vdash}_\Sigma(X)$, so $h(u) = \nu(\sigma(u)) = \nu(\sigma(v)) = h(v)$. Now let $\operatorname{Mod} \Sigma \models s \approx t$. Then $B \models s \approx t$, and $\nu$ is a homomorphism, so $\nu(s) = \nu(t)$. That is, $(s, t) \in \theta^{\vdash}_\Sigma(X)$.
:::

F2 proves the completeness of first-order logic (@thm:henk-completeness) with a model built from terms (@def:henk-term-model). Here the algebra $B$ is such a model. The proof above uses no theorem of F2 Chapter 7, and no choice beyond finitely many. F2 needs only two rules for equality, $t = t$ and the replacement of equals in a formula (@def:fnd-equality-rules), and derives symmetry and transitivity from them. Equational logic has no formulas other than identities, so it lists rules 2 to 4 itself, and rule 5 does the work of the rules for $\forall$.

::: example ex:hsp-group-derivation (A derivation in group theory)
We derive $(x^{-1})^{-1} \approx x$ from $\Sigma_{\mathrm{Grp}}$ of @ex:hsp-identities. Write $w = (x^{-1})^{-1}$.

1. $x1 \approx x$, in $\Sigma_{\mathrm{Grp}}$; then $w1 \approx w$ by substitution, and $w \approx w1$ by symmetry.
2. $x^{-1}x \approx 1$, in $\Sigma_{\mathrm{Grp}}$; then $1 \approx x^{-1}x$ by symmetry, and $w1 \approx w(x^{-1}x)$ by replacement.
3. $(xy)z \approx x(yz)$, in $\Sigma_{\mathrm{Grp}}$; then $(wx^{-1})x \approx w(x^{-1}x)$ by substitution, and $w(x^{-1}x) \approx (wx^{-1})x$ by symmetry.
4. From $x^{-1}x \approx 1$, substitution of $x^{-1}$ for $x$ gives $wx^{-1} \approx 1$, and replacement gives $(wx^{-1})x \approx 1x$.
5. $1x \approx x$, in $\Sigma_{\mathrm{Grp}}$.

Four uses of transitivity join the chain $w \approx w1 \approx w(x^{-1}x) \approx (wx^{-1})x \approx 1x \approx x$. So $\Sigma_{\mathrm{Grp}} \vdash w \approx x$, with $16$ lines.
:::

@fig:hsp-derivation draws this derivation as a chain of identities.

::: figure fig:hsp-derivation {fig=a14-hsp-derivation width=0.9}
The derivation of @ex:hsp-group-derivation as a chain. Each link names the rule that gives it, and the bottom row names the axioms that the links use.
:::

::: proposition prop:hsp-theories (Theories and varieties) {lean="none: this book found no varieties of algebras in Mathlib at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
1. A set $\Sigma \subseteq T(X_\omega)^2$ is an equational theory exactly when it is a fully invariant congruence of $T(X_\omega)$.
2. The fully invariant congruences of $T(X_\omega)$ form a closure system on $T(X_\omega)^2$, so a complete lattice under inclusion.
3. The maps $\mathcal{V} \mapsto \operatorname{Id} \mathcal{V}$ and $\Sigma \mapsto \operatorname{Mod} \Sigma$ are inverse bijections between the varieties and the fully invariant congruences of $T(X_\omega)$, and both reverse inclusion.
:::

::: proof
(1) The first paragraph of the last proof shows that $\operatorname{Id} \mathcal{K} = \theta_{\mathcal{K}}(X_\omega)$ is a fully invariant congruence. Conversely, if $\Sigma$ is one, then $\Sigma = \theta^{\vdash}_\Sigma(X_\omega)$ by @lem:hsp-derivable, and $\theta^{\vdash}_\Sigma(X_\omega) = \operatorname{Id} \operatorname{Mod} \Sigma$ by @thm:hsp-completeness.

(2) An intersection of fully invariant congruences is one, and $T(X_\omega)^2$ is one. Apply @thm:ltc-closure-correspondence (2) and (4).

(3) For a variety $\mathcal{V}$, $\operatorname{Mod} \operatorname{Id} \mathcal{V} = \mathcal{V}$ by @thm:hsp-birkhoff. For a fully invariant congruence $\Sigma$, $\operatorname{Id} \operatorname{Mod} \Sigma = \Sigma$ by the proof of (1). Both maps reverse inclusion by @prop:hsp-galois (2).
:::

So the varieties of $\mathcal{L}$, ordered by inclusion, behave like a complete lattice, dual to the lattice of (2). The meet of a family of varieties is their intersection, which is closed under $\mathsf{H}$, $\mathsf{S}$ and $\mathsf{P}$. The join is the variety generated by their union, the least variety that contains each member by @thm:hsp-tarski.

::: check chk:hsp-equational-logic

1. Derive $(xx)y \approx y(xx)$ from $\{xy \approx yx\}$ in the language with one binary symbol.
2. What is $\theta^{\vdash}_\varnothing(X)$? Which identities hold in all algebras of $\mathcal{L}$?
:::
