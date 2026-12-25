---
title: Beyond free subgroups
---

A free subgroup of rank $2$ makes a group non-amenable (@cor:amen-free-subgroup). Is this the only reason? Day noted in 1957 that this was not known [@day1957], and the question is now called the problem of von Neumann and Day. The results of this section are stated without proof, with their sources.

## Linear groups

For groups of matrices the answer is yes.

::: theorem thm:amen-tits (The alternative of Tits, stated)
Let $K$ be a field, and let $G$ be a subgroup of $GL(n, K)$. Suppose that $G$ is finitely generated or that $K$ has characteristic $0$. Then exactly one of the following holds:

1. $G$ has a solvable subgroup of finite index;
2. $G$ contains a free group of rank $2$.
:::

Tits proved this in 1972 [@tits1972]. Druţu and Kapovich give a proof for finitely generated groups in [@drutukapovich2018, Theorem 15.3], and they remove this condition for characteristic $0$ in Theorem 15.23. The two cases exclude each other by @cor:amen-solvable and @cor:amen-free-subgroup. So a group as in the theorem is amenable exactly in case 1. Some condition is necessary. Let $K$ be an infinite field of characteristic $p$ in which each element lies in a finite subfield. Then $GL(2, K)$ is a union of finite groups as in @thm:amen-closure, so it is amenable. But it has no solvable subgroup of finite index, since it contains the groups $SL(2, k)$ for arbitrarily large finite fields $k$.

## Groups without free subgroups

For all groups together the answer is no. The first examples came around 1980.

- Olshanskii constructed infinite groups in which each proper subgroup is cyclic, and showed that some of them are not amenable [@olshanskii1980]. A free group of rank $2$ has proper subgroups that are not cyclic, so these groups contain none.
- Adian treated the free Burnside groups $B(m, n)$, the largest groups with $m$ generators in which $x^n = 1$ for all $x$. They are not amenable for $m \geq 2$ and odd $n \geq 665$ [@adian1983]. All elements have finite order, so there is no free subgroup.
- Monod found examples that can be described in a few lines [@monod2013].

::: theorem thm:amen-monod (Monod, stated)
Let $H$ be the group of the homeomorphisms of $\mathbb{R}$ that consist of finitely many pieces $x \mapsto \frac{px + q}{rx + s}$ with real numbers $p, q, r, s$ and $ps - qr = 1$. Then $H$ is not amenable, and it has no free subgroup of rank $2$.
:::

By @prop:amen-local some finitely generated subgroup of $H$ is not amenable either. By @thm:amen-tits none of these groups is a group of matrices over a field of characteristic $0$.

*Thompson's group $F$.* This is the group of the increasing homeomorphisms of $[0, 1]$ with finitely many linear pieces, whose slopes are powers of $2$ and whose breaks are at fractions $m/2^k$. It is finitely generated, it is not elementary amenable [@cannonfloydparry1996, Theorem 4.10], and it has no free subgroup of rank $2$ [@brinsquier1985]. For more than forty years it was an open question whether $F$ is amenable, and there were claims in both directions that failed. A preprint of OpenAI from September 2026 claims that $F$ is not amenable [@openai2026thompson]. Kim and Lodha [@kimlodha2026] and Juschenko [@juschenko2026] wrote shorter versions of the argument. None of these texts is refereed, and we have not checked the proofs.

## A free group that moves points a little

The question has a positive answer if we ask for less than a subgroup. A subgroup $F_2$ of $G$ acts on the set $G$ by $x \mapsto xg^{-1}$. This action is free, and each element moves all points by the same bounded distance $|g|$. Whyte showed that such actions exist also if there is no subgroup [@whyte1999].

::: theorem thm:amen-whyte (Whyte, stated)
Let $G$ be an infinite finitely generated group with a word metric. Then $G$ is not amenable exactly if the free group $F_2$ has a free action on the set $G$ such that for each $w \in F_2$ the distances $d(x, wx)$ with $x \in G$ are bounded.
:::

One direction follows from our theorems. Suppose that $F_2$ acts in this way. Choose a point $x_0$ in each orbit, so each point of the orbit is $wx_0$ for exactly one reduced word $w$. Let $\varphi(wx_0) = w'x_0$, where $w'$ is $w$ without its first letter, and $\varphi(x_0) = x_0$. Then $w' = s^{-1}w$ for a letter $s$, so $\varphi$ moves each point by a bounded distance. It takes each value at least three times. By @thm:amen-two-to-one $G$ is not amenable. The other direction uses the marriage lemma again. Druţu and Kapovich state the theorem for graphs in [@drutukapovich2018, Theorem 18.10]. The original form is about uniformly discrete metric spaces of bounded geometry. Such a space is not amenable exactly if it can be divided into copies of the tree of $F_2$, with one distortion constant for all copies.

::: check chk:amen-beyond
1. Is there an amenable group with a subgroup that is one of the groups of Adian?
2. The group $SL(2, \mathbb{Z})$ is not amenable. Which case of @thm:amen-tits holds for the group of all upper triangular matrices in $GL(n, \mathbb{R})$?
3. For $G = \mathbb{Z}$ show directly that no action as in @thm:amen-whyte exists.
:::
