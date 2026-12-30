---
title: Congruences
---

In this section $A$ is an algebra of a language $\mathcal{L}$. We write congruences as $\theta$, $\varphi$ and $\psi$, and $\Delta_A$ is the relation of equality on $A$.

::: definition def:alc-congruence (Congruence) {lean="none: Mathlib has Con for types with a multiplication at commit fc4f59e577f, and FirstOrder.Language.Prestructure for a setoid on a general structure; the tie waits for Math3/A14/Ch06Congruences.lean"}
A **congruence of an algebra** $A$ is an [[equivalence-relation|equivalence relation]] $\theta$ on $A$ such that $a_1 \mathrel{\theta} b_1, \dots, a_n \mathrel{\theta} b_n$ give
$$ F(a_1, \dots, a_n) \mathrel{\theta} F(b_1, \dots, b_n) $$ {#eq:alc-compatible}
for each $n$-ary operation symbol $F$. The set of the congruences of $A$ is $\operatorname{Con} A$, ordered by inclusion. It contains $\Delta_A$ and $\nabla_A = A^2$.
:::

The kernel of a homomorphism $h \colon A \to B$ is a congruence. It is an equivalence relation, and $h(a_i) = h(b_i)$ for all $i$ gives $h(F(a_1, \dots, a_n)) = h(F(b_1, \dots, b_n))$ by @eq:alc-hom.

For $n$-ary $F$ with $n \ge 1$, a place $j$ and elements $e_1, \dots, e_n$, the map $x \mapsto F(e_1, \dots, e_{j-1}, x, e_{j+1}, \dots, e_n)$ is a *basic translation* of $A$.

::: lemma lem:alc-one-place (One place at a time) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
An equivalence relation $\theta$ on $A$ is a congruence exactly when $a \mathrel{\theta} b$ gives $s(a) \mathrel{\theta} s(b)$ for each basic translation $s$.
:::

::: proof
If $\theta$ is a congruence, apply @eq:alc-compatible with $e_i \mathrel{\theta} e_i$ at the places other than $j$. Conversely, let $a_i \mathrel{\theta} b_i$ for all $i$. Change one argument at a time:
$$ F(a_1, a_2, \dots, a_n) \mathrel{\theta} F(b_1, a_2, \dots, a_n) \mathrel{\theta} \cdots \mathrel{\theta} F(b_1, \dots, b_n) . $$
Each step is a basic translation, and transitivity gives @eq:alc-compatible. For a constant, @eq:alc-compatible says $c \mathrel{\theta} c$.
:::

::: definition def:alc-quotient (Quotient algebra) {lean="none: Mathlib has Con.Quotient and FirstOrder.Language.quotientStructure at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Let $\theta \in \operatorname{Con} A$. Write $a/\theta$ for the class of $a$ (F1 writes $[a]$). The **quotient algebra** $A/\theta$ is the [[quotient-set|quotient set]] with the operations
$$ F^{A/\theta}(a_1/\theta, \dots, a_n/\theta) = F^A(a_1, \dots, a_n)/\theta . $$
The *natural map* $\nu_\theta \colon A \to A/\theta$ sends $a$ to $a/\theta$.
:::

The operations are well defined by @eq:alc-compatible and @prop:well-defined-quotient-map. The definition says that $\nu_\theta$ is a homomorphism. It is onto, and its kernel is $\theta$. So the congruences of $A$ are exactly the kernels of homomorphisms out of $A$.

## Groups, rings and lattices

Let $G$ be a group and $\theta \in \operatorname{Con} G$. Then $a \mathrel{\theta} b$ exactly when $a^{-1} b \mathrel{\theta} 1$: multiply on the left by $a^{-1}$, and back by $a$. So the class $1/\theta$ fixes $\theta$. Also $\theta \subseteq \varphi$ exactly when $1/\theta \subseteq 1/\varphi$. @exr:alc-group-class shows that the classes $1/\theta$ are exactly the normal subgroups (@def:hom-normal). For rings we give the full proof.

::: proposition prop:alc-rings-ideals (Congruences of a ring) {lean="none: Mathlib has RingCon and Ideal.Quotient.mk at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Let $R$ be a ring and $\theta \in \operatorname{Con} R$. Then $0/\theta$ is an ideal, and $a \mathrel{\theta} b$ exactly when $a - b \in 0/\theta$. For an ideal $I$, the relation $\theta_I = \{ (a, b) : a - b \in I \}$ is a congruence with $0/\theta_I = I$. So $\theta \mapsto 0/\theta$ is a bijection of $\operatorname{Con} R$ onto the set of the ideals of $R$, and $\theta \subseteq \varphi$ exactly when $0/\theta \subseteq 0/\varphi$.
:::

::: proof
Let $I = 0/\theta$. If $a \mathrel{\theta} b$, add $-b$ to both sides: $a - b \mathrel{\theta} 0$. If $a - b \mathrel{\theta} 0$, add $b$: $a \mathrel{\theta} b$. Let $a, b \in I$ and $r \in R$. Then $a + b \mathrel{\theta} 0 + 0 = 0$, $-a \mathrel{\theta} -0 = 0$, $ra \mathrel{\theta} r0 = 0$ and $ar \mathrel{\theta} 0$. So $I$ is an ideal (@def:rng-ideal).

Let $I$ be an ideal. Then $\theta_I$ is reflexive since $0 \in I$, symmetric since $-I = I$, and transitive since $I + I \subseteq I$. Let $a - a' \in I$ and $b - b' \in I$. Then $(a + b) - (a' + b')$ and $(-a) - (-a')$ lie in $I$, and so does
$$ ab - a'b' = a(b - b') + (a - a')b' . $$
The constants $0$ and $1$ need nothing. So $\theta_I$ is a congruence, and $0/\theta_I = I$. The first part gives $\theta = \theta_{0/\theta}$, so the two maps are inverse to each other. Both keep inclusion.
:::

The same proof, with $rx$ in place of the products, matches the congruences of a module with its submodules.

::: example ex:alc-z-congruences (The integers as a ring and as a group)
The ideals of $\mathbb{Z}$ are the subgroups $n\mathbb{Z}$ with $n \ge 0$ (@thm:cos-subgroups-of-z), since $r \cdot nk = n(rk)$. By @prop:alc-rings-ideals, the congruences of the ring $\mathbb{Z}$ are the relations $a \equiv b \pmod n$.

The group $(\mathbb{Z}, +, -, 0)$ has the same congruences, by @exr:alc-group-class, since its subgroups are the same sets $n\mathbb{Z}$.

In the monoid $(\mathbb{N}, +)$, which is not a group, the class of $0$ does not determine $\theta$. Let $a \mathrel{\theta} b$ when $a = b$ or $a, b \ge 5$. If $a, b \ge 5$, then $a + c, b + c \ge 5$, so $\theta$ is a congruence. Its class of $0$ is $\{0\}$, as for $\Delta_{\mathbb{N}}$.
:::

An intersection of congruences is a congruence, since each condition of @def:alc-congruence survives intersections. So $\operatorname{Con} A$ is a closure system on $A^2$ (@def:ltc-closure-system), and a complete lattice whose meets are intersections (@thm:ltc-closure-correspondence).

::: definition def:alc-cg (Generated congruence) {lean="none: Mathlib has conGen for types with a multiplication at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
For $X \subseteq A^2$, the congruence *generated* by $X$ is the least congruence $\operatorname{Cg}^A(X)$ that contains $X$. The **principal congruence** of $a, b \in A$ is $\operatorname{Cg}^A(a, b) = \operatorname{Cg}^A(\{(a, b)\})$.
:::

For lattices, two facts cut the work down.

::: proposition prop:alc-lattice-classes (Classes in a lattice) {lean="none: the tie waits for Math3/A14/Ch06Congruences.lean"}
Let $L$ be a lattice and $\theta \in \operatorname{Con} L$.

1. Each class of $\theta$ is a convex sublattice: if $x \mathrel{\theta} z$ and $x \le y \le z$, then $y \mathrel{\theta} x$.
2. $a \mathrel{\theta} b$ exactly when $a \wedge b \mathrel{\theta} a \vee b$.
:::

::: proof
(1) Here $y = y \vee x \mathrel{\theta} y \vee z = z$, so $y \mathrel{\theta} z \mathrel{\theta} x$. If $a \mathrel{\theta} b$, then $a \vee b \mathrel{\theta} a \vee a = a$, and dually $a \wedge b \mathrel{\theta} a$. (2) The last step gives $a \wedge b \mathrel{\theta} a \mathrel{\theta} a \vee b$. Conversely, $a$ and $b$ lie between $a \wedge b$ and $a \vee b$, so (1) puts them in one class.
:::

Let $C$ be a chain. Each partition of $C$ into intervals is the kernel of the map onto the chain of its blocks. This map keeps the order, so it keeps maxima and minima. By (1), the congruences of $C$ are exactly its partitions into intervals. The chain with $n$ elements has $2^{n-1}$ congruences: choose which neighbours share a class.

::: example ex:alc-n5-congruences (The five congruences of N5)
Let $N_5$ have $0 < a < b < 1$ and $c$, with $a \wedge c = b \wedge c = 0$ and $a \vee c = b \vee c = 1$. A map of $N_5$ that keeps the order is a lattice homomorphism once it keeps $x \vee c$ and $x \wedge c$ for $x = a, b$. The other pairs are comparable. The following three maps pass this test:
$$ \alpha = \ker\,(N_5 \to \mathbf{2} \times \mathbf{2}), \quad \beta = \ker\,(N_5 \to \mathbf{2}), \quad \gamma = \ker\,(N_5 \to \mathbf{2}) . $$
The first sends $0 \mapsto (0,0)$, $a, b \mapsto (1,0)$, $c \mapsto (0,1)$ and $1 \mapsto (1,1)$. The second sends $0, a, b$ to $0$, and the third sends $0, c$ to $0$. So the classes are $\{a, b\}, \{0\}, \{c\}, \{1\}$ for $\alpha$, then $\{0, a, b\}, \{c, 1\}$ for $\beta$, and $\{0, c\}, \{a, b, 1\}$ for $\gamma$. @fig:alc-quotient shows $\alpha$ and its quotient.

By @prop:alc-lattice-classes, each $\theta \ne \Delta$ contains a pair $x < y$. We find $\operatorname{Cg}(x, y)$ for the eight such pairs. Each line applies joins or meets with one element to pairs in $\operatorname{Cg}(x, y)$. When the pairs found give the classes of a congruence named above, that congruence is $\operatorname{Cg}(x, y)$:

- $\operatorname{Cg}(a, b) = \alpha$, since $\alpha$ only joins $a$ and $b$;
- $(0, a) \vee c = (c, 1)$ and then $(c, 1) \wedge b = (0, b)$, so $\operatorname{Cg}(0, a) = \beta$;
- $(0, b) \wedge a = (0, a)$ and $(c, 1) \wedge b = (0, b)$, so $\operatorname{Cg}(0, b) = \operatorname{Cg}(c, 1) = \beta$;
- $(0, c) \vee a = (a, 1)$ and $(0, c) \vee b = (b, 1)$, so $\operatorname{Cg}(0, c) = \gamma$;
- $(a, 1) \wedge c = (0, c) = (b, 1) \wedge c$, so $\operatorname{Cg}(a, 1) = \operatorname{Cg}(b, 1) = \gamma$;
- $\operatorname{Cg}(0, 1) = \nabla$, by convexity.

A congruence is the join of the principal congruences of its pairs. So each $\theta \ne \Delta$ is a join of some of $\alpha$, $\beta$, $\gamma$ and $\nabla$. These four are closed under joins. Indeed $\alpha \subseteq \beta$ and $\alpha \subseteq \gamma$, so $\alpha \vee \beta = \beta$ and $\alpha \vee \gamma = \gamma$. Also $\beta \vee \gamma$ contains $(0, a)$ and $(a, 1)$, so it contains $(0, 1)$ and is $\nabla$ by convexity. Finally $\beta \cap \gamma$ has the classes of $\alpha$. So $\operatorname{Con} N_5 = \{\Delta, \alpha, \beta, \gamma, \nabla\}$, with $\Delta < \alpha < \beta, \gamma < \nabla$ (@fig:alc-n5-congruences).

The lattice ideal $\{0\}$ is the class of $0$ for both $\Delta$ and $\alpha$. The ideal $\{0, a\}$ is a class of no congruence. So ideals and congruences of a lattice do not match.
:::

::: figure fig:alc-quotient {fig=a14-alc-quotient width=0.7}
The congruence $\alpha$ of $N_5$ joins $a$ and $b$ (left). Its quotient $N_5/\alpha$ is $\mathbf{2} \times \mathbf{2}$ (right). The natural map sends each element to its class.
:::

::: figure fig:alc-n5-congruences {fig=a14-alc-n5-congruences width=0.95}
The five congruences of $N_5$, with their classes in color: $\Delta$, $\alpha$, $\beta$, $\gamma$ and $\nabla$. The last panel shows the lattice $\operatorname{Con} N_5$.
:::

## Mal'cev's description

Chains of polynomial images give each principal congruence.

::: definition def:alc-polynomial (Unary polynomial) {lean="none: Mathlib has FirstOrder.Language.Term.realize at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Let $t(x, y_1, \dots, y_k)$ be a term of $\mathcal{L}$ (@def:fol-term) and $c_1, \dots, c_k \in A$. The map $p(x) = t^A(x, c_1, \dots, c_k)$ is a **unary polynomial** of $A$.
:::

In a lattice, $(x \vee c) \wedge d$ is a unary polynomial. Basic translations, constant maps and the identity are unary polynomials. A composite of two is one again: put one term into the other.

::: lemma lem:alc-polynomial (Polynomials respect congruences) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Let $\theta \in \operatorname{Con} A$ and $a \mathrel{\theta} b$. Then $p(a) \mathrel{\theta} p(b)$ for each unary polynomial $p$.
:::

::: proof
Induction on the term $t$, with @prop:fol-term-value for its values. For $t = x$ the claim is $a \mathrel{\theta} b$. For $t = y_j$ it is $c_j \mathrel{\theta} c_j$. For $t = F(t_1, \dots, t_n)$ it follows from the claims for the $t_i$ and @eq:alc-compatible.
:::

::: proposition prop:alc-principal (Mal'cev's description) {lean="none: the tie waits for Math3/A14/Ch06Congruences.lean"}
Let $a, b, c, d \in A$. Then $(c, d) \in \operatorname{Cg}^A(a, b)$ exactly when there are elements $c = z_0, z_1, \dots, z_m = d$ and unary polynomials $p_1, \dots, p_m$ with
$$ \{ z_{i-1}, z_i \} = \{ p_i(a), p_i(b) \} \quad \text{for } 1 \le i \le m . $$ {#eq:alc-malcev}
:::

::: proof
Let $\rho$ be the set of the pairs $(c, d)$ joined by such a chain. Each step of a chain lies in $\operatorname{Cg}(a, b)$ by @lem:alc-polynomial, so $\rho \subseteq \operatorname{Cg}(a, b)$ by transitivity. For the other inclusion we show that $\rho$ is a congruence that contains $(a, b)$.

The chain $a, b$ with $p_1(x) = x$ gives $(a, b) \in \rho$. The chain with $m = 0$ gives $(c, c) \in \rho$. Reversing a chain gives symmetry, and joining two chains end to end gives transitivity. So $\rho$ is an equivalence relation. Let $s$ be a basic translation and $(c, d) \in \rho$, with a chain as in @eq:alc-malcev. Then $s(z_0), \dots, s(z_m)$ is a chain from $s(c)$ to $s(d)$, with the unary polynomials $s \circ p_i$. So $(s(c), s(d)) \in \rho$. By @lem:alc-one-place, $\rho$ is a congruence.
:::

Burris and Sankappanavar prove this description with terms and a list of parameters [@burrissankappanavar1981, Chapter V, Lemma 3.1, p. 221].

::: example ex:alc-cg-chain (Principal congruences of the chain 5)
Let $\mathbf{5}$ be the lattice $0 < 1 < 2 < 3 < 4$. For $i \le j$ the polynomial $p(x) = (x \vee i) \wedge j$ has $p(0) = i$ and $p(4) = j$. So each $(i, j)$ lies in $\operatorname{Cg}(0, 4)$ by a chain with one step, and $\operatorname{Cg}(0, 4) = \nabla$.

Next, $\operatorname{Cg}(1, 3)$ contains $(1, 2)$, with $p(x) = x \wedge 2$, and $(2, 3)$, with $p(x) = x \vee 2$. The partition $\{0\}, \{1, 2, 3\}, \{4\}$ is a partition into intervals, so it is a congruence. So it is $\operatorname{Cg}(1, 3)$. @fig:alc-malcev-chain shows a chain in general, and the step from $(0, 4)$ to $(1, 3)$.
:::

::: figure fig:alc-malcev-chain {fig=a14-alc-malcev-chain width=0.85}
Left: a Mal'cev chain from $c$ to $d$. Each step is the image $\{p_i(a), p_i(b)\}$ of the pair $\{a, b\}$ under a unary polynomial. Right: in the chain $\mathbf{5}$, the polynomial $(x \vee 1) \wedge 3$ sends $0$ and $4$ to $1$ and $3$.
:::

::: check chk:alc-congruences

1. Let $a \mathrel{\theta} b$ on $\mathbb{Z}$ when $a = b$ or both $a$ and $b$ are odd. Is $\theta$ a congruence of $(\mathbb{Z}, +)$?
2. List the four congruences of the chain $\mathbf{3}$, and find $\operatorname{Cg}(0, 2)$.
:::
