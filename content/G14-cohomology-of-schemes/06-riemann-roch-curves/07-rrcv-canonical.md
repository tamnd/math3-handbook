---
title: Special divisors and the canonical curve
---

In this section $k$ is algebraically closed, and $C$ is a smooth connected curve of genus $g \geq 2$ over $k$ with a canonical divisor $K$.

## Clifford's bound

If $h^1(D) = 0$, then $h^0(D) = \deg D + 1 - g$, and there is nothing left to ask. An effective divisor $D$ with $h^1(D) = h^0(K - D) > 0$ is a **special divisor**. By @cor:rrcv-vanishing its degree is at most $2g - 2$.

::: lemma lem:rrcv-sum (Sections of a sum) {lean="none: Mathlib has no complete linear systems on a curve"}
Let $D$ and $E$ be divisors on $C$ with $h^0(D) > 0$ and $h^0(E) > 0$. Then $h^0(D) + h^0(E) \leq h^0(D + E) + 1$.
:::

::: proof
Let $a = h^0(D)$, $b = h^0(E)$ and $c = h^0(D + E)$. The product of sections is not $0$ if both factors are not $0$. So it gives a morphism $\mathbb{P}^{a-1} \times \mathbb{P}^{b-1} \to \mathbb{P}^{c-1}$. A point of $\mathbb{P}^{c-1}$ is an effective divisor $F \sim D + E$. The points over it are the ways to write $F$ as a sum of an effective divisor $\sim D$ and an effective divisor $\sim E$. There are only finitely many. So the image has the dimension $(a - 1) + (b - 1)$ by @thm:mph-fibre-dimension, and this is at most $c - 1$.
:::

We call $C$ a **hyperelliptic curve over a field** if there is a divisor $G$ of degree $2$ on $C$ with $h^0(G) = 2$. Note that $h^0(P) = 1$ for each point $P$. For if $h^0(P) = 2$, then there is a finite morphism $C \to \mathbb{P}^1$ of degree $1$, which is an isomorphism, and $g = 0$. So $h^0(G - P) = 1$ for all $P$, and by @lem:rrcv-test the sections of $\mathcal{O}_C(G)$ give a morphism $C \to \mathbb{P}^1$ of degree $2$. Conversely the fibres of such a morphism are divisors like $G$. A curve of genus $2$ is hyperelliptic with $G = K$.

The next theorem is **Clifford's theorem for curves** over a field.

::: theorem thm:rrcv-clifford (Clifford) {lean="none: Mathlib has no complete linear systems on a curve"}
Let $k$ be algebraically closed, $C$ a smooth connected curve of genus $g \geq 2$ over $k$, and $D$ a special divisor on $C$.

1. We have $h^0(D) - 1 \leq \frac{1}{2}\deg D$.
2. If equality holds, then $D = 0$, or $D \sim K$, or $C$ is hyperelliptic and $D \sim rG$ with $r = h^0(D) - 1$.
3. If $C$ is hyperelliptic, then the class of $G$ is unique, $K \sim (g - 1)G$, and $h^0(rG) = r + 1$ for $0 \leq r \leq g - 1$.
:::

::: proof
The plan is as follows.

- Part 1 is @lem:rrcv-sum for $D$ and $K - D$, together with the theorem of Riemann and Roch.
- For part 2 we make $D$ smaller and keep the equality, until we reach a divisor $G$ of degree $2$ with $h^0(G) = 2$.
- Then we add copies of $G$ to $D$ up to the degree $2g - 2$ and compare with $K$.
- This comparison also gives part 3.

*Part 1.* The lemma gives $h^0(D) + h^0(K - D) \leq h^0(K) + 1 = g + 1$. By @eq:rrcv-divisor-form $h^0(D) - h^0(K - D) = \deg D + 1 - g$. The sum is $2h^0(D) \leq \deg D + 2$.

*A smaller divisor.* Let $r = h^0(D) - 1$ and $\deg D = 2r$. Then $h^0(K - D) = g - r$ and $\deg(K - D) = 2(g - 1 - r)$. Let $D \neq 0$ and $D \not\sim K$. So $1 \leq r$, and $r \leq g - 2$, because a divisor of degree $0$ with a nonzero section is $\sim 0$. We show by induction on $r$ that there is a divisor $G$ of degree $2$ with $h^0(G) = 2$. For $r = 1$ take $G = D$. Let $r \geq 2$. Choose an effective divisor $E \sim K - D$, a point $P$ in $E$ and a point $Q$ not in $E$. Since $h^0(D - P - Q) \geq r - 1 > 0$, we may replace $D$ by an effective divisor $\sim D$ that contains $P$ and $Q$. Let $D'$ be the largest divisor with $D' \leq D$ and $D' \leq E$. It contains $P$, and it does not contain $Q$, so $0 < \deg D' < \deg D$. In the constant sheaf $K(C)$ the subsheaves $\mathcal{O}_C(D)$ and $\mathcal{O}_C(E)$ have the intersection $\mathcal{O}_C(D')$ and the sum $\mathcal{O}_C(D + E - D')$. This gives the exact sequence
$$ 0 \to \mathcal{O}_C(D') \to \mathcal{O}_C(D) \oplus \mathcal{O}_C(E) \to \mathcal{O}_C(D + E - D') \to 0 . $$ {#eq:rrcv-clifford-sequence}
Since $D + E \sim K$, we get $g + 1 = h^0(D) + h^0(E) \leq h^0(D') + h^0(K - D')$. The lemma gives the opposite inequality. So equality holds, and as in part 1 it follows that $h^0(D') - 1 = \frac{1}{2}\deg D'$. Also $D'$ is special, because $D' \leq D$. Its degree is less than $2r < 2g - 2$, so $D' \not\sim K$. By induction $G$ exists.

*Comparison with $K$.* Let $G$ be any divisor of degree $2$ with $h^0(G) = 2$, and let $F$ be effective with $\deg F = 2r$ and $h^0(F) = r + 1$, where $0 \leq r \leq g - 1$. By @lem:rrcv-sum each copy of $G$ that we add raises $h^0$ by at least $1$. So $F' = F + (g - 1 - r)G$ has the degree $2g - 2$ and $h^0(F') \geq g$. Then $h^0(K - F') = h^0(F') - (2g - 2) - 1 + g \geq 1$ and $\deg(K - F') = 0$, so $F' \sim K$. For $F = 0$ this says $(g - 1)G \sim K$. We subtract and get $F \sim rG$.

*Parts 2 and 3.* With $F = D$ this is part 2. With $r = 1$ and $F$ another divisor of degree $2$ with $h^0(F) = 2$ we get $F \sim G$. By @lem:rrcv-sum $h^0(rG) \geq r + 1$. For $r \leq g - 1$ the divisor $(g - 1 - r)G \sim K - rG$ has a section, so $rG$ is special, and part 1 gives equality.
:::

::: figure fig:rrcv-clifford {fig=g14-rrcv-clifford width=0.95}
Degree and $h^0 - 1$ of the effective divisors on a curve of genus $6$. Nonspecial divisors lie on the line on the right. Special divisors lie between this line and the line of Clifford. Only $0$, $K$ and the sums of the hyperelliptic pencil reach the upper line.
:::

@fig:rrcv-clifford shows the possible pairs. Outside of the triangle the degree determines $h^0$.

## The canonical map

::: theorem thm:rrcv-canonical (Canonical map) {lean="none: Mathlib has no complete linear systems on a curve"}
Let $k$ be algebraically closed and $C$ a smooth connected curve of genus $g \geq 2$ over $k$.

1. The sheaf $\Omega_C$ is generated by its sections. So it gives a morphism $\varphi_K : C \to \mathbb{P}^{g-1}_k$.
2. The morphism $\varphi_K$ is a closed immersion if and only if $C$ is not hyperelliptic. Then the image has the degree $2g - 2$.
3. If $C$ is hyperelliptic, then $\varphi_K$ is the morphism $C \to \mathbb{P}^1$ of degree $2$, followed by the embedding of $\mathbb{P}^1$ by the sections of $\mathcal{O}(g - 1)$.
:::

::: proof
For an effective divisor $D$ the theorem of Riemann and Roch gives
$$ h^0(K - D) = g - \deg D + (h^0(D) - 1) . $$ {#eq:rrcv-canonical-span}

1. For $D = P$ we have $h^0(D) = 1$, so $h^0(K - P) = g - 1$. Use @lem:rrcv-test.
2. For $D = P + Q$ we get $h^0(K - P - Q) = g - 2$ if and only if $h^0(P + Q) = 1$. This holds for all $P$ and $Q$ if and only if $C$ is not hyperelliptic. Again @lem:rrcv-test gives the claim.
3. Let $\psi : C \to \mathbb{P}^1$ be the morphism of $G$. By @thm:rrcv-clifford $\Omega_C \cong \psi^\ast\mathcal{O}(g - 1)$. The pullback $H^0(\mathbb{P}^1, \mathcal{O}(g - 1)) \to H^0(C, \Omega_C)$ is injective, and both spaces have the dimension $g$.
:::

If $C$ is not hyperelliptic, the image of $\varphi_K$ is the **canonical curve in projective space**. Every isomorphism between two such curves comes from a linear map, because $\Omega_C$ needs no choice. For an effective $D$ the number $h^0(K - D)$ is the dimension of the space of linear forms that vanish on $D$. So @eq:rrcv-canonical-span says that a divisor of degree $d$ on the canonical curve spans a space of dimension $d - h^0(D)$. A divisor that moves in a pencil has dependent points.

## Low genus

::: proposition prop:rrcv-low-genus (Canonical curves of genus 3, 4 and 5) {lean="none: Mathlib has no complete linear systems on a curve"}
Let $k$ be algebraically closed, and let $C \subset \mathbb{P}^{g-1}_k$ be a canonical curve of genus $g$.

1. For $g = 3$ the curve $C$ is a smooth plane quartic. Conversely each smooth plane quartic is a canonical curve of genus $3$.
2. For $g = 4$ there is exactly one quadric that contains $C$. It is irreducible, and $C$ is its intersection with a cubic surface. Conversely each smooth complete intersection of type $(2, 3)$ in $\mathbb{P}^3_k$ is a canonical curve of genus $4$.
3. For $g = 5$ the curve $C$ lies on three linearly independent quadrics. If three such quadrics meet in a scheme of dimension $1$, then $C$ is this scheme. Conversely each smooth complete intersection of three quadrics in $\mathbb{P}^4_k$ is a canonical curve of genus $5$, and it has no divisor $D$ of degree $3$ with $h^0(D) = 2$.
:::

::: proof
For $m \geq 2$ we have $h^0(C, \mathcal{O}_C(m)) = h^0(mK) = (2m - 1)(g - 1)$, by @cor:rrcv-vanishing. No linear form vanishes on $C$.

*The converse statements.* Let $Z$ be a smooth complete intersection of the type $(4)$ in $\mathbb{P}^2$, $(2, 3)$ in $\mathbb{P}^3$ or $(2, 2, 2)$ in $\mathbb{P}^4$. By @eq:sdua-complete-intersection $\Omega_Z \cong \mathcal{O}_Z(1)$. By @thm:cpsp-intersection $h^0(\mathcal{O}_Z) = 1$, and the sections of $\mathcal{O}_Z(1)$ are the linear forms, without relations. So $Z$ is connected, $g = h^0(\Omega_Z)$ is $3$, $4$ or $5$, and the embedding is the canonical map. By @thm:rrcv-canonical $Z$ is not hyperelliptic.

1. The degree of $C$ in $\mathbb{P}^2$ is $2g - 2 = 4$.
2. There are $10$ quadratic monomials in four variables, and $h^0(\mathcal{O}_C(2)) = 9$. So a quadratic form $F$ vanishes on $C$. It is irreducible, because no linear form vanishes on $C$. Let $F'$ be a second quadratic form that vanishes on $C$ and is no multiple of $F$. Then $Z = V_+(F, F')$ is a complete intersection of dimension $1$ that contains $C$, and $\mathcal{O}_Z(1)$ has the degree $4$. By part 2 of @thm:rrcv-degree this is at least the degree $6$ of $C$, which is false. So $F$ is unique.

   There are $20$ cubic monomials, and $h^0(\mathcal{O}_C(3)) = 15$. So the cubic forms that vanish on $C$ have at least the dimension $5$, and the multiples of $F$ have the dimension $4$. Let $G$ be a cubic form that vanishes on $C$ and is no multiple of $F$. Then $Z = V_+(F, G)$ is a complete intersection that contains $C$. By @thm:cpsp-intersection and by the theorem of Riemann and Roch
$$ \chi(\mathcal{O}_Z(m)) = 6m - 3 = \chi(\mathcal{O}_C(m)) . $$ {#eq:rrcv-genus-four}
   So the kernel of $\mathcal{O}_Z \to \mathcal{O}_C$ has the Euler characteristic $0$ after each twist. For large $m$ its twist is generated by sections and has no $H^1$ (@thm:sfin-serre). So the kernel is $0$, and $C = Z$.
3. There are $15$ quadratic monomials in five variables, and $h^0(\mathcal{O}_C(2)) = 12$. So at least three independent quadrics contain $C$. If three of them meet in a scheme $Z$ of dimension $1$, it is a complete intersection, and $\chi(\mathcal{O}_Z(m)) = 8m - 4 = \chi(\mathcal{O}_C(m))$. So $C = Z$ as in part 2.

   Now let $C$ be the intersection of three quadrics, and let $D$ be effective of degree $3$ with $h^0(D) = 2$. By @eq:rrcv-canonical-span three independent linear forms vanish on $D$. So $D$ lies in a line $\ell$. Each of the quadrics meets $\ell$ in a scheme that contains $D$, which has length $3$. A quadratic form on $\ell$ with this property is $0$. So all three quadrics contain $\ell$, and $\ell \subseteq C$. This is false, because $C$ is irreducible of degree $8$.
:::

::: figure fig:rrcv-genus-four {fig=g14-rrcv-genus-four width=0.9}
A canonical curve of genus $4$ on a smooth quadric. Each line of the two families meets the curve in three points. So the curve has two pencils of degree $3$.
:::

*Pencils on a curve of genus $4$.* If the quadric is smooth, it is $\mathbb{P}^1 \times \mathbb{P}^1$ (@fig:rrcv-genus-four). The two projections give two morphisms $C \to \mathbb{P}^1$ of degree $3$. If the quadric is a cone, there is only one (@exr:rrcv-cone).

## Equations in all genera

How many equations does a canonical curve need in general? The next statement is not proved here, and no proof in this handbook volume rests on it. Its second part is **Petri's theorem**.

::: theorem thm:rrcv-petri (Noether and Petri) {lean="none: the statement is not proved in the text, and Mathlib has no canonical curves"}
Let $C \subset \mathbb{P}^{g-1}_{\mathbb{C}}$ be a canonical curve of genus $g \geq 3$ over $\mathbb{C}$, and let $I_C \subset S = \mathbb{C}[x_1, \dots, x_g]$ be its homogeneous ideal.

1. The maps $S_n \to H^0(C, \Omega_C^{\otimes n})$ are onto for all $n \geq 0$. So $\dim(S/I_C)_n = (2n - 1)(g - 1)$ for $n \geq 2$.
2. The ideal $I_C$ is generated by quadratic forms, unless there is a morphism $C \to \mathbb{P}^1$ of degree $3$ or $C$ is isomorphic to a smooth plane curve of degree $5$.
:::

A proof is in [@berkeschschreyer2015, Theorems 2.1 and 2.2 and Corollary 2.3]. Over an algebraically closed field of any characteristic, Park cites the paper [@saintdonat1973] for the same result [@park2022, p. 1].

For $g = 5$ part 1 says that exactly three independent quadrics contain $C$. The exceptions in part 2 have a geometric reason. A divisor of degree $3$ that moves in a pencil spans a line. As in the proof above, each quadric that contains $C$ contains this line. So by @prop:rrcv-low-genus and part 2 the three quadrics meet in a curve if and only if $C$ has no pencil of degree $3$.

::: check chk:rrcv-canonical

1. Let $D$ be an effective divisor of degree $4$ on a smooth curve of genus $5$. Which values can $h^0(D)$ have, and which one shows that the curve is hyperelliptic?
2. Which of these are canonical curves: a smooth plane quintic, a smooth curve of type $(3, 3)$ on $\mathbb{P}^1 \times \mathbb{P}^1$, a smooth curve of type $(2, 4)$ there?
3. Let $C$ be the curve $y^2 = x^6 + 1$ of genus $2$, in characteristic $0$. What is $\varphi_K$?
:::
