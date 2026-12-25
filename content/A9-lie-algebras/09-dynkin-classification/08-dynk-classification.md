---
title: The classification theorem
---

We now have all parts: the list of diagrams, a root system for each of them, and the way from a root system to an algebra.

## The exceptional algebras

::: definition def:dynk-exceptional (Exceptional Lie algebra)
An **exceptional Lie algebra** is a simple Lie algebra over $\mathbb{C}$ of finite dimension whose root system has the type $E_6$, $E_7$, $E_8$, $F_4$ or $G_2$. For these types we write $\mathfrak{e}_6$, $\mathfrak{e}_7$, $\mathfrak{e}_8$, $\mathfrak{f}_4$ and $\mathfrak{g}_2$ for the algebra $L(C)$ of the Cartan matrix $C$.
:::

::: lean def:dynk-exceptional
:::

By @thm:dynk-serre the five algebras $L(C)$ are semisimple with the given irreducible root system. By @thm:rsys-simple-irreducible they are simple. So exceptional Lie algebras exist, and in this book their existence rests on Serre's theorem.

## The theorem

The next theorem is the **classification of simple Lie algebras** over $\mathbb{C}$. It is the milestone of this volume.

::: theorem thm:dynk-classification (The classification of simple Lie algebras) {lean="none: Mathlib has no classification of the simple Lie algebras over ℂ"}
Every simple Lie algebra over $\mathbb{C}$ of finite dimension is isomorphic to exactly one algebra of the following list.

- $\mathfrak{sl}_{n+1}$ with $n \geq 1$, of type $A_n$;
- $\mathfrak{so}_{2n+1}$ with $n \geq 2$, of type $B_n$;
- $\mathfrak{sp}_{2n}$ with $n \geq 3$, of type $C_n$;
- $\mathfrak{so}_{2n}$ with $n \geq 4$, of type $D_n$;
- the five algebras $\mathfrak{g}_2$, $\mathfrak{f}_4$, $\mathfrak{e}_6$, $\mathfrak{e}_7$ and $\mathfrak{e}_8$, of the dimensions $14$, $52$, $78$, $133$ and $248$.

An algebra of rank $\ell$ with $N$ positive roots has the dimension $\ell + 2N$.
:::

::: proof
*The type of an algebra.* Let $L$ be simple. Choose a maximal toral subalgebra $H$. The root system $\Phi$ of $L$ with respect to $H$ is irreducible by @thm:rsys-simple-irreducible. By @thm:dynk-root-systems it has exactly one of the nine types, whatever base we use.

*The type does not depend on $H$.* Let $f \colon L \to L'$ be an isomorphism of simple Lie algebras. Let $H'$ be any maximal toral subalgebra of $L'$, with the root system $\Phi'$. The case $L' = L$ and $f = \mathrm{id}$ is included. The image $f(H)$ is a maximal toral subalgebra of $L'$. By @prop:rtsp-toral-cartan, $f(H)$ and $H'$ are Cartan subalgebras of $L'$. By @thm:rtsp-conjugacy there is an automorphism $g$ of $L'$ with $g(f(H)) = H'$. Put $a = g \circ f$. Then $a \colon L \to L'$ is an isomorphism with $a(H) = H'$.

For a root $\beta \in \Phi$ and $x \in L_\beta$, $h' \in H'$ we have $[h', a(x)] = a([a^{-1}(h'), x]) = \beta(a^{-1}(h'))a(x)$. So $\beta \mapsto \beta \circ a^{-1}$ is a bijection from $\Phi$ to $\Phi'$, and it comes from a linear map $H^* \to H'^*$. The isomorphism $a$ carries the Killing form of $L$ to the one of $L'$. The inner products on the real spans of the roots come from the Killing forms, so the linear map keeps them. So $\Phi$ and $\Phi'$ are isomorphic. We see that isomorphic algebras have the same type, for all choices of maximal toral subalgebras.

*The list has one algebra of each type.* The four classical series are simple and have the root systems $A_n$, $B_n$, $C_n$ and $D_n$ by @prop:rtsp-classical-roots and Section 7.9. The conditions on $n$ are those of @thm:dynk-diagrams. The other five types belong to the exceptional algebras.

*Existence and uniqueness for a given $L$.* Let $L$ be simple of type $X$, and let $L'$ be the algebra of type $X$ in the list. Their root systems are isomorphic by @thm:dynk-root-systems. So $L \cong L'$ by @thm:dynk-isomorphism. If $L$ is also isomorphic to $L''$ in the list, then $L''$ has the type $X$ too, so $L'' = L'$.

*The dimension.* The root space decomposition gives $\dim L = \ell + |\Phi| = \ell + 2N$. For the exceptional types the numbers of roots are $12$, $48$, $72$, $126$ and $240$.
:::

@fig:dynk-dimensions shows how the dimensions grow with the rank.

::: figure fig:dynk-dimensions {fig=a9-dynk-dimensions width=0.95}
The dimensions of the simple Lie algebras of rank at most $8$. The series $B_n$ and $C_n$ have equal dimensions and share one curve, which starts at $n = 2$. The five exceptional algebras are drawn in color, with their dimensions.
:::

## What the proof rests on

This book proves the classification except for two theorems that it states. We say exactly where they enter.

- *Serre's theorem* (@thm:dynk-serre) gives the existence of the five exceptional algebras. It also gives the isomorphism theorem. So we need it for the statement that every simple algebra with the root system $A_n$ is $\mathfrak{sl}_{n+1}$, and in the same way for all other types.
- *The conjugacy theorem* (@thm:rtsp-conjugacy) gives the statement that the type does not depend on the choice of $H$. Without it we would know that every simple algebra is on the list, but not that the list has no repeats.

Everything else is proved here: the classification of the diagrams, the nine root systems and the correspondence between them.

For some repeats the dimension is enough. The algebras $\mathfrak{sl}_9$ and $\mathfrak{so}_9$ have the dimensions $80$ and $36$. But $\mathfrak{so}_{13}$, $\mathfrak{sp}_{12}$ and $\mathfrak{e}_6$ all have the dimension $78$, and $\mathfrak{so}_{2n+1}$ and $\mathfrak{sp}_{2n}$ always have the same dimension. To separate them we need the root system.

There are other ways to build the exceptional algebras. The oldest one concerns $\mathfrak{g}_2$. The octonions are an algebra of dimension $8$ with a product that is not associative. Its derivations form a simple Lie algebra of dimension $14$, and this is $\mathfrak{g}_2$. The corresponding statement for groups is due to Cartan, in 1914 [@baez2002]. @exr:dynk-octonions proves it and uses no theorem of Serre for the existence. The other exceptional algebras are also connected with the octonions [@baez2002].

::: example ex:dynk-semisimple (Semisimple algebras)
By @thm:kill-simple-ideals a semisimple Lie algebra is a direct sum of simple ideals, and the ideals are unique. So the theorem also classifies the semisimple Lie algebras: they correspond to finite lists of connected diagrams, where repetitions are allowed. Which semisimple algebras have the dimension $16$? The simple algebras of dimension at most $16$ have the dimensions $3$, $8$, $10$, $14$ and $15$. We have $16 = 8 + 8 = 10 + 3 + 3$, and no other sum of these numbers is $16$. So there are two algebras, $\mathfrak{sl}_3 \oplus \mathfrak{sl}_3$ and $\mathfrak{so}_5 \oplus \mathfrak{sl}_2 \oplus \mathfrak{sl}_2$.
:::

## Small ranks

The list starts $B_n$ at $n = 2$, $C_n$ at $n = 3$ and $D_n$ at $n = 4$. What happens before?

::: proposition prop:dynk-low-rank (Isomorphisms in small rank) {lean="none: isomorphisms of classical Lie algebras of small rank; Mathlib does not have them"}
Over $\mathbb{C}$ we have
$$ \mathfrak{so}_3 \cong \mathfrak{sp}_2 = \mathfrak{sl}_2, \qquad \mathfrak{so}_5 \cong \mathfrak{sp}_4, \qquad \mathfrak{so}_4 \cong \mathfrak{sl}_2 \times \mathfrak{sl}_2, \qquad \mathfrak{so}_6 \cong \mathfrak{sl}_4 . $$
:::

::: proof
The first and the third statement are in Chapter 1 (@prop:lalg-so4). The root systems of $\mathfrak{so}_5$ and $\mathfrak{sp}_4$ are $B_2$ and $C_2$. Both have rank $2$ and $8$ roots, so they are isomorphic by @thm:rsys-rank-two. We apply @thm:dynk-isomorphism.

The root system of $\mathfrak{so}_6$ is $D_3$ with the base $\varepsilon_1 - \varepsilon_2$, $\varepsilon_2 - \varepsilon_3$, $\varepsilon_2 + \varepsilon_3$. The first root is joined to the other two by single edges, and these two are orthogonal. So the diagram is a chain with three vertices, the diagram $A_3$. By @thm:dynk-cartan-determines and @thm:dynk-isomorphism, $\mathfrak{so}_6 \cong \mathfrak{sl}_4$.
:::

So each diagram that looks like a new case in @fig:dynk-low-rank is an old one. The proof gives no explicit map. For $\mathfrak{so}_6$ the exterior square of $\mathbb{C}^4$ gives one (@exr:dynk-so6). $\mathfrak{so}_2$ has dimension $1$ and is not semisimple.

::: figure fig:dynk-low-rank {fig=a9-dynk-low-rank width=0.95}
Equal diagrams in small rank. $B_2$ and $C_2$ differ only by an exchange of the numbers. $D_2$ and $A_1 \times A_1$ are two vertices without an edge. In $D_3$ and $A_3$ the vertex $1$ of $D_3$ is the middle of the chain.
:::

::: check chk:dynk-classification
1. A simple Lie algebra has rank $4$ and dimension $36$. Which algebras are possible, and how can you decide between them?
2. Which step of the proof would fail over $\mathbb{R}$?
3. Find all semisimple Lie algebras of dimension $11$ up to isomorphism.
:::
