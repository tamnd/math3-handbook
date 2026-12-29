---
title: Convex subgroups
---

A general ordered group is not Archimedean. Its convex subgroups cut it into pieces, and @exr:ogh-maximal tells when a piece is Archimedean.

::: definition def:ogh-convex (Convex subgroup) {lean="none: this book found no general definition at commit fc4f59e577f; for abelian groups, MulArchimedeanClass.subgroup, MulArchimedeanClass.ballSubgroup and ArchimedeanClass.ballAddSubgroup give the subgroups cut out by Archimedean classes; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
A [[subgroup|subgroup]] $C$ of an ordered group $G$ is a **convex subgroup** if $a \le g \le b$ with $a, b \in C$ gives $g \in C$. We then also call $C$ convex.
:::

It is enough to test the case $a = 1$. Indeed, if $a \le g \le b$ with $a, b \in C$, then $1 \le a^{-1} g \le a^{-1} b$ and $a^{-1} b \in C$. So the case $a = 1$ gives $a^{-1} g \in C$, and then $g = a(a^{-1} g) \in C$. The trivial subgroup and $G$ are convex. The convex subgroups of $G$ form a chain under inclusion (@exr:ogh-chain).

::: proposition prop:ogh-quotient (Ordered quotients) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Let $C$ be a convex [[normal-subgroup|normal subgroup]] of an ordered group $G$. Put $gC < hC$ when $gC \ne hC$ and $g < h$. This does not depend on the choice of $g$ and $h$ in their cosets. It makes the [[quotient-group|quotient group]] $G/C$ an ordered group, and $g \le h$ gives $gC \le hC$.
:::

::: proof
Since $C$ is normal, the cosets form the group $G/C$. Let $gC \ne hC$ and $g < h$, and let $gc$ and $hc'$ with $c, c' \in C$ be other elements of the two cosets. They are not equal, since the cosets differ. Suppose $hc' < gc$. Then $g^{-1} h \le c c'^{-1}$, and also $1 < g^{-1} h$. Since $c c'^{-1} \in C$ and $C$ is convex, $g^{-1} h \in C$, so $gC = hC$. This is a contradiction, so $gc < hc'$.

Two different cosets are comparable, since their elements are. The relation $<$ on $G/C$ is not reflexive. Let $gC < hC < kC$, so $g < h < k$. If $gC = kC$, then $1 < g^{-1} h < g^{-1} k \in C$, so $g^{-1} h \in C$ and $gC = hC$, which is false. So $gC < kC$. Let $gC < hC$ and $k \in G$. Then $kg < kh$ and $gk < hk$. Also $(kg)^{-1} kh = g^{-1} h \notin C$, so $kgC \ne khC$. Since $C$ is normal, $k^{-1} g^{-1} h k \in C$ would give $g^{-1} h \in C$, so $gkC \ne hkC$. So the order $\le$, meaning $<$ or $=$, is total, and both multiplications keep it. Finally, if $g \le h$ and $gC \ne hC$, then $g < h$ and $gC < hC$.
:::

::: example ex:ogh-lex-convex (The lexicographic plane)
In $\mathbb{Z} \times \mathbb{Z}$ with the lexicographic order, the subgroup $C = \{0\} \times \mathbb{Z}$ is convex. Indeed, $(0, 0) \le (a, b) \le (0, c)$ gives $a \ge 0$ and $a \le 0$, so $a = 0$. The subgroup $\mathbb{Z} \times \{0\}$ is not convex, since $(0, 0) < (0, 1) < (1, 0)$. The map $(a, b) + C \mapsto a$ is an isomorphism of ordered groups from the quotient onto $\mathbb{Z}$. The subgroup $C$ and the quotient are Archimedean, and the whole group is not. @exr:ogh-lex-convex shows that $\{(0, 0)\}$, $C$ and the whole group are the only convex subgroups. @fig:ogh-convex shows the same chain one dimension higher.
:::

::: figure fig:ogh-convex {fig=a14-ogh-convex width=0.75}
Four convex subgroups of $\mathbb{Z}^3$ with the lexicographic order, a chain: $\{(0, 0, 0)\} \subset \{0\} \times \{0\} \times \mathbb{Z} \subset \{0\} \times \mathbb{Z} \times \mathbb{Z} \subset \mathbb{Z}^3$. Here each factor $\{0\}$ is the zero subgroup of $\mathbb{Z}$. Each quotient of one by the previous one is a copy of $\mathbb{Z}$.
:::

::: example ex:ogh-z3-quotients (Quotients of the lexicographic ℤ³)
Order $\mathbb{Z}^3$ lexicographically, and let $C_1 = \{0\} \times \{0\} \times \mathbb{Z}$ and $C_2 = \{0\} \times \mathbb{Z}^2$. Both are convex, as in @ex:ogh-lex-convex, and normal. By @prop:ogh-quotient, the coset of $(a, b, c)$ modulo $C_1$ is positive exactly when $(a, b) > (0, 0)$. So $(a, b, c) + C_1 \mapsto (a, b)$ identifies $\mathbb{Z}^3/C_1$ with the lexicographic plane, which is not Archimedean. In the same way $\mathbb{Z}^3/C_2$ is a copy of $\mathbb{Z}$. @exr:ogh-maximal explains the difference: $C_2$ is a maximal proper convex subgroup, and $C_1$ is not.
:::

Archimedean classes measure the pieces directly. For $g, h > 1$ in an ordered group, put $g \asymp h$ when $g \le h^n$ and $h \le g^n$ for some $n \ge 1$. This relation is reflexive and symmetric. For transitivity, let $g \le h^n$, $h \le g^n$, $h \le k^q$ and $k \le h^q$. Then $g \le h^n \le k^{qn}$ and $k \le h^q \le g^{nq}$, so $g \asymp k$. The classes of $\asymp$ are the Archimedean classes of $G$. A group $G \ne \{1\}$ is Archimedean exactly when it has one class. Indeed, let $G$ be Archimedean and $g, h > 1$. Then $g < h^n$ and $h < g^q$ for some $n$ and $q$. The powers of $g$ and $h$ increase, so $p = \max(n, q)$ gives $g < h^p$ and $h < g^p$. Conversely, let there be one class, $1 < a$ and $b \in G$. If $b \le 1$, then $b < a$. If $b > 1$, then $b \le a^n < a^{n+1}$ for some $n$.

For abelian groups the classes match convex subgroups. Let $G$ be abelian, written additively, and put $\lvert h \rvert = \max(h, -h)$. Then $h + h' \le \lvert h \rvert + \lvert h' \rvert$ and $-(h + h') \le \lvert h \rvert + \lvert h' \rvert$, so $\lvert h + h' \rvert \le \lvert h \rvert + \lvert h' \rvert$. For $g > 0$ let
$$ C_g = \{ h \in G : \lvert h \rvert \le ng \text{ for some } n \ge 1 \} . $$ {#eq:ogh-cg}
It is a subgroup: $0 \in C_g$, $\lvert -h \rvert = \lvert h \rvert$, and $\lvert h \rvert \le ng$ and $\lvert h' \rvert \le n'g$ give $\lvert h + h' \rvert \le (n + n')g$. It is convex: $0 \le k \le h \in C_g$ gives $k \le \lvert h \rvert \le ng$. Let $D$ be a convex subgroup that contains $g$, and let $\lvert h \rvert \le ng$. Then $-ng \le h \le ng$ with $\pm ng \in D$, so $h \in D$. So $C_g$ is the smallest convex subgroup that contains $g$. For $g, h > 0$, $g \asymp h$ holds exactly when $C_g = C_h$. Indeed, $h \le ng$ says $h \in C_g$, that is, $C_h \subseteq C_g$, and the same holds with $g$ and $h$ exchanged.

In $\mathbb{Z} \times \mathbb{Z}$ with the lexicographic order there are two classes, $\{(0, b) : b > 0\}$ and $\{(a, b) : a > 0\}$.

The next theorem places each ordered abelian group inside a lexicographic product of copies of $\mathbb{R}$, one copy for each Archimedean class. We state it without proof. Write the group $G$ additively, and let $\Gamma$ be the set of its Archimedean classes. Order $\Gamma$ so that the class of $g$ comes before the class of $h$ when $nh < g$ for all $n \ge 1$. Let $H$ be the set of the functions $f \colon \Gamma \to \mathbb{R}$ whose support $\{ \gamma : f(\gamma) \ne 0 \}$ is well ordered. It is a group under addition. Put $f > 0$ when $f(\gamma_0) > 0$ for the first element $\gamma_0$ of the support.

::: theorem thm:ogh-hahn (Hahn's embedding theorem) {lean="none: Mathlib has hahnEmbedding_isOrderedAddMonoid and hahnEmbedding_isOrderedModule at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Let $G$ be an ordered abelian group. Then $H$ is an ordered group, and there is an injective homomorphism $G \to H$ that keeps the order. One such homomorphism sends each $g > 0$ to a function whose support starts at the class of $g$.
:::

The theorem carries the name of Hahn, from his paper of 1907 [@hahn1907]; this book did not open that paper. We take the statement from Mathlib. Its file HahnEmbedding.lean embeds each linearly ordered abelian group into the Hahn series $\mathrm{Lex}\, \mathbb{R}[[\Omega]]$, where $\Omega$ is the set of the finite Archimedean classes. The theorem `hahnEmbedding_isOrderedAddMonoid` also says that the first point of the support of the image of $a$ gives the class of $a$ [@mathlib2026]. The file credits a note of Clifford of 1954. Mathlib also has a form for ordered modules, `hahnEmbedding_isOrderedModule`. For an Archimedean group, $\Gamma$ has one point and the theorem becomes the abelian case of @thm:ogh-holder. @fig:ogh-hahn draws the picture.

::: figure fig:ogh-hahn {fig=a14-ogh-hahn width=0.85}
A schematic picture of @thm:ogh-hahn. An element of $G$ becomes a row of real coefficients, one for each Archimedean class, with the classes of the larger elements on the left. The sign of the first coefficient that is not $0$ decides the sign of the element.
:::

::: check chk:ogh-convex

1. Is $2\mathbb{Z}$ a convex subgroup of $\mathbb{Z}$?
2. Find the Archimedean classes of $\mathbb{Z}^3$ with the lexicographic order.
:::
