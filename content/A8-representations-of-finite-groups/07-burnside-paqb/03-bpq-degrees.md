---
title: Degrees divide the order
---

The degrees of $S_4$ are $1, 1, 2, 3, 3$, and each divides $24$. The degrees of $A_5$ are $1, 3, 3, 4, 5$, and each divides $60$. This section proves that this always happens. The proof divides the orthogonality relation by $\chi(1)$, and it needs one more family of algebraic integers: the values of the central characters.

## Central characters

Let $\chi \in \operatorname{Irr}(G)$, and let $C$ be a class with the class sum $z_C$ (@prop:chor-class-sums). By @def:chor-central-character, $z_C$ acts on the representation of $\chi$ as the scalar $\omega_\chi(z_C)$. We write $\omega_\chi(C)$ for this scalar. For $g \in C$,
$$ \omega_\chi(C) = \frac{|C|\,\chi(g)}{\chi(1)} . $$

::: proposition prop:bpq-central-integral (Central characters are integral) {lean="none: the proof needs the central character of an irreducible representation on the class sums of the group algebra, which is long and left to a later pass"}
Let $\chi \in \operatorname{Irr}(G)$. For each class $C$ of $G$, $\omega_\chi(C)$ is an algebraic integer.
:::

::: proof
Let $M$ be the $\mathbb{Z}$-span of the finitely many numbers $\omega_\chi(E)$, for all classes $E$. The class of $1$ has the class sum $1$, which acts as the identity, so $1 = \omega_\chi(\{1\}) \in M$. By @prop:chor-class-sums, $z_Cz_E = \sum_F a_{CEF}z_F$ with integers $a_{CEF}$. The map $\omega_\chi$ is a homomorphism of algebras, so
$$ \omega_\chi(C)\,\omega_\chi(E) = \sum_F a_{CEF}\,\omega_\chi(F) \in M . $$
So $\omega_\chi(C)M \subseteq M$, and part 3 of @prop:bpq-module-criterion applies.
:::

For $S_4$ all the values $\omega_\chi(C)$ are integers (@fig:bpq-central). For example, $\chi_2 = 2, 0, 2, -1, 0$ gives $\omega_{\chi_2} = 8 \cdot (-1)/2 = -4$ on the class of $(1\ 2\ 3)$. They need not be rational. For $A_5$, the character $\chi_3$ of degree $3$ gives $\omega_{\chi_3} = 12\varphi/3 = 2 + 2\sqrt 5$ on the class $K$ of Chapter 4, and this is a root of $x^2 - 4x - 16$.

::: figure fig:bpq-central {fig=a8-bpq-central width=0.95}
Left: the table of $S_4$, with the class sizes $1, 6, 3, 8, 6$ above the columns. Right: the central characters $\omega_\chi(C) = |C|\chi(g)/\chi(1)$. Each entry on the right is an integer, and each row on the right starts with $1$.
:::

## The theorem

::: theorem thm:bpq-degree-divides (Degrees divide the order) {lean="none: the proof needs the central character of an irreducible representation on the class sums of the group algebra, which is long and left to a later pass"}
For each $\chi \in \operatorname{Irr}(G)$, the degree $\chi(1)$ divides $|G|$.
:::

::: proof
Let $C_1, \dots, C_r$ be the classes, with $g_k \in C_k$. Since $\langle \chi, \chi \rangle = 1$ (@thm:chor-orthogonality),
$$ |G| = \sum_{g \in G}\chi(g)\overline{\chi(g)} = \sum_{k=1}^r |C_k|\,\chi(g_k)\overline{\chi(g_k)} . $$
Divide by $\chi(1)$:
$$ \frac{|G|}{\chi(1)} = \sum_{k=1}^r \omega_\chi(C_k)\,\overline{\chi(g_k)} . $$
Each $\omega_\chi(C_k)$ is an algebraic integer by @prop:bpq-central-integral. Each $\overline{\chi(g_k)} = \chi(g_k^{-1})$ is one by @prop:bpq-character-values. So the sum is an algebraic integer by @thm:bpq-ring. It is rational, so it is an integer by @prop:bpq-rational.
:::

The check @alg:ctab-check of Chapter 4 tests this divisibility for each table it builds. A sharper bound replaces $|G|$ by the index of the center.

::: corollary cor:bpq-center-degree (Degrees divide the index of the center) {lean="none: the proof needs the central character of an irreducible representation on the class sums of the group algebra, which is long and left to a later pass"}
For each $\chi \in \operatorname{Irr}(G)$, the degree $\chi(1)$ divides $[G : Z(G)]$.
:::

We state this without proof here. Its proof applies @thm:bpq-degree-divides to the tensor powers of $\chi$ as characters of the groups $G \times \dots \times G$, and @exr:bpq-tate carries it out [@serre1977, Section 6.5]. For $D_4$ and $Q_8$ the index is $8/2 = 4$, and the degree $2$ divides it. For $\mathrm{GL}_2(\mathbb{F}_3)$ the center is $\{\pm I\}$ with index $24$, and the degrees $1, 2, 3, 4$ divide $24$.

## Groups of order $p^2$ and $p^3$

::: corollary cor:bpq-order-p2 (Groups of order p squared and p cubed)
Let $p$ be a prime.

1. A group of order $p^2$ is abelian.
2. A group of order $p^3$ that is not abelian has $p^2$ linear characters and $p - 1$ irreducible characters of degree $p$.
:::

::: proof
Let $|G| = p^n$ with $n \le 3$. Each degree divides $p^n$ by @thm:bpq-degree-divides, and $\chi(1)^2 \le |G|$ by @cor:chor-sum-squares. By @prop:rgal-linear-abelianization and @thm:rgal-abelian-degree-one, the number $\ell$ of linear characters is $[G : G']$, which is a power of $p$.

1. For $n = 2$ each degree is $1$ or $p$. A character of degree $p$ and the trivial character would give $1 + p^2 > |G|$ in @cor:chor-sum-squares. So all degrees are $1$, $\ell = |G|$, and $G' = 1$.
2. For $n = 3$ each degree is $1$ or $p$, since $p^4 > p^3$. Let $k$ characters have the degree $p$, so that $p^3 = \ell + kp^2$. Since $G$ is not abelian, $G' \ne 1$ and $\ell < p^3$. So $k \ge 1$, and $\ell = p^3 - kp^2$ is a multiple of $p^2$ below $p^3$. So $\ell = p^2$ and $k = p - 1$.
:::

::: lean cor:bpq-order-p2
:::

A3 proved part 1 with the center (A3, @cor:act-order-p-squared). For $p = 2$, part 2 gives the degrees $1, 1, 1, 1, 2$ of $D_4$ and of $Q_8$.

For $p = 3$, part 2 gives $9$ linear characters and $2$ characters of degree $3$, and $9 + 2 \cdot 9 = 27$. An example is the group of the upper triangular $3 \times 3$ matrices over $\mathbb{F}_3$ with $1$ on the diagonal. Its center consists of the matrices that differ from $I$ only in the corner entry, so it has order $3$ and index $9$. The degree $3$ divides $9$, as @cor:bpq-center-degree requires. Let $\chi$ have degree $3$. By @cor:rgal-center-scalar, each $z$ in the center acts as a scalar, so $|\chi(z)|^2 = 9$. The three elements of the center give $3 \cdot 9 = 27 = |G|$ in $|G|\langle \chi, \chi \rangle = \sum_g |\chi(g)|^2$. So $\chi$ is $0$ off the center.

The degree test rules out some lists of degrees that the sum of squares allows. For a group of order $20$, the list $1, 1, 3, 3$ has the sum of squares $20$, but $3 \nmid 20$. So no group of order $20$ has these degrees. The list $1, 1, 1, 1, 4$ passes both tests, and the group $F_{20}$ of Section 7.6 has these degrees.

::: check chk:bpq-degrees
1. Compute $\omega_\chi(C)$ for $\chi_4 = 4, 0, 1, -1, -1$ of $A_5$ on its five classes, of sizes $1, 15, 20, 12, 12$.
2. Can a group of order $12$ have an irreducible character of degree $3$? Of degree $4$?
3. Let $|G| = 4|Z(G)|$. Which degrees can its irreducible characters have?
:::
