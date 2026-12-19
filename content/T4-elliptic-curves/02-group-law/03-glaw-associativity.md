---
title: Associativity
---

The proof of @thm:glaw-group-law left one law open: $(P + Q) + R = P + (Q + R)$. The two sides are built from different lines, and nothing in the picture says that they end at the same point.

Throughout, $E$ is the nonsingular cubic $y^2 = x^3 + ax + b$ over $K$, with projective equation $F_E = 0$, where $F_E = y^2z - x^3 - axz^2 - bz^3$.

## The plan

1. Since $A + B = O * (A * B)$, it is enough to prove
$$ (P + Q) * R = P * (Q + R) . $$ {#eq:glaw-assoc-star}
2. Prove @eq:glaw-assoc-star when nine points built from $P$, $Q$, $R$ are distinct.
3. Extend to all triples over $\mathbb{C}$ by continuity.
4. Extend to all fields.

## Forms and points

A *form* of degree $d$ is a homogeneous polynomial of degree $d$ in $x, y, z$. The forms of degree $d$ over $K$, with 0, make a vector space $S_d$, and $\dim S_1 = 3$, $\dim S_2 = 6$, $\dim S_3 = 10$. Vanishing at a point is one linear condition. For points $P_1, \dots, P_n$ write $S_d(P_1, \dots, P_n)$ for the forms of degree $d$ that vanish at all of them. It has dimension at least $\dim S_d - n$.

::: lemma lem:glaw-line-divides (A form with too many zeros on a line)
Let $L$ be a nonzero linear form, and let $G$ be a form of degree $d$ that vanishes at $d + 1$ distinct points of the line $L = 0$. Then $G = L \cdot H$ for a form $H$ of degree $d - 1$.
:::

::: proof
Change coordinates so that $L = z$, and write $G = z H + G_0(x, y)$. On the line $z = 0$, $G$ agrees with the binary form $G_0$ of degree $d$, which has $d + 1$ zeros. So $G_0 = 0$.
:::

So a line that is not a component of $E$ meets $E$ in at most three points.

::: lemma lem:glaw-conic-five (Five points fix a conic)
Let $P_1, \dots, P_5$ be distinct points of $\mathbb{P}^2(K)$, no four of them on a line. Then $S_2(P_1, \dots, P_5)$ has dimension 1: there is exactly one conic through the five points.
:::

::: proof
The dimension is at least $6 - 5 = 1$; we show that it is at most 1.

Suppose first that $P_1$, $P_2$, $P_3$ lie on a line $L$, and let $M$ be the line through $P_4$ and $P_5$. By @lem:glaw-line-divides every $Q$ is $L \cdot M'$, and then $M'$ is a multiple of $M$.

Suppose next that no three are collinear, and that $Q_1$, $Q_2$ are independent. Some combination $Q$ vanishes at a third point of the line $L$ through $P_1$ and $P_2$, so $Q = L \cdot M$, and $P_3$, $P_4$, $P_5$ lie on $M = 0$, a contradiction.
:::

::: lemma lem:glaw-eight-points (Eight points impose independent conditions)
Let $P_1, \dots, P_8$ be distinct points of $\mathbb{P}^2(K)$, no four on a line and no seven on a conic. Then $S_3(P_1, \dots, P_8)$ has dimension 2.
:::

::: proof
The evaluation map $S_3 \to K^8$ has kernel of dimension $10 - 8 = 2$ if it is onto. It is onto if for each $j$ some cubic vanishes at the other seven points but not at $P_j$.

Fix $j$, write $S = P_j$, and call the other points $R_1, \dots, R_7$. Suppose that every cubic through $R_1, \dots, R_7$ vanishes at $S$. For a pair $\{a, b\}$ let $L_{ab}$ be the line through $R_a$ and $R_b$, and let $Q_{ab}$ be the conic through the other five points $R_k$, from @lem:glaw-conic-five. The cubic $L_{ab} Q_{ab}$ vanishes at all seven points $R_k$, so $S$ lies on $L_{ab}$ or on $Q_{ab}$.

If $S$ lay on $L_{1b}$ and on $L_{1c}$ for $b \ne c$, both lines would pass through $R_1$ and $S$. Then $R_1$, $R_b$, $R_c$, $S$ would be four points on a line. So $S$ lies on $Q_{1b}$ for at least five values of $b$; take two of them, $b$ and $c$. Both conics contain $S$ and the four points $R_k$ with $k \ne 1, b, c$, so $Q_{1b} = Q_{1c}$ by @lem:glaw-conic-five. This conic contains $S$ and $R_2, \dots, R_7$, seven of the eight points, a contradiction.
:::

## The theorem of Cayley and Bacharach

::: theorem thm:glaw-cayley-bacharach (Cayley-Bacharach for cubics in general position)
Let $F_1$ and $F_2$ be cubic forms over $K$, neither a scalar multiple of the other. Suppose both vanish at nine distinct points $P_1, \dots, P_9$ of $\mathbb{P}^2(K)$, no four of them on a line and no seven on a conic. Then every cubic form that vanishes at $P_1, \dots, P_8$ also vanishes at $P_9$.
:::

::: proof
By @lem:glaw-eight-points, $S_3(P_1, \dots, P_8)$ has dimension 2. It contains the independent forms $F_1$ and $F_2$, so they span it. A cubic $G$ through $P_1, \dots, P_8$ is $\alpha F_1 + \beta F_2$, and both terms vanish at $P_9$.
:::

This is the **Cayley-Bacharach theorem** for plane cubics: when two cubics meet in nine points, any cubic through eight of them passes through the ninth. @exr:glaw-cayley-bacharach-distinct shows that the hypotheses on lines and conics hold whenever the two cubics have no common component.

## Associativity in general position

Take $P, Q, R \in E(K)$ (@fig:glaw-associativity). Six lines take part, three for each side of @eq:glaw-assoc-star.

| line | its three points on $E$ | line | its three points on $E$ |
|:---|:---|:---|:---|
| $\ell_1$ | $P$, $Q$, $P * Q$ | $m_1$ | $Q$, $R$, $Q * R$ |
| $\ell_2$ | $P + Q$, $R$, $X$ | $m_2$ | $P * Q$, $O$, $P + Q$ |
| $\ell_3$ | $Q * R$, $O$, $Q + R$ | $m_3$ | $P$, $Q + R$, $Y$ |

Here $X = (P + Q) * R$ and $Y = P * (Q + R)$ are the two sides of @eq:glaw-assoc-star.

::: figure fig:glaw-associativity {fig=t4-glaw-associativity width=0.95}
The two sides of the associative law on the real cubic $y^2 = x^3 - 2x + 2$. Left: $P + Q$ and then $(P + Q) + R$. Right: $Q + R$ and then $P + (Q + R)$. Both constructions end at the same point, which is drawn larger.
:::

Suppose that the nine points $P$, $Q$, $R$, $P * Q$, $P + Q$, $Q * R$, $Q + R$, $O$, $X$ are distinct. Apply @thm:glaw-cayley-bacharach with $F_1 = F_E$, with $F_2 = \ell_1 \ell_2 \ell_3$, and with $X$ as the ninth point.

- Every one of the nine points lies on some $\ell_i$, so $F_2$ vanishes at all nine, as $F_E$ does.
- $F_E$ has no linear factor $L$, since the line $L = 0$ would meet the rest of $E$ in a singular point. So $F_2$ is not a multiple of $F_E$, and $E$ is irreducible.
- No four of the nine points lie on a line, since a line meets $E$ in at most three points.
- No seven lie on a conic. By @prop:cubc-bezout-conic over $\overline{K}$, or by @thm:cubc-line-cubic for a pair of lines, such a conic would share a component with the irreducible curve $E$.

Now take $G = m_1 m_2 m_3$, which vanishes at the first eight points (@fig:glaw-nine-points). The theorem gives $G(X) = 0$. The line $m_1$ meets $E$ only at $Q$, $R$ and $Q * R$, so $X$ is not on $m_1$, and in the same way not on $m_2$. So $X$ lies on $m_3$, whose points on $E$ are $P$, $Q + R$ and $Y$. Since $X \ne P$ and $X \ne Q + R$, we get $X = Y$.

::: figure fig:glaw-nine-points {fig=t4-glaw-nine-points width=0.8}
The nine points of the Cayley-Bacharach argument for the triple of @fig:glaw-associativity. The solid lines $\ell_1$, $\ell_2$, $\ell_3$ pass through all nine. The dashed lines $m_1$, $m_2$, $m_3$ pass through the first eight, and so through the ninth point $X$ as well. The lines through $O$ are vertical.
:::

## The degenerate cases

The nine points can coincide, for instance when $P = Q$, and then the argument breaks.

Over $\mathbb{C}$ the torus settles every case. Put $g_2 = -4a$ and $g_3 = -4b$. The map $(x, y) \mapsto (x, 2y)$ carries $E$ onto $y^2 = 4x^3 - g_2x - g_3$ and lines to lines. By @thm:ell-uniformization and @eq:ell-group-law, $z \mapsto (\wp(z), \wp'(z))$ is a group isomorphism from $\mathbb{C}/\Lambda$ onto this curve for the chord-and-tangent law. So the law on $E(\mathbb{C})$ is associative.

In characteristic 0, the coefficients and the coordinates of $P$, $Q$, $R$ generate a field that embeds in $\mathbb{C}$. The formulas of @prop:glaw-formulas commute with embeddings, so the law holds in $E(K)$.

In characteristic $p$ one goes through the formulas. In general position each side of @eq:glaw-assoc-star is a rational function with integer coefficients of $a$, $b$ and the coordinates of $P$, $Q$, $R$. A computer algebra system finds that their difference vanishes modulo the relations $y_i^2 = x_i^3 + ax_i + b$. This *symbolic check* has integer coefficients, so it holds in every characteristic. The degenerate cases need identities of the same kind, and we omit them. [@silverman2009, Proposition III.3.4(e)] proves associativity in every case and every characteristic.

::: pitfall pit:glaw-assoc-numbers (A thousand checks are not a proof)
@exr:glaw-assoc-thousand checks the associative law for 1000 triples of rational points with exact arithmetic. Such a test finds an error in a formula at once, but it proves nothing about the triples it skipped.
:::

::: check chk:glaw-associativity
1. Why does $(P + Q) * R = P * (Q + R)$ imply $(P + Q) + R = P + (Q + R)$?
2. Which of the nine points lie on $\ell_2$, and which on $m_3$?
3. Why can no line through four of the nine points exist?
:::
