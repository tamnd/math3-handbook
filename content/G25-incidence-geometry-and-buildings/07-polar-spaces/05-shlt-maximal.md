---
title: The maximal ones
---

In the polar space of a form, all maximal totally singular subspaces have the same dimension. This is a form of Witt's theorem in linear algebra. Here we prove it from the axioms, and we find how two maximal singular subspaces can lie to each other. In this section $\mathcal{S}$ is an axiomatic polar space of finite rank $n$. A singular subspace is maximal if no other singular subspace contains it.

## Dimensions

By @thm:shlt-singular each singular subspace $S$ is a projective space, and its subspaces are the singular subspaces in $S$. If $S$ has $d + 1$ independent points $P_0, \dots, P_d$, then
$$ \langle P_0 \rangle \subset \langle P_0, P_1 \rangle \subset \dots \subset \langle P_0, \dots, P_d \rangle $$
is a chain of $d + 1$ different nonempty singular subspaces, so $d + 1 \le n$. So $S$ has a finite basis (@thm:vebl-basis), and $\dim S \le n - 1$. Conversely, a chain $S_1 \subset \dots \subset S_n$ of nonempty singular subspaces has dimensions $0 \le \dim S_1 < \dots < \dim S_n \le n - 1$, so $\dim S_n = n - 1$. So there are singular subspaces of dimension $n - 1$, and they are maximal. Each singular subspace lies in a maximal one: among the singular subspaces that contain it, take one of the largest dimension.

::: lemma lem:shlt-perp-hyperplane (A point sees a hyperplane) {lean="none: this library has not stated it yet"}
Let $S$ be a singular subspace and $p$ a point. Then $p^\perp \cap S$ is $S$ or a hyperplane of $S$.
:::

::: proof
The set $H = p^\perp \cap S$ is a subspace of $S$ by @lem:shlt-span. Let $H \ne S$, and let $P \in S \setminus H$. Let $Q \in S$ with $Q \ne P$. The line $PQ$ lies in $S$, and it meets $p^\perp$ by P2, so it has a point $X \in H$. Here $X \ne P$, so $Q$ is on the line $PX$, which lies in $\langle H, P \rangle$. So $S = \langle H, P \rangle$, and $\dim S = \dim H + 1$. By @prop:vebl-hyperplane the subspace $H$ is a hyperplane of $S$.
:::

## The theorem on maximal subspaces

@fig:shlt-exchange shows the situation of the next theorem. A point $p$ lies outside a maximal singular subspace $M$, and we exchange the part of $M$ that $p$ does not see for the point $p$. The plan, with the letters of @fig:shlt-exchange:

1. The point $p$ sees a hyperplane $H = p^\perp \cap M$ of $M$, and not all of $M$.
2. If $M$ were smaller than a singular subspace $M_0$ of dimension $n - 1$, then exchanges would move $M_0$ closer and closer to $M$. So all maximal singular subspaces have the same dimension.
3. The exchange $W = \langle p, H \rangle$ is again maximal, and it is the only maximal singular subspace through $p$ and $H$.
4. Exchanges also move two maximal singular subspaces apart, until they are disjoint.

::: figure fig:shlt-exchange {fig=g25-shlt-exchange width=0.7}
A maximal singular subspace $M$, here a plane, and a point $p$ outside it. The points of $M$ that are collinear with $p$ form a line $H$. The plane $W$ spanned by $p$ and $H$ is a second maximal singular subspace, and $W \cap M = H$.
:::

::: theorem thm:shlt-maximal (Maximal singular subspaces) {lean="none: this library has not stated it yet"}
Let $\mathcal{S}$ be an axiomatic polar space of finite rank $n$, and let $M$ be a maximal singular subspace.

1. If $p$ is a point that is not in $M$, then $p^\perp \cap M$ is a hyperplane of $M$.
2. All maximal singular subspaces have the dimension $n - 1$.
3. If $p \notin M$ and $H = p^\perp \cap M$, then $W = \langle p, H \rangle$ is a maximal singular subspace with $W \cap M = H$. It is the only maximal singular subspace that contains $p$ and a hyperplane of $M$.
4. There are two disjoint maximal singular subspaces.
:::

::: proof
1. If $p^\perp \cap M = M$, then any two points of $M \cup \{p\}$ are collinear, and by @lem:shlt-span the subspace $\langle p, M \rangle$ is singular. It is larger than $M$, against the maximality. So @lem:shlt-perp-hyperplane gives a hyperplane.
2. Suppose that $\dim M < n - 1$. Among the singular subspaces of dimension $n - 1$ choose $M_0$ such that $\dim (M_0 \cap M)$ is as large as possible. Then $M \not\subseteq M_0$, since $M$ is maximal and has a smaller dimension. Let $p \in M \setminus M_0$. By part 1 for the maximal subspace $M_0$, the set $H_0 = p^\perp \cap M_0$ is a hyperplane of $M_0$. Each point of $M$ is collinear with $p$, so $M_0 \cap M \subseteq H_0$. The subspace $W_0 = \langle p, H_0 \rangle$ is singular by @lem:shlt-span, and $\dim W_0 = \dim H_0 + 1 = n - 1$. Now $W_0 \cap M$ contains $M_0 \cap M$ and the point $p \notin M_0$. So $\dim (W_0 \cap M) > \dim (M_0 \cap M)$, against the choice of $M_0$.
3. Any two points of $\{p\} \cup H$ are collinear, so $W$ is singular by @lem:shlt-span. By parts 1 and 2, $\dim W = \dim H + 1 = n - 1$, so $W$ is maximal. Let $z \in W \cap M$. Then $z \sim p$, since $W$ is singular, so $z \in H$. So $W \cap M = H$. Let $W'$ be a maximal singular subspace with $p \in W'$ and with a hyperplane $H'$ of $M$ in $W'$. Each point of $H'$ is collinear with $p$, so $H' \subseteq H$. Both are hyperplanes of $M$, so $H' = H$. So $W \subseteq W'$, and $W = W'$, since $W$ is maximal.
4. Among all pairs of maximal singular subspaces choose $M, M'$ such that $D = M \cap M'$ has the smallest dimension. Suppose that $D$ has a point $x$. By P3 there is a point $p$ with $p \not\sim x$. Then $p \notin M$ and $p \notin M'$. Let $H' = p^\perp \cap M'$ and $W = \langle p, H' \rangle$. By part 3 the subspace $W$ is maximal, and $x \notin W$, since $x \not\sim p$. Let $z \in W \cap M$. Then $z$ is collinear with each point of $H'$ and with $x$. So $z^\perp \cap M'$ is a subspace of $M'$ that contains the hyperplane $H'$ and the point $x \notin H'$, and so it is $M'$. By part 1, $z \in M'$. So $W \cap M \subseteq D$, and $x \notin W \cap M$. So $W$ and $M$ meet in a smaller dimension than $M$ and $M'$, against the choice.
:::

For the grid, the maximal singular subspaces are the lines, of dimension $1 = n - 1$. A point $p$ off a row $M$ sees one point $H$ of $M$, and $W = \langle p, H \rangle$ is the column of $p$. Two different rows are disjoint.

In the polar space of a form, part 2 says that all maximal totally singular subspaces of $V$ have the dimension $r$. We did not use linear algebra for this.

## The residue of a point

Let $p$ be a point. The lines through $p$ and the singular planes through $p$ form a point-line geometry, where a line through $p$ is on a plane if it lies in it. We call this geometry the **residue** of $p$. In the polar space of a form with $p = \langle x \rangle$, the lines through $p$ are the points of $\mathbf{P}(x^\perp / \langle x \rangle)$ that come from singular vectors. @sec:shlt-counts uses this.

::: proposition prop:shlt-residue (The residue of a point) {lean="none: this library has not stated it yet"}
Let $\mathcal{S}$ be an axiomatic polar space of finite rank $n \ge 3$, and let $p$ be a point. Then the residue of $p$ is an axiomatic polar space of rank $n - 1$. Its singular subspaces are the sets of the lines through $p$ in $T$, for the singular subspaces $T$ of $\mathcal{S}$ with $p \in T$.
:::

::: proof
Two different lines $K, K'$ through $p$ lie in a common singular plane if and only if any two points of $K \cup K'$ are collinear. Then the plane is $\langle K, K' \rangle$, by @lem:shlt-span and @eq:vebl-dimension. So two points of the residue lie on at most one line of the residue, and they are collinear in the residue if and only if $\langle K, K' \rangle$ is singular. For $q \in K$ and $q' \in K'$ with $q, q' \ne p$ this holds if and only if $q \sim q'$, since then $\langle p, q, q' \rangle$ is singular by @lem:shlt-span. The lines through $p$ in a singular plane $E$ correspond to the points of a line of $E$ that does not contain $p$. So each line of the residue has at least three points, and this is P1.

For P2 let $K$ be a line through $p$ and $E$ a singular plane through $p$ with $K \not\subseteq E$. Let $q \in K$ with $q \ne p$. Then $q \notin E$, and by @lem:shlt-perp-hyperplane the set $q^\perp \cap E$ is $E$ or a line. It contains $p$. A line $K'$ through $p$ in $E$ is collinear with $K$ in the residue if and only if $K' \subseteq q^\perp$. If $q^\perp \cap E = E$, this holds for all $K'$. Otherwise it holds only for the line $K' = q^\perp \cap E$.

For P3 let $K$ be a line through $p$ and $q \in K$ with $q \ne p$. By @lem:shlt-separate there is a point $w$ with $w \sim p$ and $w \not\sim q$. Then $pw$ is a line through $p$ that is not collinear with $K$ in the residue.

The residue has a line. Indeed, let $M$ be a maximal singular subspace. If $p \notin M$, then $\langle p, p^\perp \cap M \rangle$ is one by @thm:shlt-maximal. So $p$ lies in a maximal singular subspace, of dimension $n - 1 \ge 2$, and this contains a singular plane through $p$. So the residue is an axiomatic polar space.

For a singular subspace $T$ with $p \in T$ let $\rho(T)$ be the set of the lines through $p$ in $T$. By the first paragraph, $\rho(T)$ is a singular subspace of the residue, and $T$ is the union of $\{p\}$ and of the lines in $\rho(T)$. Conversely, let $R$ be a singular subspace of the residue, and let $T$ be the union of $\{p\}$ and of the lines in $R$. Any two points of $T$ are collinear, by the first paragraph. Let $q \ne q'$ be points of $T$ with $q \sim q'$. If $p$ is on the line $qq'$, then this line is in $R$. Otherwise the plane $E = \langle p, q, q' \rangle$ is singular, and the lines $pq$ and $pq'$ of $R$ span it. Since $R$ is a subspace of the residue, it contains all lines through $p$ in $E$, and these lines cover the line $qq'$. So $T$ is a singular subspace with $\rho(T) = R$.

So $\rho$ is a bijection from the singular subspaces that contain $p$ onto the singular subspaces of the residue, and it keeps inclusions in both directions. A chain of $k$ different nonempty singular subspaces of the residue gives a chain of $k + 1$ singular subspaces of $\mathcal{S}$ that begins with $\{p\}$. So $k \le n - 1$. A maximal singular subspace through $p$ contains a chain of subspaces of dimensions $0, 1, \dots, n - 1$ that begins with $\{p\}$, and this gives $n - 1$ members in the residue. So the rank of the residue is $n - 1$.
:::

::: example ex:shlt-residue-grid (A residue in the quadric of $\mathbf{P}^5(\mathbb{F}_2)$)
Take $Q = x_1 y_1 + x_2 y_2 + x_3 y_3$ on $\mathbb{F}_2^6$. The program finds $35$ singular points, $105$ lines and $30$ singular planes, so the rank is $3$. Let $p = \langle e_1 \rangle$. The residue of $p$ has $9$ points and $6$ lines, and each point is on two lines. Each of its points is collinear with exactly one point of a line that does not contain it. By the remark before @prop:shlt-residue, the residue is the polar space of $x_2 y_2 + x_3 y_3$ on $\langle e_2, f_2, e_3, f_3 \rangle$, the grid over $\mathbb{F}_2$. For $Q = x_0^2 + x_1 y_1 + x_2 y_2 + x_3 y_3$ on $\mathbb{F}_2^7$ the residue of a point has $15$ points and $15$ lines, and the program checks P1, P2 and P3 for it.
:::

::: check chk:shlt-maximal
1. In the alternating form on $\mathbb{F}_2^4$ of @ex:shlt-doily, let $M$ be the line $\{12, 34, 56\}$ and $p = 13$. Find $H = p^\perp \cap M$ and the line $W$ of part 3 of @thm:shlt-maximal.
2. Find a line of @ex:shlt-doily that is disjoint from $\{12, 34, 56\}$.
3. In a polar space of rank $3$ each line has three points and lies in exactly three singular planes. How many lines go through a point? Use @ex:shlt-small.
:::
