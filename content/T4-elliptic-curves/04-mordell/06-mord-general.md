---
title: The general case and Weil
---

If $f(x) = x^3 + ax^2 + bx + c$ has no rational root, then $E(\mathbb{Q})$ has no point of order 2, and the maps of Section 4.5 are not defined over $\mathbb{Q}$. The standard way out is to enlarge the field until the roots appear.

## Passing to the field of the roots

Let $E$ be @eq:mord-integral, let $e_1, e_2, e_3$ be the roots of $f$ in $\mathbb{C}$, and let $K = \mathbb{Q}(e_1, e_2, e_3)$. This is the splitting field of $f$, a Galois extension of $\mathbb{Q}$ of degree at most 6, with group $G$. Over $K$ the points of order dividing 2 are $O$ and the three points $(e_i, 0)$, so $E(K)$ contains all of them. Write $E[2]$ for this group of four points.

The group $G$ acts on $E(K)$ through the coordinates, with $\sigma(O) = O$. The addition formulas of @prop:glaw-formulas have rational coefficients, so $\sigma(P + Q) = \sigma(P) + \sigma(Q)$. A point fixed by all of $G$ has coordinates in the fixed field of $G$, which is $\mathbb{Q}$.

::: lemma lem:mord-kernel (The kernel of the passage to K)
The inclusion $E(\mathbb{Q}) \to E(K)$ induces a homomorphism $E(\mathbb{Q})/2E(\mathbb{Q}) \to E(K)/2E(K)$. Its kernel has at most $4^{[K : \mathbb{Q}]} \leq 4^6$ elements.
:::

::: proof
The kernel consists of the classes of the points $P \in E(\mathbb{Q})$ with $P = 2Q_P$ for some $Q_P \in E(K)$. Choose one such $P$ in each class of the kernel, and one $Q_P$ for each. For $\sigma \in G$,
$$ 2\sigma(Q_P) = \sigma(2Q_P) = \sigma(P) = P = 2Q_P , $$
so $\sigma(Q_P) - Q_P$ lies in $E[2]$. This gives a function $c_P : G \to E[2]$, $\sigma \mapsto \sigma(Q_P) - Q_P$.

Suppose $c_P = c_{P'}$ for two chosen points. Then $R = Q_P - Q_{P'}$ satisfies $\sigma(R) = R$ for every $\sigma \in G$, so $R \in E(\mathbb{Q})$. Hence $P - P' = 2R$ lies in $2E(\mathbb{Q})$, and the two classes agree. So the classes of the kernel inject into the set of functions $G \to E[2]$, which has $4^{|G|}$ elements.
:::

The function $c_P$ plays the part of the root of unity $\sigma(\alpha)/\alpha$ in the Kummer theory of A5 (@thm:kumm-pure). There, an $n$-th root $\alpha$ of an element of the base field changes under $\sigma$ by a root of unity. Here, a half $Q_P$ of a rational point changes under $\sigma$ by a point of order dividing 2.

The other half of the argument is the finiteness of $E(K)/2E(K)$. Over $K$ the curve is $y^2 = (x - e_1)(x - e_2)(x - e_3)$, and the map
$$ P \mapsto (x - e_1, x - e_2) \in (K^\times/K^{\times 2})^2 $$
generalizes $\alpha$. Suitably defined at the points of order 2, it is injective on $E(K)/2E(K)$. Its image lies in the classes with even valuation at every prime of $K$ that does not divide $2\Delta$. That subgroup is finite because the class group of $K$ is finite and its unit group is finitely generated. This volume does not prove these two facts of algebraic number theory. For the whole argument see [@silverman2009, Section VIII.1], and for the map over $\mathbb{Q}$ see Chapter 5.

Granting this, $E(\mathbb{Q})/2E(\mathbb{Q})$ maps to a finite group with a finite kernel, so it is finite. This completes the proof of Mordell's theorem: the descent theorem applies with the naive height of the model @eq:mord-integral, as in Section 4.5. The proof is complete in this volume for curves with a rational point of order 2, and otherwise it rests on the cited finiteness over $K$.

## Weil's theorem

André Weil extended Mordell's theorem in his thesis of 1929. He replaced $\mathbb{Q}$ by any number field, and the elliptic curve by the Jacobian of a curve of any genus.

::: theorem thm:mord-weil (The Mordell-Weil theorem for elliptic curves)
Let $K$ be a number field and $E$ an elliptic curve over $K$.

(a) For every integer $m \geq 2$ the group $E(K)/mE(K)$ is finite.

(b) The group $E(K)$ is finitely generated.
:::

Part (a) is the weak Mordell-Weil theorem, and part (b) is the **Mordell-Weil theorem**. Both are proved in [@silverman2009, Sections VIII.1 and VIII.6]. The proof of (b) runs the descent theorem with a height on $K$ that uses every absolute value of $K$. The proof of (a) needs the class group and the units of the number fields $K(E[m])$.

The group $E(K)$ is the **Mordell-Weil group** of $E$ over $K$. By @thm:fab-structure it is $\mathbb{Z}^r \times E(K)_{\mathrm{tors}}$, and $r$ is the rank of $E$ over $K$. The group depends on the field. The curve $y^2 = x^3 - 2x$ of @ex:mord-x3-minus-2x has rank 1 over $\mathbb{Q}$. Over $\mathbb{Q}(i)$ it has new points, such as $(-2, 2i)$, the image of $(2, 2)$ under $(x, y) \mapsto (-x, iy)$.

::: check chk:mord-general
1. For $f(x) = x^3 - 2$, what is the degree $[K : \mathbb{Q}]$ of the splitting field?
2. In the proof of @lem:mord-kernel, why does $\sigma(Q_P)$ lie in $E(K)$?
3. Why does $(x, y) \mapsto (-x, iy)$ map $y^2 = x^3 - 2x$ to itself?
:::
