---
title: Small planes and open questions
---

For a prime power $q$ the plane $\mathbf{P}^2(\mathbb{F}_q)$ has order $q$. Are there other planes of the same order? For the orders $2$, $3$ and $4$ the answer is no, and this section proves it. The proof builds the plane from a small set of points and shows that each line is forced. Then we state what is known for the orders $5$ to $9$, and we list some open questions.

::: theorem thm:fnpl-small (The planes of order 2, 3 and 4) {lean="none: this library has not stated it yet"}
Let $n = 2$, $3$ or $4$. Then each projective plane of order $n$ is isomorphic to $\mathbf{P}^2(\mathbb{F}_n)$.
:::

::: proof
*Order 2.* Let $\Pi$ be a plane of order $2$. It has $7$ points and $7$ lines, with $3$ points on each line and $3$ lines through each point. By the axioms there are four points $A, B, C, D$ with no three on a line. The three lines through $A$ are $AB$, $AC$ and $AD$, and the same holds for $B$, $C$ and $D$. So the six lines through two of the four points are all lines that meet $\{A, B, C, D\}$. Let $E = AB \cap CD$, $F = AC \cap BD$ and $G = AD \cap BC$. None of them is one of the four points. If two of them are equal, for example $E = F$, then $AB$ and $AC$ share the two points $A$ and $E$, and this is false. So $A, \dots, G$ are all seven points, and the six lines are $ABE$, $CDE$, $ACF$, $BDF$, $ADG$ and $BCG$. The seventh line contains none of $A, B, C, D$, so it is $EFG$. This list of lines is the same for each plane of order $2$, and so any two of these planes are isomorphic. One of them is $\mathbf{P}^2(\mathbb{F}_2)$.

*Order 3.* Let $\Pi$ be a plane of order $3$. It has $13$ points and $13$ lines, with $4$ points on each line and $4$ lines through each point. By the axioms there are four points $A, B, C, D$ with no three on a line. They are an oval, since $4 = n + 1$. The six secants are $AB$, $AC$, $AD$, $BC$, $BD$ and $CD$. Let
$$ E = AB \cap CD , \qquad F = AC \cap BD , \qquad G = AD \cap BC $$
be the *diagonal points*. The point $E$ is not $A$, since $A$ is not on $CD$. In the same way, no diagonal point is on the oval. Two secants with a common point of the oval meet only there. So $E$ is on no secant other than $AB$ and $CD$, and the same holds for $F$ and $G$. In particular $E$, $F$ and $G$ are three different points.

The secant $AB$ contains $A$, $B$, $E$ and one more point, which we call $X_{AB}$. In the same way each secant $s$ has a fourth point $X_s$. The point $X_{AB}$ is on no other secant: $AC$, $AD$, $BC$ and $BD$ meet $AB$ in $A$ or $B$, and $CD$ meets $AB$ in $E$. So the six points $X_s$ are different from each other and from the diagonal points. This gives $4 + 3 + 6 = 13$ points, so these are all points of $\Pi$. Each point that is not on the oval is on a secant.

Through $A$ there are $4$ lines: the secants $AB$, $AC$, $AD$ and the tangent $t_A$. The secants through $A$ contain $A$, $B$, $C$, $D$, $E$, $F$, $G$, $X_{AB}$, $X_{AC}$ and $X_{AD}$. The tangent $t_A$ contains $A$ and $3$ other points, none of them on a secant through $A$. Only $X_{BC}$, $X_{BD}$ and $X_{CD}$ are left. So
$$ t_A = \{ A, X_{BC}, X_{BD}, X_{CD} \} , $$
and in the same way $t_B = \{ B, X_{AC}, X_{AD}, X_{CD} \}$, $t_C = \{ C, X_{AB}, X_{AD}, X_{BD} \}$ and $t_D = \{ D, X_{AB}, X_{AC}, X_{BC} \}$.

These are $10$ lines, and each point of the oval is on $4$ of them. So the other $3$ lines are passants. Consider the line $EF$. It is not a secant, since the only secants through $E$ are $AB$ and $CD$, and $F$ is on neither. It is not a tangent, since the tangents contain no diagonal point. So $EF$ is a passant. A passant meets each of the six secants in one point. The point $E$ is on two secants and $F$ is on two others. Suppose that $G \in EF$. Then $G$ is the point of $EF$ on $AD$ and on $BC$, so the fourth point of $EF$ is on no secant. This is impossible. So $EF$ meets $AD$ in $X_{AD}$ and $BC$ in $X_{BC}$, and
$$ EF = \{ E, F, X_{AD}, X_{BC} \} , \quad EG = \{ E, G, X_{AC}, X_{BD} \} , \quad FG = \{ F, G, X_{AB}, X_{CD} \} . $$
The last two follow in the same way. These $13$ lines are all the lines of $\Pi$.

So the names of the points fix all lines. Let $\Pi'$ be a second plane of order $3$, with an oval $A', B', C', D'$ and the names that come from it. The map that sends each point to the point of $\Pi'$ with the same name sends lines to lines. So $\Pi'$ is isomorphic to $\Pi$, and $\mathbf{P}^2(\mathbb{F}_3)$ is one of these planes.

*Order 4.* Let $\Pi$ be a plane of order $4$, with $21$ points and $5$ points on each line. We first find a hyperoval. Take four points $A, B, C, D$ with no three on a line. As for the order $3$, a point that is on two of the six secants is one of $A, B, C, D$ or one of the three diagonal points. Each secant has $3$ points off $\{A, B, C, D\}$. So the union of the secants has $4 + 6 \cdot 3 - 3 = 19$ points. Let $P$ be one of the $21 - 19 = 2$ other points. Then $\{A, B, C, D, P\}$ is a $5$-arc, which is an oval since $5 = n + 1$. The order $4$ is even, so by part 1 of @thm:fnpl-nucleus this oval and its nucleus form a hyperoval $H$ with $6$ points.

By part 2 of @prop:fnpl-arc-bound each line is a secant or a passant of $H$. There are $\binom{6}{2} = 15$ secants, so there are $21 - 15 = 6$ passants. There are $21 - 6 = 15$ points off $H$. Let $X$ be such a point. Each of the $5$ lines through $X$ meets $H$ in $0$ or $2$ points, and together they meet $H$ in all $6$ points. So exactly $3$ lines through $X$ are secants. Their pairs split $H$ into three pairs. Such a split is a *matching* $m(X)$ of $H$.

The set $H$ has $5 \cdot 3 \cdot 1 = 15$ matchings: the first point has $5$ partners, the next free point has $3$, and the last two points form the last pair. The map $X \mapsto m(X)$ is injective. Indeed, let $\{a, b\}$ and $\{c, d\}$ be two pairs of $m(X) = m(Y)$. Then $X$ and $Y$ are both on $ab$ and on $cd$, so $X = Y = ab \cap cd$. With $15$ points and $15$ matchings, the map is a bijection. We now call the points off $H$ by their matchings.

*The secants are forced.* Let $a \ne b$ be in $H$. The secant $ab$ has $3$ points off $H$, and for each of them the pair $\{a, b\}$ is in its matching. Exactly $3$ matchings contain $\{a, b\}$, one for each matching of the other four points. So
$$ ab = \{ a, b \} \cup \{ M : M \text{ is a matching with } \{a, b\} \in M \} . $$

*The passants are forced.* Let $\ell$ be a passant. Two points $X \ne Y$ of $\ell$ have matchings with no common pair, since a common pair $\{a, b\}$ puts $X$ and $Y$ on $ab$, and then $\ell = ab$. So the $5$ points of $\ell$ give $5$ matchings with no common pair. Together they contain $5 \cdot 3 = 15$ pairs, so each of the $15$ pairs of $H$ is in exactly one of them. A set of $5$ matchings with this property is a *factorization* of $H$. Two different passants share at most one point, so they give different factorizations.

We count the factorizations. Write $H = \{1, \dots, 6\}$ and let $M = \{12, 34, 56\}$, where $12$ means the pair $\{1, 2\}$. A matching with no pair of $M$ joins each of the three pairs of $M$ to the two others. The matchings that contain $13$ are $\{13, 25, 46\}$ and $\{13, 26, 45\}$. Take the first. The matching with $14$ must avoid $25$ and $46$, so it is $\{14, 26, 35\}$. Then the matching with $15$ is $\{15, 24, 36\}$, and the last is $\{16, 23, 45\}$. Each step had one choice. The second choice for $13$ gives in the same way $\{13, 26, 45\}$, $\{14, 25, 36\}$, $\{15, 23, 46\}$ and $\{16, 24, 35\}$. So exactly $2$ factorizations contain $M$. By symmetry the same holds for each of the $15$ matchings. Each factorization has $5$ matchings, so there are $15 \cdot 2 / 5 = 6$ factorizations. The $6$ passants give $6$ different factorizations, so each factorization is a passant.

So the points are the $6$ points of $H$ and the $15$ matchings of $H$, and the lines are the $15$ secants and the $6$ factorizations, as above. A bijection between the hyperovals of two planes of order $4$ extends to an isomorphism of the two planes. Since $\mathbf{P}^2(\mathbb{F}_4)$ is a plane of order $4$, each plane of order $4$ is isomorphic to it.
:::

@fig:fnpl-small shows the plane of order $4$ in these names.

::: figure fig:fnpl-small {fig=g25-fnpl-small width=0.9}
The plane of order $4$ built from a hyperoval $H = \{1, \dots, 6\}$. A matching is written as its three pairs, so $12\,34\,56$ is $\{12, 34, 56\}$. In (a), the secant $12$ contains the points $1$ and $2$ and the three matchings that contain the pair $12$. In (b), the two factorizations that contain the matching $\{12, 34, 56\}$. Each factorization is a passant, a line with five points off $H$.
:::

For $\mathbf{P}^2(\mathbb{F}_4)$ the program finds $168$ hyperovals, as in @ex:fnpl-conic-four. The proof can start from each of them.

## What is known for the orders 5 to 9

The next facts are stated here and not proved. They are in Section 6 of Moorhouse's notes, in the text and in Table 6.6 [@moorhouse2007].

- Stated. For each of the orders $5$, $7$ and $8$ there is exactly one plane up to isomorphism, $\mathbf{P}^2(\mathbb{F}_n)$.
- Stated. There are exactly four planes of order $9$ up to isomorphism. They are $\mathbf{P}^2(\mathbb{F}_9)$, the Hughes plane, the Hall plane and the dual of the Hall plane. The classification of the planes of order $9$ is by Lam, Kolesova and Thiel, and it uses a computer search.

The same text says that the proofs for the orders below $9$ have been known for a long time [@moorhouse2007]. Chapter 6 builds planes of order $9$ that are not Desarguesian.

There is also a theorem about planes with many collineations. Moorhouse calls it the Ostrom-Dembowski-Wagner theorem [@moorhouse2007, Section 11].

::: theorem thm:fnpl-ostrom-wagner (Ostrom and Wagner) {lean="none: this library has not stated it yet"}
Let $\Pi$ be a finite projective plane with a group of collineations that acts $2$-transitively on the points. Then $\Pi$ is isomorphic to $\mathbf{P}^2(\mathbb{F}_q)$ for a prime power $q$.
:::

This theorem is stated here and not proved. The statement is the one in Section 11 of [@moorhouse2007], where "classical" means isomorphic to $\mathbf{P}^2(\mathbb{F}_q)$. No proof in this book uses it.

## Open questions

The questions below are open on 2026-12-31. We checked each of them in the sources on that day.

1. Is the order of each finite projective plane a prime power? Each known finite plane has a prime power order, including the known planes that are not Desarguesian [@alexeevmixon2025, Section 4]. Moorhouse calls this the most significant open problem in finite geometry [@moorhouse2007, Section 6].
2. Is each projective plane of prime order $p$ isomorphic to $\mathbf{P}^2(\mathbb{F}_p)$? Moorhouse says that this may well be the second most significant open problem in finite geometry [@moorhouse2007, Section 6].
3. Is there a plane of order $12$? This is the smallest order for which the answer is not known [@alexeevmixon2025, Section 4]. By @exr:fnpl-cyclic-twelve no cyclic plane of order $12$ exists.
4. Is each cyclic plane of prime power order? By the paper [@alexeevmixon2025, Section 4], this prime power conjecture has been checked for all orders up to at least two billion, with a source that it cites.
5. Is each finite cyclic plane Desarguesian? This is Conjecture 14 of [@alexeevmixon2025]. Hall wrote that it is highly plausible, in a remark that the same paper quotes.

::: check chk:fnpl-small
1. In the proof for the order $3$, which points are on the line $EG$, and why is it a passant?
2. In the plane of order $4$ built from $H = \{1, \dots, 6\}$, which line joins the matchings $\{12, 34, 56\}$ and $\{12, 35, 46\}$?
3. How many points off a hyperoval of a plane of order $4$ are on a given passant, and how many passants pass through a point off $H$?
:::
