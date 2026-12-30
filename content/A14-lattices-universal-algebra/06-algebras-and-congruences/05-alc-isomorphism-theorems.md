---
title: The isomorphism theorems
---

In this section $A$ and $B$ are algebras of one language. All three theorems rest on one lemma.

::: lemma lem:alc-factor-through (Factoring a homomorphism) {lean="none: Mathlib has Con.lift for monoids at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Let $h \colon A \to B$ be a homomorphism and $\theta \in \operatorname{Con} A$ with $\theta \subseteq \ker h$. Then there is exactly one homomorphism $g \colon A/\theta \to B$ with $g \circ \nu_\theta = h$. It is injective exactly when $\theta = \ker h$.
:::

::: proof
The condition says $g(a/\theta) = h(a)$, so $g$ is unique. It is well defined: $a \mathrel{\theta} a'$ gives $h(a) = h(a')$, since $\theta \subseteq \ker h$. It is a homomorphism:
$$ g(F(a_1/\theta, \dots, a_n/\theta)) = h(F(a_1, \dots, a_n)) = F(g(a_1/\theta), \dots, g(a_n/\theta)) . $$
Finally $g(a/\theta) = g(a'/\theta)$ exactly when $(a, a') \in \ker h$. So $g$ is injective exactly when $\ker h \subseteq \theta$, that is, $\ker h = \theta$.
:::

For a subalgebra $B$ of $A$ and $\theta \in \operatorname{Con} A$, put
$$ B^\theta = \{ a \in A : a \mathrel{\theta} b \text{ for some } b \in B \} . $$
The restriction $\theta \cap B^2$ is a congruence of $B$, since @eq:alc-compatible for $A$ holds in particular for elements of $B$.

::: theorem thm:alc-isomorphism (The isomorphism theorems) {lean="none: Mathlib has Con.quotientKerEquivRange for monoids and FirstOrder.Language.quotientStructure at commit fc4f59e577f, and this book found no isomorphism theorem for general structures there; the tie waits for Math3/A14/Ch06Congruences.lean"}
1. (First theorem) Let $h \colon A \to B$ be a homomorphism. Then $a/\ker h \mapsto h(a)$ is an isomorphism of $A/\ker h$ onto the subalgebra $h(A)$.
2. (Second theorem) Let $B$ be a subalgebra of $A$ and $\theta \in \operatorname{Con} A$. Then $B^\theta$ is a subalgebra of $A$, and $b/(\theta \cap B^2) \mapsto b/(\theta \cap (B^\theta)^2)$ is an isomorphism
$$ B/(\theta \cap B^2) \cong B^\theta / (\theta \cap (B^\theta)^2) . $$ {#eq:alc-second}
3. (Third theorem) Let $\theta, \varphi \in \operatorname{Con} A$ with $\theta \subseteq \varphi$. Then $\varphi/\theta = \{ (a/\theta, b/\theta) : (a, b) \in \varphi \}$ is a congruence of $A/\theta$, and $(a/\theta)/(\varphi/\theta) \mapsto a/\varphi$ is an isomorphism
$$ (A/\theta)/(\varphi/\theta) \cong A/\varphi . $$ {#eq:alc-third}
:::

::: proof
(1) Apply @lem:alc-factor-through with $\theta = \ker h$. The map $g$ is injective, and its image is $h(A)$.

(2) The set $B^\theta$ contains $B$. Let $a_i \in B^\theta$, with $a_i \mathrel{\theta} b_i$ and $b_i \in B$. Then $F(a_1, \dots, a_n) \mathrel{\theta} F(b_1, \dots, b_n) \in B$, so $B^\theta$ is a subuniverse. Put $\theta' = \theta \cap (B^\theta)^2$, and let $h \colon B \to B^\theta/\theta'$ send $b$ to $b/\theta'$. It is a homomorphism, as the inclusion of $B$ followed by $\nu_{\theta'}$. It is onto: for $a \in B^\theta$ take $b \in B$ with $a \mathrel{\theta} b$, so $a/\theta' = h(b)$. Its kernel is $\theta \cap B^2$. Apply (1).

(3) Apply @lem:alc-factor-through to $h = \nu_\varphi$, whose kernel $\varphi$ contains $\theta$. This gives $g \colon A/\theta \to A/\varphi$ with $g(a/\theta) = a/\varphi$, and $g$ is onto. Its kernel is the set of the pairs $(a/\theta, b/\theta)$ with $(a, b) \in \varphi$, that is $\varphi/\theta$. So $\varphi/\theta$ is a congruence, and (1) gives @eq:alc-third.
:::

This book numbers the second and the third theorem as A3 does (@thm:hom-second-isomorphism, @thm:hom-third-isomorphism). Burris and Sankappanavar call @eq:alc-third the Second Isomorphism Theorem and @eq:alc-second the Third [@burrissankappanavar1981, Chapter II, Theorems 6.15 and 6.18, pp. 47-49].

::: proposition prop:alc-correspondence (The correspondence theorem) {lean="none: Mathlib has Con.correspondence for types with a multiplication at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Let $\theta \in \operatorname{Con} A$. The map $\varphi \mapsto \varphi/\theta$ is a lattice isomorphism of the interval $\{ \varphi \in \operatorname{Con} A : \theta \subseteq \varphi \}$ onto $\operatorname{Con}(A/\theta)$. Its inverse sends $\psi$ to $\{ (a, b) : (a/\theta, b/\theta) \in \psi \}$.
:::

::: proof
By @thm:alc-isomorphism (3), $\varphi/\theta$ lies in $\operatorname{Con}(A/\theta)$. For $\psi \in \operatorname{Con}(A/\theta)$ the set $\psi^* = \{ (a, b) : (a/\theta, b/\theta) \in \psi \}$ is the kernel of $\nu_\psi \circ \nu_\theta$. So it is a congruence, and it contains $\ker \nu_\theta = \theta$.

Since $\nu_\theta$ is onto, $\psi^*/\theta = \psi$. Next, $\varphi \subseteq (\varphi/\theta)^*$ is clear. Let $(a/\theta, b/\theta) \in \varphi/\theta$, that is, $a \mathrel{\theta} a' \mathrel{\varphi} b' \mathrel{\theta} b$ for some $(a', b') \in \varphi$. Then $a \mathrel{\varphi} b$, since $\theta \subseteq \varphi$. So $(\varphi/\theta)^* = \varphi$, and the two maps are inverse bijections. Both keep inclusion, so they are lattice isomorphisms by @prop:ltc-order-iso.
:::

::: example ex:alc-iso-groups (The theorems of A3 and A4)
Let $G$ be a group, $H$ a subgroup and $N$ a normal subgroup, with the congruence $\theta$ whose classes are the cosets $gN$. Then $H^\theta = HN$, and the class of $1$ of $\theta \cap H^2$ is $H \cap N$. So @eq:alc-second is the isomorphism $H/(H \cap N) \cong HN/N$ of @thm:hom-second-isomorphism. For normal subgroups $K \subseteq N$, @eq:alc-third is $(G/K)/(N/K) \cong G/N$. With @prop:alc-rings-ideals, the same words give @thm:rquo-first-isomorphism and @thm:rquo-correspondence for rings.
:::

::: check chk:alc-isomorphism-theorems

1. Let $h \colon \mathbb{Z} \to \mathbb{Z}/4 \times \mathbb{Z}/6$ send $n$ to the pair of its classes. Find $\ker h$ and the size of $h(\mathbb{Z})$.
2. Which congruences of $N_5$ contain $\beta$? What does @prop:alc-correspondence then say about $N_5/\beta$?
:::
