---
title: The collineation group
---

The fundamental theorem gives the group of all collineations of $\mathbf{P}(V)$. If $f$ is $\sigma$-semilinear and $g$ is $\tau$-semilinear, then $f(g(x\alpha)) = f(g(x)\tau(\alpha)) = f(g(x))\sigma(\tau(\alpha))$. So $f \circ g$ is $\sigma\tau$-semilinear.

::: definition def:fprj-pgammal (Semilinear groups) {lean="none: Mathlib has the general linear group and the action of PGL on a projective space over a field, but no semilinear groups; the tie waits for Math3/G25/Ch04ProjectiveFundamentalTheorem.lean"}
Let $V$ be a vector space over $D$. The group $\Gamma\mathrm{L}(V)$ consists of the bijective semilinear maps $V \to V$. The **projective semilinear group** $\mathrm{P}\Gamma\mathrm{L}(V)$ is the group of the maps $\mathbf{P}(f)$ with $f \in \Gamma\mathrm{L}(V)$, and $\mathrm{PGL}(V)$ is its subgroup of the $\mathbf{P}(f)$ with $f \in \mathrm{GL}(V)$. For $V = D^n$ we write $\Gamma\mathrm{L}_n(D)$, $\mathrm{P}\Gamma\mathrm{L}_n(D)$ and $\mathrm{PGL}_n(D)$.
:::

If $\dim V \ge 3$, then by @thm:fprj-fundamental the group $\mathrm{P}\Gamma\mathrm{L}(V)$ consists of all the collineations of $\mathbf{P}(V)$.

*What is divided out.* Let $\dim V \ge 2$. The map $f \mapsto \mathbf{P}(f)$ is a homomorphism from $\Gamma\mathrm{L}(V)$ onto $\mathrm{P}\Gamma\mathrm{L}(V)$. By part 2 of @thm:fprj-fundamental its kernel is the group of the maps $\mu_c(x) = xc$ with $c \in D^{\times}$, and $c \mapsto \mu_{c^{-1}}$ is an isomorphism from $D^{\times}$ onto this group. The map $\mu_c$ is linear if and only if $c \in Z(D)$ (@ex:fprj-scalar). So
$$ \mathrm{P}\Gamma\mathrm{L}(V) \cong \Gamma\mathrm{L}(V) / \{\mu_c : c \in D^{\times}\}, \qquad \mathrm{PGL}(V) \cong \mathrm{GL}(V) / \{\mu_c : c \in Z(D)^{\times}\} . $$
For central $c$ the map $\mu_c$ of $D^n$ is the matrix $cI$, so $\mathrm{PGL}_n(D)$ is $\mathrm{GL}_n(D)$ modulo these matrices, as in @def:pmap-pgl for a field.

Take care: for $c \in D$ not central, the matrix $cI$ gives the linear map $x \mapsto cx$. It is not $\mu_c$, and it moves points (@ex:fprj-quaternion-frame).

*Matrices.* By @eq:fprj-coordinates each $f \in \Gamma\mathrm{L}_n(D)$ is $x \mapsto A\sigma(x)$ with $A \in \mathrm{GL}_n(D)$ and $\sigma \in \operatorname{Aut}(D)$, and $f$ determines $A$ and $\sigma$. The product of $(A, \sigma)$ and $(B, \tau)$ is $x \mapsto A\sigma(B\tau(x)) = A\sigma(B)\,\sigma\tau(x)$, where $\sigma(B)$ applies $\sigma$ to each entry. So $(A, \sigma)(B, \tau) = (A\sigma(B), \sigma\tau)$, and $\Gamma\mathrm{L}_n(D)$ is the semidirect product of $\mathrm{GL}_n(D)$ and $\operatorname{Aut}(D)$.

*The quotient.* Let $n \ge 2$. If $\mathbf{P}(f) = \mathbf{P}(f')$, then the automorphisms of $f$ and $f'$ differ by an inner automorphism. So $\mathbf{P}(f) \mapsto \sigma$ is a well defined homomorphism from $\mathrm{P}\Gamma\mathrm{L}_n(D)$ onto $\operatorname{Aut}(D) / \operatorname{Inn}(D)$. Its kernel is $\mathrm{PGL}_n(D)$. If the automorphism of $f$ is $\alpha \mapsto c^{-1}\alpha c$, then $x \mapsto f(x)c^{-1}$ is linear, and it gives the same collineation. So
$$ \mathrm{P}\Gamma\mathrm{L}_n(D) / \mathrm{PGL}_n(D) \cong \operatorname{Aut}(D) / \operatorname{Inn}(D) . $$ {#eq:fprj-quotient}
For a field $\operatorname{Inn}(D) = 1$.

In finite dimension a weaker hypothesis than "lines onto lines" is enough.

::: proposition prop:fprj-one-way (Collinear points to collinear points) {lean="none: this library has not stated it yet"}
Let $V$ and $V'$ have the same finite dimension $n \ge 3$, over $D$ and $D'$. Let $\varphi \colon \mathbf{P}(V) \to \mathbf{P}(V')$ be a bijection such that the images of three points on a line are on a line. Then $\varphi$ maps each line onto a line. So $\varphi = \mathbf{P}(f)$ for a bijective semilinear $f$.
:::

::: proof
*Spans.* For a finite set $S$ of points we show $\varphi(\langle S \rangle) \subseteq \langle \varphi(S) \rangle$ by induction on $|S|$. For one point there is nothing to show. Let $S = S_0 \cup \{P\}$. If $P \in \langle S_0 \rangle$, there is nothing new. If not, then by @lem:vebl-join each point $R \ne P$ of $\langle S \rangle$ is on a line $PQ$ with $Q \in \langle S_0 \rangle$. By induction $\varphi(Q) \in \langle \varphi(S_0) \rangle$, and $\varphi(R)$ is on the line through $\varphi(P)$ and $\varphi(Q)$. So $\varphi(R) \in \langle \varphi(S) \rangle$.

*Bases go to bases.* Let $B$ be the set of the points of a basis of $V$. Then $\langle B \rangle = \mathbf{P}(V)$, and $\varphi$ is onto, so $\langle \varphi(B) \rangle = \mathbf{P}(V')$. Let $\varphi(B) = \{[w_1], \dots, [w_n]\}$. By @prop:vebl-linear-dimension the $n$ vectors $w_i$ span $V'$. Since $\dim V' = n$, they are a basis.

*Lines.* Let $l$ be a line with points $P \ne Q$. The images of the points of $l$ are on the line $l' = \varphi(P)\varphi(Q)$. Let $R'$ be a point of $l'$, and let $R = \varphi^{-1}(R')$. If $R \notin l$, then we extend $P$, $Q$, $R$ to the points of a basis of $V$, and by the last step $\varphi(P)$, $\varphi(Q)$ and $R'$ are not on a line. This is false, so $R \in l$, and $\varphi(l) = l'$. The last claim is @thm:fprj-fundamental.
:::

::: corollary cor:fprj-order (The order of the collineation group) {lean="none: Mathlib has Projectivization.card_of_finrank for the number of points, but not the collineations; the tie waits for Math3/G25/Ch04ProjectiveFundamentalTheorem.lean"}
Let $q = p^e$ with a prime $p$, and let $n \ge 2$. Then
$$ |\mathrm{PGL}_n(\mathbb{F}_q)| = q^{n(n-1)/2} \prod_{i=2}^{n} (q^i - 1), \qquad |\mathrm{P}\Gamma\mathrm{L}_n(\mathbb{F}_q)| = e \cdot |\mathrm{PGL}_n(\mathbb{F}_q)| . $$
If $n \ge 3$, then $\mathrm{P}\Gamma\mathrm{L}_n(\mathbb{F}_q)$ is the group of all collineations of $\mathbf{P}^{n-1}(\mathbb{F}_q)$.
:::

::: proof
An invertible matrix has $n$ independent columns. The column $i + 1$ can be each vector outside the span of the first $i$ columns, so there are $q^n - q^i$ choices. So
$$ |\mathrm{GL}_n(\mathbb{F}_q)| = \prod_{i=0}^{n-1} (q^n - q^i) = q^{n(n-1)/2} \prod_{j=1}^{n} (q^j - 1) . $$
The field is commutative, so we divide by the $q - 1$ matrices $cI$ with $c \ne 0$. This removes the factor $q - 1$ for $j = 1$. Each automorphism of $\mathbb{F}_q$ fixes the prime field $\mathbb{F}_p$, so by @thm:ffld-galois-cyclic there are $e$ of them. By @eq:fprj-quotient the group $\mathrm{P}\Gamma\mathrm{L}_n(\mathbb{F}_q)$ has $e$ cosets of $\mathrm{PGL}_n(\mathbb{F}_q)$. The last claim is @thm:fprj-fundamental.
:::

For $n = 3$ we get $|\mathrm{PGL}_3(\mathbb{F}_q)| = q^3(q^2 - 1)(q^3 - 1)$. The program checks the formula against the matrices for $q = 2, 3, 4$ and against the search of all collineations for $q = 2, 3, 4$.

| $q$ | $2$ | $3$ | $4$ | $5$ | $7$ |
| --- | --- | --- | --- | --- | --- |
| $\lvert \mathrm{PGL}_3(\mathbb{F}_q) \rvert$ | $168$ | $5616$ | $60480$ | $372000$ | $5630688$ |
| collineations of $\mathbf{P}^2(\mathbb{F}_q)$ | $168$ | $5616$ | $120960$ | $372000$ | $5630688$ |

So the factor $2$ of @sec:fprj-opening is $e = 2$ for $q = 2^2$.

::: check chk:fprj-groups
1. Show that $x \mapsto xi$ on $\mathbb{H}^2$ is not linear, and that $x \mapsto ix$ is linear.
2. Why is each collineation of the Fano plane $\mathbf{P}^2(\mathbb{F}_2)$ a projective transformation?
3. In the proof of @prop:fprj-one-way, why does the step of the induction treat the case $P \in \langle S_0 \rangle$ apart?
:::
