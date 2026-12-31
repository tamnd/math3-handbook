---
title: Identities
---

::: definition def:hsp-identity (Identity) {lean="none: Mathlib has FirstOrder.Language.Theory.Model at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
An **identity** over $X$ is a pair $(s, t)$ of terms in $T(X)$, written $s \approx t$. An algebra $A$ *satisfies* it, written $A \models s \approx t$, when $h(s) = h(t)$ for every homomorphism $h \colon T(X) \to A$. A class satisfies $s \approx t$ when each member does.
:::

By @lem:hsp-term-universal, for $s, t \in T(X_n)$ the condition says $s^A = t^A$. The next lemma lets us move identities between sets of variables.

::: lemma lem:hsp-renaming (Renaming variables) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Let $\rho \colon Z \to X$ be injective, let $\bar\rho \colon T(Z) \to T(X)$ be the homomorphism that extends it, and let $s, t \in T(Z)$. Then $A \models s \approx t$ exactly when $A \models \bar\rho(s) \approx \bar\rho(t)$.
:::

::: proof
Suppose $A \models s \approx t$, and let $h \colon T(X) \to A$ be a homomorphism. Then $h \circ \bar\rho$ is a homomorphism on $T(Z)$, so $h(\bar\rho(s)) = h(\bar\rho(t))$. Conversely, let $g \colon T(Z) \to A$ be a homomorphism. Fix $a \in A$. Let $f(\rho(z)) = g(z)$ for $z \in Z$ and $f(x) = a$ for $x \notin \rho(Z)$, and let $h$ extend $f$. Then $h \circ \bar\rho$ agrees with $g$ on $Z$, so $g(s) = h(\bar\rho(s)) = h(\bar\rho(t)) = g(t)$.
:::

Each pair of terms over $X$ lies in $T(Z)$ for a finite nonempty $Z \subseteq X$. By the lemma, applied to the inclusion of $Z$ and to an injection of $Z$ into $X_\omega$, each identity is equivalent to one over $X_\omega$. So we collect identities over $X_\omega$. For a class $\mathcal{K}$, and a set $\Sigma \subseteq T(X)^2$ of identities over any set $X$ of variables, let
$$ \operatorname{Id} \mathcal{K} = \{ (s, t) \in T(X_\omega)^2 : \mathcal{K} \models s \approx t \}, \qquad \operatorname{Mod} \Sigma = \{ A : A \models s \approx t \text{ for all } (s, t) \in \Sigma \} . $$

::: definition def:hsp-equational-theory (Equational theory) {lean="none: Mathlib has FirstOrder.Language.Theory.Model at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
A set of identities of the form $\operatorname{Id} \mathcal{K}$ is an **equational theory**. A class of the form $\operatorname{Mod} \Sigma$ is an *equational class*.
:::

::: example ex:hsp-identities (Groups, lattices and the square of an element)
In the language $(\cdot, {}^{-1}, 1)$ let $\Sigma_{\mathrm{Grp}}$ be the set of the identities
$$ (xy)z \approx x(yz), \quad x1 \approx x, \quad 1x \approx x, \quad xx^{-1} \approx 1, \quad x^{-1}x \approx 1 . $$
Then $\operatorname{Mod} \Sigma_{\mathrm{Grp}}$ is the class of the groups. In the language $(\wedge, \vee)$, let $\Sigma_{\mathrm{Lat}}$ be the laws @eq:ltc-laws. By @thm:ltc-two-definitions, $\operatorname{Mod} \Sigma_{\mathrm{Lat}}$ is the class of the lattices. The ring axioms of @def:rng-ring are identities in the language $(+, \cdot, -, 0, 1)$.

Add $xx \approx 1$ to $\Sigma_{\mathrm{Grp}}$. In a model $G$, each element is its own inverse. So for $a, b \in G$, $ab = (ab)^{-1} = b^{-1}a^{-1} = ba$, and $G \models xy \approx yx$. The group $\mathbb{Z}/3$, written additively, does not satisfy $xx \approx 1$, which reads $x + x \approx 0$ there, since $1 + 1 = 2 \ne 0$.
:::

::: lemma lem:hsp-identities-preserved (Identities survive H, S and P) {lean="none: Mathlib has FirstOrder.Language.Theory.Model at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
The classes $\mathsf{H}(\mathcal{K})$, $\mathsf{S}(\mathcal{K})$ and $\mathsf{P}(\mathcal{K})$ satisfy each identity that $\mathcal{K}$ satisfies. Hence $\operatorname{Id} \mathcal{K} = \operatorname{Id} \mathsf{V}(\mathcal{K})$, and $\operatorname{Mod} \Sigma$ is a variety for each $\Sigma$.
:::

::: proof
Let $\mathcal{K} \models s \approx t$ with $s, t \in T(X)$. Let $s, t \in T(Z)$ with $Z \subseteq X$ finite and nonempty. Fix $z_0 \in Z$.

Let $g \colon A \to B$ be onto with $A \in \mathcal{K}$, and $h \colon T(X) \to B$ a homomorphism. For each of the finitely many $z \in Z$ choose $a_z$ with $g(a_z) = h(z)$, and let $a_x = a_{z_0}$ for $x \notin Z$. Let $k$ extend $x \mapsto a_x$. Then $g \circ k$ and $h$ agree on $Z$, so they agree on the subalgebra $T(Z)$ that $Z$ generates. So $h(s) = g(k(s)) = g(k(t)) = h(t)$.

Let $e \colon B \to A$ be an embedding with $A \in \mathcal{K}$. For each homomorphism $h \colon T(X) \to B$, the map $e \circ h$ is a homomorphism into $A$. So $e(h(s)) = e(h(t))$, and $h(s) = h(t)$ since $e$ is injective.

Let $\varphi \colon B \to \prod_{i \in I} A_i$ be an isomorphism with all $A_i \in \mathcal{K}$. For each $h$ and $i$, the map $\pi_i \circ \varphi \circ h$ is a homomorphism into $A_i$, so $\pi_i(\varphi(h(s))) = \pi_i(\varphi(h(t)))$. So $\varphi(h(s)) = \varphi(h(t))$, and $h(s) = h(t)$.

So $\operatorname{Id} \mathcal{K} \subseteq \operatorname{Id} \mathsf{HSP}(\mathcal{K})$. The other inclusion holds since $\mathcal{K} \subseteq \mathsf{HSP}(\mathcal{K})$. A class $\operatorname{Mod} \Sigma$ satisfies $\Sigma$, so the three operators keep it.
:::

The finitely many choices in the proof need no axiom of choice. Next, $\models$ is a relation between algebras and identities. It gives a polarity in the sense of @def:ltc-polarity, except that one side is a class. So we prove the parts of @thm:ltc-polarity that we need directly.

::: proposition prop:hsp-galois (Classes and identities) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
For classes $\mathcal{K}, \mathcal{K}'$ and sets $\Sigma, \Sigma' \subseteq T(X_\omega)^2$:

1. $\mathcal{K} \subseteq \operatorname{Mod} \Sigma$ exactly when $\Sigma \subseteq \operatorname{Id} \mathcal{K}$;
2. if $\mathcal{K} \subseteq \mathcal{K}'$, then $\operatorname{Id} \mathcal{K}' \subseteq \operatorname{Id} \mathcal{K}$; if $\Sigma \subseteq \Sigma'$, then $\operatorname{Mod} \Sigma' \subseteq \operatorname{Mod} \Sigma$;
3. $\mathcal{K} \subseteq \operatorname{Mod} \operatorname{Id} \mathcal{K}$ and $\Sigma \subseteq \operatorname{Id} \operatorname{Mod} \Sigma$;
4. $\operatorname{Id} \operatorname{Mod} \operatorname{Id} \mathcal{K} = \operatorname{Id} \mathcal{K}$ and $\operatorname{Mod} \operatorname{Id} \operatorname{Mod} \Sigma = \operatorname{Mod} \Sigma$;
5. a set $\Sigma$ is an equational theory exactly when $\operatorname{Id} \operatorname{Mod} \Sigma = \Sigma$, and a class $\mathcal{K}$ is an equational class exactly when $\operatorname{Mod} \operatorname{Id} \mathcal{K} = \mathcal{K}$.
:::

::: proof
Both sides of (1) say that each $A \in \mathcal{K}$ satisfies each identity in $\Sigma$. Part (2) follows from the definitions. Part (3) is (1) with $\Sigma = \operatorname{Id} \mathcal{K}$, and (1) with $\mathcal{K} = \operatorname{Mod} \Sigma$. For (4), (3) for the set $\operatorname{Id} \mathcal{K}$ gives $\subseteq$, and (3) and (2) give $\operatorname{Id} \operatorname{Mod} \operatorname{Id} \mathcal{K} \subseteq \operatorname{Id} \mathcal{K}$. The second equation has the same proof. In (5), if $\Sigma = \operatorname{Id} \mathcal{K}$ then (4) gives $\operatorname{Id} \operatorname{Mod} \Sigma = \Sigma$. Conversely, $\Sigma = \operatorname{Id}(\operatorname{Mod} \Sigma)$ has the form $\operatorname{Id} \mathcal{K}$. The proof for classes is the same.
:::

Let $\mathrm{Ab}$ be the class of the abelian groups, and $\mathcal{E} = \operatorname{Mod}(\Sigma_{\mathrm{Grp}} \cup \{xx \approx 1\})$. @fig:hsp-polarity shows the classes $\mathrm{Grp}$, $\mathrm{Ab}$ and $\mathcal{E}$ of groups and their equational theories.

::: figure fig:hsp-polarity {fig=a14-hsp-polarity width=0.8}
Three classes in the language of groups and their equational theories. The map $\operatorname{Id}$ reverses inclusion, and $\operatorname{Mod}$ maps each theory back to its class.
:::

::: check chk:hsp-identities

1. Does the group $\mathbb{Z}/2$ satisfy $xx \approx 1$? Does $\mathbb{Z}/4$?
2. Does the lattice $\mathbf{2}$ satisfy $x \wedge (y \vee z) \approx (x \wedge y) \vee (x \wedge z)$? Does $N_5$?
:::
