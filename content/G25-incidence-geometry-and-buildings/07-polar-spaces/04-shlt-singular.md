---
title: Singular subspaces are projective
---

In the polar space of a form, the singular subspaces are the totally singular subspaces of the vector space. So each of them is a projective space $\mathbf{P}(U)$. In this section we prove the same from the axioms only: each singular subspace of an axiomatic polar space satisfies the axioms V1, V2 and V3 of a [[synthetic-projective-space|synthetic projective space]] (@def:vebl-space). The proofs do not use that the rank is finite.

Let $\mathcal{S}$ be an axiomatic polar space. We use two consequences of P2 again and again. Let $p$ be a point and $L$ a line.

- If $p \notin L$ and $p$ is collinear with two different points of $L$, then $p$ is collinear with all points of $L$. We write $p \perp L$ if $p$ is collinear with all points of $L$, also when $p \in L$.
- The set $p^\perp$ meets each line.

## Three lemmas

::: lemma lem:shlt-separate (Separating two points) {lean="none: this library has not stated it yet"}
Let $a \ne b$ be collinear points. Then there is a point that is collinear with $a$ and not with $b$.
:::

::: proof
Let $L = ab$. By P3 there is a point $z$ with $z \not\sim b$. Then $z \notin L$, and by P2 the point $z$ is collinear with exactly one point $c$ of $L$, where $c \ne b$. If $c = a$, then $z$ is the point that we want. So let $c \ne a$. Let $M = zc$, so $L \cap M = \{c\}$. The point $a$ is not on $M$. Also $c$ is the only point of $M$ that is collinear with $a$, since $a \sim z$ would give a second point of $L$ collinear with $z$.

By P3 there is a point $u$ with $u \not\sim c$. Then $u$ is on neither $L$ nor $M$, and it is collinear with exactly one point $a'$ of $L$ and exactly one point $m'$ of $M$. Here $a' \ne c$ and $m' \ne c$. If $a' = a$, then $u \sim a$ and $u \not\sim b$, and $u$ is the point that we want. So let $a' \ne a$, and let $N = u m'$. The point $a$ is not on $N$, since $a \not\sim u$. So $a$ is collinear with exactly one point $n$ of $N$.

We show that $n \notin L$. If $n \in L$, then $n \sim u$ gives $n = a'$, so $a' \sim m'$. The point $m'$ is not on $L$, and it is collinear with the two points $a'$ and $c$ of $L$. So $m' \perp L$, and $m' \sim a$. But $c$ is the only point of $M$ collinear with $a$, and $m' \ne c$. So $n \notin L$, and in the same way $n \ne m'$.

Now let $n \sim b$. Then $n \notin L$ is collinear with $a$ and with $b$, so $n \perp L$ and $n \sim c$. The point $c$ is not on $N$, since $c \not\sim u$. But $c$ is collinear with the two different points $m'$ and $n$ of $N$, so $c \sim u$. This is a contradiction. So $n \sim a$ and $n \not\sim b$.
:::

::: lemma lem:shlt-hyperbolic (Two points that are not collinear) {lean="none: this library has not stated it yet"}
Let $x \not\sim y$ be points, and let $Y = x^\perp \cap y^\perp$. If $Y$ contains a line, then the points of $Y$ with the lines that lie in $Y$ form an axiomatic polar space.
:::

::: proof
By @lem:shlt-span the set $Y$ is a subspace. So two points of $Y$ that are collinear in $\mathcal{S}$ are collinear in $Y$, since the line through them lies in $Y$. This gives the partial linear space and P1 and P2 at once. There is a line by assumption.

For P3 let $p \in Y$. Then $p \ne x$, since $x \notin y^\perp$. By @lem:shlt-separate there is a point $w$ with $w \sim x$ and $w \not\sim p$. Let $K = xw$. Then $y \notin K$, and $y$ is collinear with exactly one point $q$ of $K$, since $y \not\sim x$. Now $q \sim x$ and $q \sim y$, so $q \in Y$. The point $p$ is not on $K$, since $p \not\sim w$. If $p \sim q$, then $p$ is collinear with the two points $x$ and $q$ of $K$, and so with $w$. This is not the case, so $q$ is a point of $Y$ that is not collinear with $p$.
:::

In the grid of @ex:shlt-grid the set $Y$ has two points and no line. In the polar space of the form $x_1 y_1 + x_2 y_2 + x_3 y_3$ on $F^6$ take $x = e_1$ and $y = f_1$, the unit vectors of $x_1$ and $y_1$. Then $Y$ consists of the singular points of the subspace $\langle e_2, f_2, e_3, f_3 \rangle$, and this is a grid.

::: lemma lem:shlt-perp-line (A point that sees a line) {lean="none: this library has not stated it yet"}
Let $N$ be a line and $h \notin N$ a point with $h \perp N$. Then there is a point $w$ with $w \perp N$ and $w \not\sim h$.
:::

::: proof
Let $l \in N$. By P3 there is a point $y$ with $y \not\sim l$. Then $y$ is collinear with exactly one point $m'$ of $N$, and exactly one point $h'$ of the line $K = lh$. Here $m' \ne l$ and $h' \ne l$. Since $N \cap K = \{l\}$, we have $m' \ne h'$. The point $m'$ is not on $K$, and it is collinear with the two points $l$ and $h$ of $K$, since $h \perp N$. So $m' \perp K$ and $m' \sim h'$.

Both $m'$ and $h'$ are in $Y' = l^\perp \cap y^\perp$. This set is a subspace, so it contains the line $m' h'$. By @lem:shlt-hyperbolic it is an axiomatic polar space. By @lem:shlt-separate, applied in $Y'$, there is a point $w \in Y'$ with $w \sim m'$ and $w \not\sim h'$. Then $w$ is collinear with the two points $l$ and $m'$ of $N$, so $w \perp N$. If $w \sim h$, then $w$ is collinear with the two points $l$ and $h$ of $K$, so $w \perp K$ and $w \sim h'$. This is not the case, so $w \not\sim h$.
:::

## The theorem

Each singular subspace $S$ gives a point-line geometry: its points, with the lines of $\mathcal{S}$ that lie in $S$. We show that this is a projective space. The hard axiom is V2, and we prove it with a plane $\Pi$ that we build from a point $X$ and a line $N$. The plan:

1. We find the point $X$, a point $y$ with $y \not\sim X$, and the line $N$ of the points collinear with $y$. The set $\Pi$ is the union of the lines $Xh$ with $h \in N$.
2. We show that $\Pi$ is a subspace. This uses @lem:shlt-perp-line in the polar space $X^\perp \cap y^\perp$.
3. We show that each line of $\Pi$ meets each line $Xh$, with the help of a point $w$ that sees exactly the line $Xh$ of $\Pi$.
4. In the same way any two lines of $\Pi$ meet, and V2 follows.

::: theorem thm:shlt-singular (Singular subspaces are projective) {lean="none: this library has not stated it yet"}
Let $S$ be a singular subspace of an axiomatic polar space $\mathcal{S}$. The points of $S$ with the lines of $\mathcal{S}$ that lie in $S$ form a synthetic projective space. Its subspaces are the subspaces of $\mathcal{S}$ that lie in $S$.
:::

::: proof
Two different points of $S$ are collinear, the line through them lies in $S$, and it is the only line through them. This is V1. V3 is P1. The last sentence holds, since the lines of $S$ are the lines of $\mathcal{S}$ in $S$.

For V2 let $A, B, C, E$ be four different points of $S$ such that the lines $AB$ and $CE$ meet. As after @def:vebl-space, we can assume that no three of the four points lie on a line. Then $L = AB$ and $M = CE$ are different lines, and they meet in a point $X$ that is not one of the four points.

Step 1. By P3 there is a point $y$ with $y \not\sim X$. It is collinear with exactly one point $l$ of $L$ and exactly one point $m$ of $M$, and $l, m, X$ are three different points. Let $Y = X^\perp \cap y^\perp$. The points $l$ and $m$ are in $S$, so they are collinear, and $l, m \in Y$. So $Y$ contains the line $N = lm$, and by @lem:shlt-hyperbolic it is an axiomatic polar space. The point $X$ is not in $Y$. So for each $h \in N$ we have $h \sim X$ and $h \ne X$. Let
$$ \Pi = \{X\} \cup \bigcup_{h \in N} Xh. $$
The subspace $S$ contains $X$ and $N$, so $\Pi \subseteq S$. So any two points of $\Pi$ are collinear. Also $L = Xl$ and $M = Xm$ lie in $\Pi$.

Step 2: $\Pi$ is a subspace. Let $P \ne P'$ be points of $\Pi$, let $K = PP'$, and suppose that a point $z \in K$ is not in $\Pi$. The point $z$ is in $S$, so $z \sim X$. The point $y$ is collinear with exactly one point $h_0$ of the line $Xz$, and $h_0 \ne X$. So $h_0 \in Y$. If $h_0 \in N$, then $Xz = Xh_0$ and $z \in \Pi$. So $h_0 \notin N$. But $h_0 \in S$, so $h_0 \perp N$. By @lem:shlt-perp-line in the polar space $Y$ there is a point $w \in Y$ with $w \perp N$ and $w \not\sim h_0$. For each $h \in N$ the point $w$ is collinear with $X$ and with $h$, so $w \perp Xh$. So $w$ is collinear with each point of $\Pi$. In particular $w \perp K$, so $w \sim z$. Now $w$ is collinear with $X$ and with $z$, so $w \perp Xz$ and $w \sim h_0$. This is a contradiction.

Step 3: each line $K$ in $\Pi$ meets each line $Xh$ with $h \in N$. Let $h_2 \ne h$ be a second point of $N$. By @lem:shlt-separate in $Y$ there is a point $w \in Y$ with $w \sim h$ and $w \not\sim h_2$. Then $w \perp Xh$, and $h$ is the only point of $N$ that is collinear with $w$. Let $z \in \Pi$ with $z \sim w$ and $z \ne X$, and let $z \in Xh''$ with $h'' \in N$. Then $w$ is collinear with $X$ and $z$, so $w \perp Xh''$ and $w \sim h''$, and so $h'' = h$. So the points of $\Pi$ that are collinear with $w$ are the points of $Xh$. The point $w$ is not in $\Pi$, since $w \not\sim h_2$. So $w \notin K$, and $w$ is collinear with a point of $K$ by P2. This point is on $Xh$.

Step 4: any two lines $K$ and $K'$ in $\Pi$ meet. If $X \in K$, then $K = Xh$ for some $h \in N$, and Step 3 applies. So let $X \notin K$. Then $X \perp K$, and by @lem:shlt-perp-line there is a point $w$ with $w \perp K$ and $w \not\sim X$. Let $z \in \Pi$ with $z \sim w$, and suppose $z \notin K$. Then $z \ne X$, and by Step 3 the line $Xz$ meets $K$ in a point $k \ne z$. The point $w$ is collinear with $k$ and with $z$, so $w \perp Xz$ and $w \sim X$. This is not the case. So the points of $\Pi$ that are collinear with $w$ are the points of $K$. Now $w \notin \Pi$, since $w \not\sim X$. So $w$ is collinear with a point of $K'$, and this point lies on $K$.

Finally, $A, C \in \Pi$ and $B, E \in \Pi$. By Step 2 the lines $AC$ and $BE$ lie in $\Pi$, and by Step 4 they meet. This is V2.
:::

So each singular subspace is a projective space in the sense of Chapter 3. We use the words of Chapter 3 for it: the dimension of a singular subspace, its hyperplanes, and its subspaces. By the last sentence of the theorem, the subspaces of $S$ are the singular subspaces in $S$. A singular subspace of dimension $2$ is called a singular plane.

::: check chk:shlt-singular
1. In the proof of @lem:shlt-separate, why is $u$ on neither $L$ nor $M$?
2. Let $x \not\sim y$ in the grid over $\mathbb{F}_q$. How many points has $x^\perp \cap y^\perp$?
3. In Step 3 of the proof of @thm:shlt-singular, why is $w \perp Xh$?
:::
