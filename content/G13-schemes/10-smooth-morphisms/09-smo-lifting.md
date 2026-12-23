---
title: Lifting
---

## The number of lifts

The equation $x^2 = 2$ has the solution $3$ modulo $7$, the solution $10$ modulo $49$, and the solution $108$ modulo $343$. Each one lifts the solution before. For the circle $x^2 + y^2 = 1$ in @sec:fpr-opening we found that each solution modulo an odd prime $p$ comes from $p$ solutions modulo $p^2$. We now see where the number $p$ comes from.

Let $A \to B$ and $A \to R$ be homomorphisms of rings, let $I \subseteq R$ be an ideal with $I^2 = 0$, and let $\varphi : B \to R/I$ be a homomorphism of $A$-algebras. A *lift* of $\varphi$ is a homomorphism of $A$-algebras $\psi : B \to R$ that gives $\varphi$ modulo $I$. The ideal $I$ is a module over $R/I$, and over $B$ through $\varphi$.

::: lemma lem:smo-lifts (Two lifts differ by a derivation) {lean="none: the proof is long and is left to a later pass"}
If $\psi$ is a lift of $\varphi$, then $\psi' \mapsto \psi' - \psi$ is a bijection from the set of all lifts of $\varphi$ to $\operatorname{Der}_A(B, I) = \operatorname{Hom}_B(\Omega_{B/A}, I)$.
:::

::: proof
Let $\psi'$ be a map $B \to R$ with $D = \psi' - \psi$ in $I$. Then
$$ \psi'(b)\psi'(b') - \psi(b)\psi(b') = \psi(b)D(b') + \psi(b')D(b) + D(b)D(b') = b\,D(b') + b'D(b) , $$
since $I^2 = 0$. So $\psi'$ is multiplicative exactly when $D$ satisfies the product rule. In the same way $\psi'$ is additive exactly when $D$ is, and it is a map of $A$-algebras exactly when also $D = 0$ on $A$.
:::

For the circle over $A = \mathbb{Z}$ take $R = \mathbb{Z}/p^2$ and $I = (p) \cong \mathbb{F}_p$. For odd $p$ the module $\Omega_{B/A} \otimes \mathbb{F}_p$ at a point has the dimension $1$. So there are $p$ lifts if there is one, and one exists by the theorem below. For $p = 2$ the dimension is $2$, since both derivatives $2x$ and $2y$ are $0$. So a point has $4$ lifts or none. Here each of the two points modulo $2$ has $4$ lifts, which gives the $8$ solutions modulo $4$.

## The criterion

In the language of schemes, $T = \operatorname{Spec} R$ is a thickening of first order of $T_0 = \operatorname{Spec} R/I$. A *test square* for a morphism $f : X \to S$ consists of such a pair $T_0 \subseteq T$ and of morphisms $u : T_0 \to X$ and $T \to S$ that agree on $T_0$. A *lift* is an $S$-morphism $T \to X$ whose restriction to $T_0$ is $u$ (@fig:smo-lifting). The theorem below is the **infinitesimal lifting criterion**.

::: figure fig:smo-lifting {fig=g13-smo-lifting width=0.75}
A test square. The point $T_0$ goes to $X$, and its thickening $T$ goes to $S$. A lift is the diagonal arrow: it tells the small vector on $T$ where to go in $X$.
:::

::: theorem thm:smo-lifting (Infinitesimal lifting criterion) {lean="none: the proof is long and is left to a later pass"}
Let $f : X \to S$ be locally of finite presentation.

1. $f$ is smooth exactly when, for each test square, every point of $T$ has an open neighbourhood $T'$ in $T$ such that $u|_{T_0 \cap T'}$ has a lift $T' \to X$.
2. $f$ is unramified exactly when each test square has at most one lift.
3. $f$ is étale exactly when each test square has exactly one lift.
:::

::: proof
The proof has four steps. Linear algebra over $R$ gives the lifts for a standard smooth algebra. Then we glue. In the other direction we use special test squares: the ring $B \oplus \Omega_{B/A}$ for the uniqueness, and $P/J^2$ for the existence.

*Step 1. Standard smooth algebras.* Let $B$ be as in @eq:smo-standard, and let $\varphi : B \to R/I$ be given. Choose $c \in R^n$ that lifts $(\varphi(x_1), \dots, \varphi(x_n))$. Then $f_i(c) \in I$ for all $i$. We look for $h \in I^n$ with $f_i(c + h) = 0$. As $I^2 = 0$, Taylor's formula gives
$$ f_i(c + h) = f_i(c) + \sum_{j = 1}^{n} \frac{\partial f_i}{\partial x_j}(c)\,h_j . $$ {#eq:smo-newton}
Put $h_{r + 1} = \dots = h_n = 0$. We get $r$ linear equations for $h_1, \dots, h_r$. Their determinant is a unit modulo $I$, so it is a unit in $R$, since $I$ is nilpotent. Hence there is a solution in $R^r$, and it lies in $I^r$, because the $f_i(c)$ do. So $\varphi$ has a lift. If $r = n$, then $\Omega_{B/A} = 0$, and the lift is unique by @lem:smo-lifts.

*Step 2. From smooth, unramified and étale to lifts.* Let a test square be given, and let $t \in T$. The spaces of $T$ and $T_0$ are the same. Choose affine open sets $U = \operatorname{Spec} B \ni u(t)$ and $V = \operatorname{Spec} A$ with $f(U) \subseteq V$, and $T' = D(g) \ni t$ in $T$ that is mapped into $U$ and into $V$. A morphism $T' \to X$ that lifts $u$ has its image in $U$. So the lifts on $T'$ are the lifts of $B \to R_g/IR_g$ in the sense of @lem:smo-lifts.

If $f$ is smooth, we can take $B$ standard smooth, and by Step 1 there is a lift on $T'$. If $f$ is unramified, then $\Omega_{B/A} = 0$, and there is at most one lift on each such $T'$. Two lifts on $T$ then agree on a cover of $T$, so they are equal. If $f$ is étale, then we have exactly one lift on each such $T'$. By the uniqueness these lifts agree on intersections, and they glue to a lift on $T$ (@prop:lrs-glue-morphisms).

*Step 3. Uniqueness gives unramified.* Let $U = \operatorname{Spec} B \subseteq X$ and $V = \operatorname{Spec} A \subseteq S$ with $f(U) \subseteq V$. Let $R = B \oplus \Omega_{B/A}$ and $I = \Omega_{B/A}$, with the inclusion $u : \operatorname{Spec} B = U \to X$. The maps $b \mapsto (b, 0)$ and $b \mapsto (b, db)$ give two lifts. If there is only one, then $d = 0$, and $\Omega_{B/A} = 0$.

*Step 4. Existence gives smooth.* Let $x \in X$, and take $U = \operatorname{Spec} B \ni x$ and $V = \operatorname{Spec} A$ with $f(U) \subseteq V$. Write $B = P/J$ with $P = A[x_1, \dots, x_n]$, where $J$ is finitely generated (@prop:mph-presentation). Take $R = P/J^2$, $I = J/J^2$ and $u : \operatorname{Spec} B \to X$ the inclusion. By hypothesis there are $g \in P$ with $g(x) \neq 0$ and a lift on $D(g) \subseteq \operatorname{Spec} P/J^2$. It is a homomorphism of $A$-algebras $B \to (P/J^2)_g$. The image of $g \in B$ differs from $g$ by an element of square zero, so it is a unit. Hence we get
$$ s : B_g \to P_g/J_g^2 $$
whose composition with $P_g/J_g^2 \to B_g$ is the identity. By @thm:smo-sequences and @prop:smo-base-change the map
$$ \beta : J_g/J_g^2 \to B_g \otimes_P \Omega_{P/A} = \bigoplus_{i = 1}^{n} B_g\,dx_i $$
has a linear map $\rho$ with $\rho\beta = 1$. This remains true after the tensor product with $\kappa(x)$. So $J/J^2 \otimes \kappa(x) \to \kappa(x)^n$ is injective. Here we needed the splitting: without it an injective map can lose this property in the tensor product.

Choose $f_1, \dots, f_r \in J$ whose classes are a basis of $J/J^2 \otimes \kappa(x) = J \otimes_P \kappa(x)$. By @prop:qcoh-nakayama they generate $J$ after we invert some $h \in P$ with $h(x) \neq 0$. So $B_h = P_h/(f_1, \dots, f_r)$. The vectors $(\partial f_i/\partial x_j)_j$ in $\kappa(x)^n$ are linearly independent, so some $r \times r$ minor is not $0$ at $x$. By @lem:smo-minor, $f$ is smooth at $x$.

*Conclusion.* Steps 1, 2 and 4 prove part 1, and Steps 2 and 3 prove part 2. If each test square has exactly one lift, then $f$ is smooth by Step 4 and unramified by Step 3. So its relative dimension is $0$, and $f$ is étale.
:::

For a smooth morphism even a global lift $T \to X$ exists, since $T$ is affine. The proof needs the cohomology of quasi-coherent sheaves, and we do not use this [@grothendieck1967].

The criterion speaks about morphisms only and not about equations. So it is useful for formal arguments, as in @exr:smo-etale-maps.

## Hensel's lemma

::: corollary cor:smo-hensel (Hensel's lemma for smooth schemes) {lean="none: the proof is long and is left to a later pass"}
Let $R$ be a complete local ring with maximal ideal $\mathfrak{m}$ and residue field $\kappa$ (@def:acmp-complete-local). Let $X \to \operatorname{Spec} R$ be smooth. Then each $R$-morphism $x_0 : \operatorname{Spec}\kappa \to X$ extends to an $R$-morphism $\operatorname{Spec} R \to X$. If $X$ is étale over $R$, the extension is unique.
:::

::: proof
Choose $U = \operatorname{Spec} B$ that contains the image of $x_0$ and is standard smooth over an affine open set $V$ of $\operatorname{Spec} R$. As $V$ contains the closed point, $V = \operatorname{Spec} R$. A morphism from $\operatorname{Spec} R$ that sends the closed point into $U$ has its image in $U$. So we look for homomorphisms $B \to R$. The kernel $I$ of $R/\mathfrak{m}^{i + 1} \to R/\mathfrak{m}^i$ satisfies $I^2 = 0$ for $i \ge 1$. By Step 1 above we can lift $B \to R/\mathfrak{m}$ to $B \to R/\mathfrak{m}^2$, then to $B \to R/\mathfrak{m}^3$, and so on. Since $R$ is the limit of the $R/\mathfrak{m}^i$, the lifts give $B \to R$. In the étale case each lift is unique.
:::

For $B = R[x]/(f)$ this is A7, @prop:acmp-hensel: the condition $f'(a) \notin \mathfrak{m}$ says that $B$ is étale over $R$ at the point $x = a$ of the closed fibre.

::: example ex:smo-root-two (A square root of $2$)
Let $R = \mathbb{Z}_7$ and $f = x^2 - 2$. At $x = 3$ in $\mathbb{F}_7$ the derivative is $6 \neq 0$. So $\operatorname{Spec} R[x]/(f)$ is étale over $R$ there, and $3$ has exactly one lift modulo each $7^n$. By @eq:smo-newton the next solution is $c + h$ with $2ch = -(c^2 - 2)$. From $c = 3$ we get $6h \equiv -7$ modulo $49$, so $h = 7$ and the solution is $10$. In the same way we get $108$ modulo $343$ and $2166$ modulo $2401$. Indeed $2166^2 - 2 = 1954 \cdot 2401$.
:::

::: check chk:smo-lifting
1. How many solutions modulo $27$ has $x^2 + y^2 = 1$? Use the $4$ solutions modulo $3$.
2. The equation $x^2 = 5$ has a solution modulo $2$ and modulo $4$. Does it have one modulo $8$? Why does @cor:smo-hensel not apply?
3. Let $X \to S$ be an open immersion. Verify part 3 of the theorem.
4. Find the test square that shows that $\operatorname{Spec} k[x, y]/(xy)$ is not smooth over $k$ at the origin. Try $R = k[t]/(t^3)$.
:::
