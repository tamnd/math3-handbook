---
title: Subdirect products
---

The ring $\mathbb{Z}$ is not a product of smaller rings in a useful way, yet it sits inside the product of the fields $\mathbb{Z}/p$. Its residues modulo all primes fix each integer. Such an embedding is a subdirect product.

::: definition def:alc-subdirect (Subdirect product) {lean="none: the tie waits for Math3/A14/Ch06Congruences.lean"}
A subalgebra $A$ of $\prod_{i \in I} A_i$ is a **subdirect product of algebras** when $\pi_i(A) = A_i$ for each $i$. We write $A \leq_{\mathrm{sd}} \prod_{i \in I} A_i$. An embedding $h \colon A \to \prod_{i \in I} A_i$ is *subdirect* when $h(A)$ is a subdirect product.
:::

::: lemma lem:alc-subdirect-congruences (Subdirect embeddings and congruences) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Let $A$ be an algebra.

1. Let $\theta_i \in \operatorname{Con} A$ for $i \in I$, with $\bigcap_{i \in I} \theta_i = \Delta_A$. Then $h(a) = (a/\theta_i)_{i \in I}$ is a subdirect embedding of $A$ into $\prod_{i \in I} A/\theta_i$.
2. Let $h \colon A \to \prod_{i \in I} A_i$ be a subdirect embedding, and put $\theta_i = \ker(\pi_i \circ h)$. Then $\bigcap_{i \in I} \theta_i = \Delta_A$ and $A/\theta_i \cong A_i$.
:::

::: proof
(1) By @prop:alc-product-universal, $h$ is a homomorphism with kernel $\bigcap \theta_i = \Delta_A$, so it is an embedding. Also $\pi_i \circ h = \nu_{\theta_i}$ is onto. (2) The kernel of $h$ is $\bigcap \theta_i$ by @prop:alc-product-universal, and it is $\Delta_A$ since $h$ is injective. Each $\pi_i \circ h$ is onto, so @thm:alc-isomorphism (1) gives $A/\theta_i \cong A_i$.
:::

For $I = \varnothing$ the intersection of no congruences is $\nabla_A$. So the lemma says that only an algebra with one element is a subdirect product of no algebras.

::: example ex:alc-z-subdirect (The integers inside the product of the Z/p)
For each prime $p$ let $\theta_p$ be the congruence $a \equiv b \pmod p$ of the ring $\mathbb{Z}$. If $a \mathrel{\theta_p} b$ for all $p$, then $a - b$ has every prime as a divisor, so $a = b$. By @lem:alc-subdirect-congruences, $n \mapsto (n \bmod p)_p$ is a subdirect embedding $\mathbb{Z} \leq_{\mathrm{sd}} \prod_p \mathbb{Z}/p$. No single factor $\mathbb{Z}/p$ is a copy of $\mathbb{Z}$ (@fig:alc-subdirect).
:::

::: figure fig:alc-subdirect {fig=a14-alc-subdirect width=0.8}
The ring $\mathbb{Z}$ inside $\mathbb{Z}/2 \times \mathbb{Z}/3 \times \mathbb{Z}/5 \times \mathbb{Z}/7 \times \cdots$. Each column lists the residues modulo one prime. The integers $4$ and $9$ are threads through the columns, and they differ in each column but the one of $5$.
:::

::: definition def:alc-si (Subdirectly irreducible and simple algebras) {lean="none: the tie waits for Math3/A14/Ch06Congruences.lean"}
An algebra $A$ with more than one element is **subdirectly irreducible** when for each subdirect embedding $h \colon A \to \prod_{i \in I} A_i$ some $\pi_i \circ h$ is an isomorphism. An algebra $A$ with more than one element is a **simple algebra** when $\operatorname{Con} A = \{\Delta_A, \nabla_A\}$.
:::

Burris and Sankappanavar count the algebras with one element as subdirectly irreducible [@burrissankappanavar1981, Chapter II, proof of Theorem 8.6, p. 59]. They also count them as simple [@burrissankappanavar1981, Chapter II, Definition 8.8, p. 59]. This book does neither. By @prop:alc-rings-ideals, a ring is simple exactly when $0 \ne 1$ and its only ideals are $\{0\}$ and $R$.

::: proposition prop:alc-si-monolith (The monolith) {lean="none: the tie waits for Math3/A14/Ch06Congruences.lean"}
An algebra $A$ with more than one element is subdirectly irreducible exactly when $\operatorname{Con} A \setminus \{\Delta_A\}$ has a least element $\mu$, the **monolith** of $A$. Then $\mu = \operatorname{Cg}(a, b)$ for each pair $(a, b) \in \mu$ with $a \ne b$.
:::

::: proof
Let $\mu$ exist, and let $h$ be a subdirect embedding with $\theta_i = \ker(\pi_i \circ h)$. Then $\bigcap \theta_i = \Delta_A$ by @lem:alc-subdirect-congruences. If no $\theta_i$ were $\Delta_A$, each would contain $\mu$, and so would their intersection. So some $\pi_i \circ h$ is injective. It is onto, so it is an isomorphism.

Now let $\operatorname{Con} A \setminus \{\Delta_A\}$ have no least element. This set is not empty, since $\nabla_A \ne \Delta_A$. We claim that its intersection is $\Delta_A$. Otherwise it contains a pair $(a, b)$ with $a \ne b$. Then $\operatorname{Cg}(a, b) \ne \Delta_A$ lies in each congruence of the set, so it would be the least element. Apply @lem:alc-subdirect-congruences (1) to all $\theta \ne \Delta_A$. In the embedding, each $\pi_\theta \circ h = \nu_\theta$ fails to be injective. So $A$ is not subdirectly irreducible.

Finally, let $(a, b) \in \mu$ with $a \ne b$. Then $\operatorname{Cg}(a, b) \subseteq \mu$, and $\operatorname{Cg}(a, b) \ne \Delta_A$ gives $\mu \subseteq \operatorname{Cg}(a, b)$.
:::

A simple algebra is subdirectly irreducible, with monolith $\nabla_A$. The lattice $N_5$ is subdirectly irreducible with monolith $\alpha$, by @ex:alc-n5-congruences. The chain $\mathbf{3}$ is not: its two congruences with two classes meet in $\Delta$. Indeed $0 \mapsto (0, 0)$, $1 \mapsto (1, 0)$, $2 \mapsto (1, 1)$ embeds $\mathbf{3}$ subdirectly into $\mathbf{2} \times \mathbf{2}$. The ring $\mathbb{Z}$ is not subdirectly irreducible either. A monolith would lie in each $\theta_p$ of @ex:alc-z-subdirect, and so in $\Delta$.

::: theorem thm:alc-birkhoff-subdirect (Birkhoff's subdirect representation theorem) {lean="none: Mathlib has no form of this theorem at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Each algebra $A$ is isomorphic to a subdirect product of subdirectly irreducible algebras, each of them a quotient of $A$.
:::

The proof of **Birkhoff's subdirect representation theorem** uses a congruence $\theta_{a, b}$ maximal among those that miss $(a, b)$, for each pair $a \ne b$.

::: proof
If $A$ has one element, it is the product of the empty family, by the remark after @lem:alc-subdirect-congruences. Let $A$ have more than one element.

Step 1. Fix $a \ne b$, and let $S$ be the set of the $\theta \in \operatorname{Con} A$ with $(a, b) \notin \theta$, ordered by inclusion. It contains $\Delta_A$. Let $K$ be a nonempty chain in $S$. Any finitely many pairs of $\bigcup K$ lie in one member of $K$, so $\bigcup K$ is a congruence, as in the proof of @thm:alc-con-algebraic (2). It misses $(a, b)$, so it is an upper bound of $K$ in $S$. The empty chain has the upper bound $\Delta_A$. By [[zorn-lemma|Zorn's lemma]] (@thm:cho-zorn), $S$ has a maximal element. We use the [[axiom-of-choice|axiom of choice]] to pick one maximal element $\theta_{a, b}$ for all pairs at once.

Step 2. Each $\theta_{a, b}$ misses $(a, b)$, so the intersection of all $\theta_{a, b}$ is $\Delta_A$.

Step 3. Fix $\theta = \theta_{a, b}$, and put $\psi = \theta \vee \operatorname{Cg}(a, b)$. Let $\varphi \in \operatorname{Con} A$ with $\theta \subsetneq \varphi$. Then $\varphi \notin S$ by maximality, so $(a, b) \in \varphi$ and $\psi \subseteq \varphi$. Also $\psi \ne \theta$. So $\psi$ is the least element of the interval above $\theta$ other than $\theta$. By @prop:alc-correspondence, $\psi/\theta$ is the least element of $\operatorname{Con}(A/\theta)$ other than $\Delta$. Also $a/\theta \ne b/\theta$. So $A/\theta$ is subdirectly irreducible, by @prop:alc-si-monolith.

Step 4. By Step 2 and @lem:alc-subdirect-congruences (1), $a \mapsto (a/\theta_{a, b})$ embeds $A$ subdirectly into the product of the $A/\theta_{a, b}$.
:::

::: remark rem:alc-cmi (Completely meet-irreducible congruences)
A congruence $\theta$ of $A$ is *completely meet-irreducible* when $\theta = \bigcap_{i \in I} \theta_i$ in $\operatorname{Con} A$ gives $\theta = \theta_i$ for some $i$. As $I$ may be empty, $\nabla_A$ is not completely meet-irreducible. Then $A/\theta$ is subdirectly irreducible exactly when $\theta$ is completely meet-irreducible [@burrissankappanavar1981, Chapter II, Section 8, Exercise 8, p. 60]. Let $T$ be the set of the $\varphi \in \operatorname{Con} A$ with $\theta \subsetneq \varphi$. By @prop:alc-correspondence and @prop:alc-si-monolith, $A/\theta$ is subdirectly irreducible exactly when $\theta \ne \nabla_A$ and $T$ has a least element $\psi$. Then $\theta = \bigcap \theta_i$ with no $\theta_i = \theta$ puts all $\theta_i$ in $T$ and gives $\psi \subseteq \theta$, which is false. Conversely, let $\theta$ be completely meet-irreducible. Then $\theta \ne \nabla_A$, and $\bigcap T \ne \theta$ since $\theta \notin T$. So $\bigcap T$ is the least element of $T$. By Step 3, each $\theta_{a, b}$ is completely meet-irreducible.
:::

For a finite algebra, $\operatorname{Con} A$ is finite, and the proof needs neither Zorn's lemma nor the axiom of choice (@exr:alc-finite-sd).

::: example ex:alc-si-boolean (Subdirectly irreducible Boolean algebras)
Each algebra with two elements is simple, since its set has only two equivalence relations. Let $B$ be a Boolean algebra with more than two elements, and pick $a \notin \{0, 1\}$. Let $\kappa_a$ be the kernel of $x \mapsto x \wedge a$. It respects $\wedge$, and it respects $\vee$ by the distributive law. It respects ${}'$, since
$$ x' \wedge a = (x' \wedge a) \vee (a' \wedge a) = (x' \vee a') \wedge a = (x \wedge a)' \wedge a . $$
So $\kappa_a$ is a congruence, and so is $\kappa_{a'}$. If $x \wedge a = y \wedge a$ and $x \wedge a' = y \wedge a'$, then $x = (x \wedge a) \vee (x \wedge a') = y$. So $\kappa_a \cap \kappa_{a'} = \Delta$. Also $(0, a') \in \kappa_a$ and $(0, a) \in \kappa_{a'}$, with $a \ne 0$ and $a' \ne 0$. A monolith would lie in both. So $B$ is not subdirectly irreducible.

If $|B| = 2$, then $0 \ne 1$, since $0 = 1$ gives $x = x \wedge 1 = x \wedge 0 = 0$ for all $x$. So $B = \{0, 1\}$, and @def:bool-algebra with @prop:bool-laws fixes the operations. So the subdirectly irreducible Boolean algebras are the copies of $\mathbf{2}$. The laws of @def:bool-algebra other than $0 \ne 1$ are identities, and homomorphisms respect the values of terms. So each quotient of a Boolean algebra is a Boolean algebra in the sense of @sec:stn-recall. By @thm:alc-birkhoff-subdirect, each Boolean algebra embeds into a power $\mathbf{2}^I$. Chapter 3 proves a sharper result with Stone spaces (@thm:stn-stone-space).
:::

The same method finds the subdirectly irreducible distributive lattices (@exr:alc-si-distributive) and the finite subdirectly irreducible abelian groups (@exr:alc-finite-si-abelian). For an infinite example, fix a prime $p$ and let $\mathbb{Z}(p^\infty)$ be the group of the complex numbers $z$ with $z^{p^n} = 1$ for some $n$. It is subdirectly irreducible (@exr:alc-prufer). Burris and Sankappanavar give these examples for abelian groups [@burrissankappanavar1981, Chapter II, Section 8, p. 58].

::: check chk:alc-subdirect

1. Is the group $\mathbb{Z}/6$ subdirectly irreducible? Find a subdirect embedding.
2. Find the monolith of the chain $\mathbf{2}$ and of the group $\mathbb{Z}/4$.
:::
