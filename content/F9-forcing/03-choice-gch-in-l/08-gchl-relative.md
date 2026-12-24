---
title: L with a subset of ω₁
---

If we add one set $A$ to $\mathbf{L}$, does the continuum hypothesis survive? If $A$ codes $\aleph_2$ many reals, it need not. So let $A$ be small: a subset of $\omega_1$. The class $\mathbf{L}[A]$ is a model of ZFC (@def:cstr-relative and @thm:cstr-l-of-a). Which powers does it have?

For the cardinals $\kappa \ge \omega_1$ the old proof works, since $A \subseteq \kappa$ stays in its place. The hard case is $\kappa = \omega$. A countable submodel cannot contain all of $\omega_1$. So the collapse cuts $A$ off, and we end in $L_\beta[A \cap \alpha]$ instead of $L_\beta[A]$. The way out is to count all pairs $(\alpha, \beta)$.

## Condensation with a parameter

Let $\sigma(z)$ be the following formula with one free variable $z$. It is the conjunction of a finite list of axioms of ZF without the power set axiom, and of "each set is in $L_\alpha[z]$ for some ordinal $\alpha$". The list is chosen as for $\sigma$ in @eq:cstr-sigma, now for the function $\alpha \mapsto L_\alpha[z]$. This function is absolute for transitive classes that contain $z$, by the proof of @thm:cstr-l-of-a. So we get two facts with the proofs of Section 2.6.

1. If $M$ is a transitive set, $z \in M$, and $\sigma(z)$ is true in $M$, then $M = L_\delta[z]$ for the limit ordinal $\delta = M \cap \mathbf{Ord}$.
2. If $\mathbf{V} = \mathbf{L}[A]$ for a set $A$ of ordinals, then for each ordinal $\alpha$ there is a limit ordinal $\delta > \alpha$ with $A \in L_\delta[A]$ such that $\sigma(A)$ is true in $L_\delta[A]$. This is the reflection of @lem:cstr-reflection for the stages $L_\alpha[A]$.

::: theorem thm:gchl-l-of-a (GCH with a subset of $\omega_1$)
Let $A \subseteq \omega_1$ and $\mathbf{V} = \mathbf{L}[A]$. Then $2^\kappa = \kappa^+$ for each infinite cardinal $\kappa$.
:::

::: proof
The axiom of choice is true (@thm:cstr-l-of-a).

*The case $\kappa \ge \omega_1$.* Let $B \subseteq \kappa$. Take $\delta > \kappa$ with $A, B \in L_\delta[A]$ and $\sigma(A)$ in $L_\delta[A]$. By @rem:lsk-downward-general there is $X \preccurlyeq L_\delta[A]$ with $\kappa \cup \{A, B\} \subseteq X$ and $|X| = \kappa$. Let $\pi : X \to M$ be the collapse. As $A$ and $B$ are subsets of $\kappa \subseteq X$, we have $\pi(A) = A$ and $\pi(B) = B$. So $\sigma(A)$ is true in $M$, and $M = L_\beta[A]$ by fact 1. Again $|\beta| = |M| = \kappa$, so $B \in L_{\kappa^+}[A]$. This set has the size $\kappa^+$, so $2^\kappa \le \kappa^+$.

*The case $\kappa = \omega$.* Let $x \subseteq \omega$. For each countable ordinal $\gamma > 0$ there is a function from $\omega$ onto $\gamma$. We choose one for each $\gamma$. These functions form a set, so there is an ordinal above all their orders of construction. By fact 2 there is $\delta > \omega_1$ such that $L_\delta[A]$ contains $x$, $A$ and all these functions, and such that $\sigma(A)$ is true in $L_\delta[A]$. Let $X \preccurlyeq L_\delta[A]$ be countable with $x, A \in X$.

As in @ex:gchl-collapse-omega-two, $\omega \subseteq X$, and each countable ordinal $\gamma \in X$ is a subset of $X$: some function from $\omega$ onto $\gamma$ is in $X$. So $X \cap \omega_1$ is a countable ordinal $\alpha$. Let $\pi : X \to M$ be the collapse. Then
$$ \pi(x) = x, \qquad \pi(A) = \{\pi(\gamma) : \gamma \in A \cap X\} = A \cap \alpha . $$
So the sentence $\sigma(A \cap \alpha)$ is true in $M$, and by fact 1 we have $M = L_\beta[A \cap \alpha]$ for a countable $\beta$. This shows
$$ \mathcal{P}(\omega) \subseteq \bigcup_{\alpha, \beta < \omega_1} L_\beta[A \cap \alpha] . $$ {#eq:gchl-pairs}
There are $\aleph_1 \cdot \aleph_1 = \aleph_1$ pairs $(\alpha, \beta)$ (@thm:crd-hessenberg), and each of the sets on the right is countable. So the union has at most $\aleph_1$ elements (@thm:crd-union-bound), and $2^{\aleph_0} = \aleph_1$.
:::

What about a larger set $A$? For $A \subseteq \omega_2$ the proof gives $2^\kappa = \kappa^+$ for $\kappa \ge \omega_2$. For $\kappa = \omega$ the pairs now contain subsets of countable ordinals, the images of $A$ under the collapse, and there may be too many of them. In fact CH can fail in $\mathbf{L}[A]$ for a set $A \subseteq \omega_2$: each model of ZFC with $\mathfrak{c} = \aleph_2$ has such a set $A$ that lists $\aleph_2$ reals.

## The ω₁ of L[a]

Now let $a$ be a real. It is a subset of $\omega$, and so of $\omega_1$. By the theorem, applied inside $\mathbf{L}[a]$, the model $\mathbf{L}[a]$ satisfies GCH. We compare its first uncountable ordinal with ours.

A function in $\mathbf{L}[a]$ from $\omega$ onto an ordinal is also a function in $\mathbf{V}$. So $\omega_1^{\mathbf{L}[a]} \le \omega_1$, as for $\mathbf{L}$ in @ex:cstr-cardinals. If $a$ knows more, then $\mathbf{L}[a]$ has more functions, and the ordinal $\omega_1^{\mathbf{L}[a]}$ can only grow.

::: example ex:gchl-omega-one-la (A real that makes an ordinal countable)
Let $\gamma$ be a countable infinite ordinal. Choose a bijection $f$ from $\omega$ onto $\gamma$, and let
$$ a = \{2^m 3^n : f(m) < f(n)\} . $$
In $\mathbf{L}[a]$ we find the relation $\{(m, n) : 2^m 3^n \in a\}$ on $\omega$. It is a well-order of type $\gamma$. The type of a well-order is absolute, so $\mathbf{L}[a]$ contains an isomorphism from this order to $\gamma$. So $\gamma$ is countable in $\mathbf{L}[a]$, and $\gamma < \omega_1^{\mathbf{L}[a]}$.

For each countable ordinal there is a real of this kind. Is there *one* real $a$ that works for all countable ordinals at the same time? Then $\omega_1^{\mathbf{L}[a]} = \omega_1$. Under $\mathbf{V} = \mathbf{L}$ each real works, for example $a = \emptyset$. If ZFC with an inaccessible cardinal is consistent, then ZFC does not prove that there is such a real.
:::

With a subset of $\omega_1$ in place of a real it is always possible. Choose a function $f_\gamma$ from $\omega$ onto each countable $\gamma > 0$, and let $A \subseteq \omega_1$ code all triples $(\gamma, n, f_\gamma(n))$ by one bijection between $\omega_1^3$ and $\omega_1$ that is in $\mathbf{L}$. Then $\mathbf{L}[A]$ is a model of GCH, and $\omega_1^{\mathbf{L}[A]} = \omega_1$.

If no real works, then something surprising follows: $\omega_1$ is an inaccessible cardinal in each $\mathbf{L}[a]$. @exr:gchl-omega-one-inaccessible proves it, and the proof uses GCH in $\mathbf{L}[a]$. So a statement about countable ordinals and reals has at least the strength of an inaccessible cardinal. Section 10.7 finds the same situation below a measurable cardinal, and Section 11.6 looks at the reals of $\mathbf{L}$ again.

::: check chk:gchl-relative
1. Where does the proof in the case $\kappa = \omega$ use that $A$ is a subset of $\omega_1$, and not of $\omega_2$?
2. For a real $a$, simplify @eq:gchl-pairs. Which stage of $\mathbf{L}[a]$ contains all its reals?
3. Is $\omega_1^{\mathbf{L}[a]}$ always a cardinal in $\mathbf{V}$?
4. Let $a$ and $b$ be reals with $b \in \mathbf{L}[a]$. Compare $\omega_1^{\mathbf{L}[a]}$ and $\omega_1^{\mathbf{L}[b]}$.
:::
