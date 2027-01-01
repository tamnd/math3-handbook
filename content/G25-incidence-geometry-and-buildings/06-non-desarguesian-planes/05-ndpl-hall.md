---
title: Turn over a regulus
---

The plane of Section 6.1 came from a change of the product. This section makes new planes from a change of a spread. We start with the spread of the field plane $\mathbf{P}^2(\mathbb{F}_{q^2})$, take away $q + 1$ of its members, and put $q + 1$ other subspaces in their place. For $q \ge 3$ the new plane is not Desarguesian. So there is a plane of order $q^2$ without the theorem of Desargues for each prime power $q \ge 3$. Moorhouse calls these planes the Hall planes [@moorhouse2007, Example 3.5].

## The norm of a quadratic extension

Let $q$ be a prime power, $F = \mathbb{F}_q$ and $E = \mathbb{F}_{q^2}$. By @thm:ffld-subfields the field $E$ has exactly one subfield with $q$ elements, namely $\{ a \in E : a^q = a \}$, and we take it as $F$. Each $x \in E$ has $x^{q^2} = x$, by the same theorem with $m = 2$. The map $x \mapsto x^q$ preserves products, and it preserves sums, since $(x + y)^p = x^p + y^p$ in the characteristic $p$. So it is an automorphism of $E$ that fixes exactly the elements of $F$, and applied twice it gives the identity.

The norm of $x \in E$ is
$$ N(x) = x^{q + 1} = x \cdot x^q . $$ {#eq:ndpl-norm}
It lies in $F$, since $N(x)^q = x^q x^{q^2} = x^q x = N(x)$. It is multiplicative, and $N(x) = 0$ only for $x = 0$. Let
$$ U = \{ m \in E : N(m) = 1 \} . $$
By @prop:ffld-generators the group $E^\times$ is cyclic of order $q^2 - 1 = (q - 1)(q + 1)$. Let $g$ generate it. Then $N(g^k) = g^{k(q + 1)} = 1$ exactly when $q^2 - 1$ divides $k(q + 1)$, that is, when $q - 1$ divides $k$. So $U$ has $q + 1$ elements.

The map $x \mapsto x^{q - 1}$ is a homomorphism of $E^\times$. Its kernel is $F^\times$, since $x^{q - 1} = 1$ means $x^q = x$. So its image has $(q^2 - 1)/(q - 1) = q + 1$ elements. The image lies in $U$, since $N(x^{q - 1}) = N(x)^{q - 1} = 1$ for the nonzero element $N(x)$ of $F$. So the image is $U$: each $u \in U$ is $x^{q - 1}$ for exactly $q - 1$ elements $x$, and these form one coset $x_0 F^\times$.

For $q = 3$ we have $E = \mathbb{F}_9$ as in Section 6.1, $N(x) = x^4$, and $U = \{ 1, 2, i, 2i \}$ is the set of the nonzero squares.

## The switched spread

The space $V = E \times E$ is a vector space of dimension $4$ over $F$. The field plane over $E$ has the spread
$$ \Sigma_0 = \{ S_\infty \} \cup \{ S_m : m \in E \}, \qquad S_\infty = \{ (0, y) : y \in E \}, \quad S_m = \{ (x, m x) : x \in E \} , $$
from Section 6.4, for the quasifield $E$. The lines of $A(\Sigma_0)$ are the lines $y = m x + b$ and $x = c$ of the affine plane over $E$, so $\Pi(\Sigma_0)$ is $\mathbf{P}^2(E)$ by @thm:rpp-affine-completion. For $m \in U$ we put
$$ S'_m = \{ (x, m x^q) : x \in E \} . $$

::: theorem thm:ndpl-hall (Hall planes) {lean="none: Mathlib has no spreads of a vector space; the tie waits for Math3/G25/Ch06NonDesarguesianPlanes.lean"}
Let $q$ be a prime power, and let $F$, $E$, $U$, $S_\infty$, $S_m$ and $S'_m$ be as above. Then
$$ \Sigma = \{ S_\infty \} \cup \{ S_m : m \in E, \ m \notin U \} \cup \{ S'_m : m \in U \} $$ {#eq:ndpl-hall-spread}
is a spread of $V$ over $F$ with $q^2 + 1$ members, and $\Pi(\Sigma)$ is a translation plane of order $q^2$.

1. If $q \ge 3$, then the kernel of the translation group of $\Pi(\Sigma)$ consists of the maps $(x, y) \mapsto (c x, c y)$ with $c \in F$, and $\Pi(\Sigma)$ is not Desarguesian.
2. If $q = 2$, then $\Pi(\Sigma)$ is isomorphic to $\mathbf{P}^2(\mathbb{F}_4)$.
:::

The plan of the proof:

1. Each $S'_m$ is a subspace of dimension $2$ over $F$.
2. Two members meet only in $0$, and a count shows that they cover $V$.
3. An element of the kernel has the form $(x, y) \mapsto (f(x), g(y))$, and the members $y = m x$ with $m \notin U$ force $f(x) = g(x) = c x$.
4. The member $S'_1$ forces $c \in F$, and @prop:ndpl-kernel ends the proof.

::: proof
*The members.* The map $x \mapsto x^q$ is additive, and $(a x)^q = a^q x^q = a x^q$ for $a \in F$. So $x \mapsto m x^q$ is a linear map of $E$ over $F$, and $S'_m$ is its graph. So $S'_m$ is a subspace of dimension $2$ over $F$, since $E$ has dimension $2$ over $F$. The same holds for $S_m$ and $S_\infty$. So each member has $q^2$ elements.

*Two members meet in $0$.* A vector of $S_\infty$ has $x = 0$, and then $y = 0$ if it lies in another member. If $(x, m x) = (x, n x)$ with $m \ne n$, or $(x, m x^q) = (x, n x^q)$ with $m \ne n$, then $x = 0$. Let $m \notin U$ and $n \in U$, and let $(x, m x) = (x, n x^q)$ with $x \ne 0$. Then $m = n x^{q - 1}$, and
$$ N(m) = N(n) \, N(x)^{q - 1} = 1 , $$
since $N(x)$ is a nonzero element of $F$. This contradicts $m \notin U$.

*The cover.* The set $\Sigma$ has $1 + (q^2 - q - 1) + (q + 1) = q^2 + 1$ members. Each has $q^2 - 1$ nonzero vectors, and no nonzero vector lies in two of them. So together they hold $(q^2 + 1)(q^2 - 1) = q^4 - 1$ nonzero vectors, and these are all the nonzero vectors of $V$. Two different members $S$ and $S'$ meet in $0$, and $\dim S + \dim S' = 4 = \dim V$, so $V = S \oplus S'$. So $\Sigma$ is a spread of $V$ over $F$. By part 1 of @thm:ndpl-spread the plane $\Pi(\Sigma)$ is a translation plane. A line of $A(\Sigma)$ is a coset of a member, so it has $q^2$ points, and $\Pi(\Sigma)$ has the order $q^2$.

*The kernel, for $q \ge 3$.* By part 1 of @thm:ndpl-spread the map $u \mapsto \tau_u$ identifies $V$ with the translation group $T$, and each member $S$ with a group $T_C$. So by @def:dsrg-kernel an element of the kernel is an additive map $\varphi \colon V \to V$ that maps each member into itself. Let $\varphi$ be such a map. We have $N(0) = 0$, so $0 \notin U$, and $S_0 = E \times 0$ is a member. So is $S_\infty$. So $\varphi(x, 0) = (f(x), 0)$ and $\varphi(0, y) = (0, g(y))$ for two additive maps $f, g \colon E \to E$, and $\varphi(x, y) = (f(x), g(y))$.

Let $B$ be the set of the elements $e \in E$ with $g(e x) = e f(x)$ for all $x \in E$. If $e, e' \in B$, then
$$ g\bigl((e - e') x\bigr) = g(e x) - g(e' x) = e f(x) - e' f(x) = (e - e') f(x) , $$
so $B$ is a subgroup of $(E, +)$. For $m \notin U$ the map $\varphi$ maps $S_m$ into itself, so $g(m x) = m f(x)$ for all $x$, and $m \in B$. So $B$ has at least $q^2 - q - 1$ elements. For $q \ge 3$ this number is more than $q^2 / 2$, since
$$ 2(q^2 - q - 1) - q^2 = q^2 - 2q - 2 = (q - 1)^2 - 3 > 0 . $$
By the theorem of Lagrange the order of $B$ divides $q^2$, so $B = E$. With $e = 1$ we get $g = f$, and then $f(e x) = e f(x)$ for all $e$ and $x$. So $f(x) = c x$ with $c = f(1)$, and $\varphi(x, y) = (c x, c y)$.

Now $1 \in U$, and $\varphi$ maps $S'_1$ into itself. So $(c x, c x^q) \in S'_1$, that is, $c x^q = (c x)^q = c^q x^q$, for all $x$. With $x = 1$ we get $c^q = c$, so $c \in F$. Conversely, for $c \in F$ the map $(x, y) \mapsto (c x, c y)$ is additive, and it maps each member into itself, since the members are subspaces over $F$. So the kernel is a field with $q$ elements. A member has $q^2$ elements, so it has dimension $2$ over the kernel, and $\Pi(\Sigma)$ is not Desarguesian by @prop:ndpl-kernel.

*The case $q = 2$.* Here $E = \mathbb{F}_4$, and $N(x) = x^3 = 1$ for each $x \ne 0$. So $U = E^\times$ and $\Sigma = \{ S_\infty, S_0 \} \cup \{ S'_m : m \ne 0 \}$. Let $\psi(x, y) = (x, y^2)$. This map is additive and bijective. It fixes $S_\infty$ and $S_0$, and
$$ \psi(S'_m) = \{ (x, m^2 x^4) : x \in E \} = \{ (x, m^2 x) : x \in E \} = S_{m^2} . $$
The map $m \mapsto m^2$ is a bijection of $E^\times$. So $\psi$ maps the members of $\Sigma$ onto the members of $\Sigma_0$, and, since it is additive, it maps the cosets of the first onto the cosets of the second. So $\psi$ is an isomorphism from $A(\Sigma)$ onto $A(\Sigma_0)$. By @thm:rpp-affine-completion it extends to an isomorphism from $\Pi(\Sigma)$ onto $\Pi(\Sigma_0) = \mathbf{P}^2(\mathbb{F}_4)$.
:::

For $q \ge 3$ we call $\Pi(\Sigma)$ the **Hall plane** of order $q^2$. The proof used $q \ge 3$ in one place only: it needs more than half of the elements of $E$ as slopes that stay. For $q = 2$ only the slope $0$ stays, and the plane is the field plane again. The new members are subspaces over $F$ but not over $E$: if $e \in E$ and $e (x, m x^q) \in S'_m$ for some $x \ne 0$, then $e m x^q = m e^q x^q$, so $e = e^q$ and $e \in F$. This is why the kernel can shrink to $F$. For $q = 2$ it does not shrink, since the map $\psi$ carries the new members onto subspaces over $E$.

::: example ex:ndpl-hall-nine (The switched spread of order nine)
Let $q = 3$. Then $U = \{ 1, 2, i, 2i \}$, and the ten members of the switched spread are
$$ x = 0 ; \qquad y = m x \text{ for } m \in \{ 0, \ 1 + i, \ 1 + 2i, \ 2 + i, \ 2 + 2i \} ; \qquad y = m x^3 \text{ for } m \in \{ 1, \ 2, \ i, \ 2i \} . $$
For example, the member through $(0, 0)$ and $(1 + i, 1)$ is found as follows. Put $x = 1 + i$. The slope $m = 1/(1 + i) = 2 + i$ is not in $U$, so the member $y = (2 + i) x$ contains the point. As a check, the members $y = m x^3$ give $m = 1/(1 + i)^3 = 1/(1 + 2i) = 2 + 2i$, which is not in $U$, so none of them contains the point.

This plane is the plane of Section 6.1. Let $\psi(x, y) = (x, y^3)$. It is additive and bijective, since $y \mapsto y^3$ is an automorphism of $\mathbb{F}_9$. The near-field plane has the spread of the sets $S_\infty$ and $\{ (x, m \circ x) \}$, that is, $y = m x$ for a square $m$ or $m = 0$, and $y = m x^3$ for a non-square $m$. Now $\psi$ maps $y = m x$ with $m \notin U$ onto $y = m^3 x^3$, and $m^3$ is a non-square or $0$. It maps $y = m x^3$ with $m \in U$ onto $y = m^3 x^9 = m^3 x$, and $m^3$ is a square. The map $m \mapsto m^3$ is a bijection of $\mathbb{F}_9$ that keeps the squares and the non-squares apart. So $\psi$ maps the switched spread onto the spread of the near-field, and as in the case $q = 2$ above the two planes are isomorphic. The plane of Section 6.1 is the Hall plane of order $9$. Moorhouse reaches the same plane from a near-field with the other convention [@moorhouse2007, Example 3.6].
:::

## The regulus

Why does the switch work? The answer lies in the space $\mathbf{P}(V) = \mathbf{P}^3(\mathbb{F}_q)$. A member of $\Sigma_0$ is a subspace of dimension $2$ over $F$, so it is a line of this space. The members of $\Sigma_0$ are $q^2 + 1$ lines, no two with a common point, and each point lies on one of them. The switch takes away the $q + 1$ lines $S_m$ with $m \in U$ and puts in $q + 1$ other lines with the same points.

::: definition def:ndpl-regulus (Regulus) {lean="none: Mathlib has no lines of a projective space over a finite field; the tie waits for Math3/G25/Ch06NonDesarguesianPlanes.lean"}
Let $q$ be a prime power. A **regulus** of $\mathbf{P}^3(\mathbb{F}_q)$ is a set $R$ of $q + 1$ lines with the following two properties. No two lines of $R$ have a common point. Each line that meets three lines of $R$ meets all lines of $R$.
:::

::: proposition prop:ndpl-regulus (The two rulings) {lean="none: this library has not stated it yet"}
Let $q$ be a prime power, and let $R = \{ S_m : m \in U \}$ and $R' = \{ S'_m : m \in U \}$, as sets of lines of $\mathbf{P}(V) = \mathbf{P}^3(\mathbb{F}_q)$.

1. Each line of $R$ meets each line of $R'$ in exactly one point.
2. The lines of $R$ cover the same points as the lines of $R'$, namely the $(q + 1)^2$ points of the quadric $N(x) = N(y)$.
3. The sets $R$ and $R'$ are reguli. A line meets three lines of $R$ if and only if it is a line of $R'$, and a line meets three lines of $R'$ if and only if it is a line of $R$.
:::

::: proof
*Part 1.* Let $m, n \in U$. A vector $(x, m x)$ with $x \ne 0$ lies in $S'_n$ exactly when $m x = n x^q$, that is, $x^{q - 1} = m / n$. The element $m / n$ lies in $U$, so the solutions $x$ form one coset $x_0 F^\times$. So $S_m \cap S'_n = \{ (x, m x) : x \in F x_0 \}$ is a subspace of dimension $1$ over $F$, that is, one point.

*Part 2.* A vector $(x, y) \ne 0$ lies on a line of $R$ exactly when $x \ne 0$ and $y / x \in U$, that is, when $N(y) = N(x)$, since $N(y) = N(x) = 0$ forces $x = y = 0$. It lies on a line of $R'$ exactly when $x \ne 0$ and $y / x^q \in U$. Now $N(x^q) = N(x)^q = N(x)$, so this is again the condition $N(y) = N(x)$. The map $Q(x, y) = N(x) - N(y)$ is a quadratic form on $V$ over $F$: we have $N(a x) = a^2 N(x)$ for $a \in F$, and $N(x + x') - N(x) - N(x') = x x'^q + x^q x'$ is bilinear over $F$. The lines of $R$ hold $(q + 1)(q^2 - 1)$ nonzero vectors, so they cover $(q + 1)(q^2 - 1)/(q - 1) = (q + 1)^2$ points.

*Part 3.* No two lines of $R$ meet, by the proof of @thm:ndpl-hall, and $R$ has $q + 1$ lines. Let $W$ be a line that meets three different lines $L_1$, $L_2$, $L_3$ of $R$, in the points $P_1$, $P_2$, $P_3$. These points are different, since the lines $L_j$ do not meet. The restriction of $Q$ to the plane $W$ of the vector space is a quadratic form $a s^2 + b s t + c t^2$ in two variables, and it vanishes at three points of $W$. A form of this kind with $(a, b, c) \ne 0$ vanishes at most at two points: the points with $t \ne 0$ give the roots $u = s/t$ of $a u^2 + b u + c$, and the point $t = 0$ counts only if $a = 0$, when the polynomial has degree at most $1$. So $Q$ vanishes on $W$, and each point of $W$ lies on a line of $R$, by part 2. The line $W$ is not in $R$, since it meets two lines of $R$ other than itself. So it meets each line of $R$ in at most one point. Its $q + 1$ points lie on $q + 1$ different lines of $R$, and these are all the lines of $R$. So $R$ is a regulus.

Let $P_1$ be as above, and let $W'$ be the line of $R'$ through $P_1$. Suppose $W \ne W'$. Then $W$ and $W'$ span a plane $\pi$ of $\mathbf{P}(V)$. Let $M \ne L_1$ be a line of $R$. It meets $W$, as we have seen, and it meets $W'$, by part 1. The two points are different, since $W \cap W' = \{ P_1 \}$ and $P_1$ lies on $L_1$, not on $M$. So $M$ lies in $\pi$. This holds for the $q \ge 2$ lines of $R$ other than $L_1$, and two of them would meet, since two lines in a plane meet. This is false, so $W = W'$ is a line of $R'$. Conversely, each line of $R'$ meets all lines of $R$, by part 1.

The sets $R$ and $R'$ have the same properties: $q + 1$ lines, no two of which meet, with part 1 and part 2. So the same proof with $R$ and $R'$ exchanged shows that $R'$ is a regulus and that the lines that meet three lines of $R'$ are the lines of $R$.
:::

So the lines of $R$ and the lines of $R'$ are the two families of lines on one quadric, and each line of one family meets each line of the other. @fig:ndpl-regulus shows the real picture of such a quadric, with its two families of lines. The proof of @thm:ndpl-hall did not use the regulus. But the regulus shows where to look for more planes: if a spread of $\mathbf{P}^3(\mathbb{F}_q)$ contains all lines of a regulus, then these lines can be replaced by the lines of the opposite regulus, since both cover the same points [@moorhouse2007, Section 26]. The Hall plane is the first case.

::: figure fig:ndpl-regulus {fig=g25-ndpl-regulus width=0.6}
The two families of lines on the real quadric $x^2 + y^2 = z^2 + 1$. Each line of one family meets each line of the other family, and no two lines of one family meet. Over $\mathbb{F}_q$ each family has $q + 1$ lines, and the switch of @thm:ndpl-hall replaces one family by the other.
:::

::: check chk:ndpl-hall
1. For $q = 3$, find the member of the switched spread through $(0, 0)$ and $(i, 1)$.
2. Which step of the proof of @thm:ndpl-hall fails for $q = 2$? Check that the plane of order $4$ is Desarguesian, in agreement with @prop:ndpl-kernel.
3. Let $q = 3$. Find the point of $\mathbf{P}^3(\mathbb{F}_3)$ in which the lines $S_1$ and $S'_i$ meet.
:::
