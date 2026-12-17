---
title: One picture in four books
---

This section reads the four panels of @fig:cat-opening one at a time, with the elements put back in. Then it removes the elements again and asks what is left. The answer is the definition of the next section.

## The free group

Let $S = \{a, b\}$ and let $G = S_3$. Send $a$ to the transposition $(1\,2)$ and $b$ to the cycle $(1\,2\,3)$. A3 proved that this map $f \colon S \to G$ extends to exactly one homomorphism $\varphi \colon F(S) \to G$ (A3, @thm:pres-universal). The extension is forced. A word such as $a b^{-1} a$ must go to $(1\,2)(1\,2\,3)^{-1}(1\,2)$, since $\varphi$ respects products and inverses. The proof in A3 showed that this forced value is well defined on reduced words and respects products.

Panel (a) of the figure draws the statement with three arrows. The arrow $S \to F(S)$ sends each letter to the word of length one. The arrow $f \colon S \to G$ is given. The dashed arrow $\varphi$ is the homomorphism that exists and is unique, and the triangle says $\varphi(s) = f(s)$ for each $s \in S$. Two kinds of arrow appear: functions of sets and homomorphisms of groups. We note this, and come back to it in Chapter 6.

## The polynomial ring

Let $R = \mathbb{Z}$, let $S = \mathbb{Z}/7$, let $\psi \colon \mathbb{Z} \to \mathbb{Z}/7$ be reduction modulo $7$, and let $s = 3$. A4 proved that there is exactly one ring homomorphism $\Phi \colon \mathbb{Z}[x] \to \mathbb{Z}/7$ that agrees with $\psi$ on the constants and sends $x$ to $3$ (A4, @prop:pring-universal). It is evaluation at $3$ followed by reduction:
$$ \Phi(x^2 + 1) = 3^2 + 1 = 10 = 3 \text{ in } \mathbb{Z}/7 . $$
Again the value is forced. A ring homomorphism respects sums and products, so its value on $a_0 + a_1 x + \dots + a_m x^m$ is known once its values on the constants and on $x$ are known. Panel (b) draws the statement as a triangle, with the inclusion $\mathbb{Z} \to \mathbb{Z}[x]$, the given $\psi$ and the dashed $\Phi$.

## The product of spaces

Let $Z = [0, 2\pi]$ and $X = Y = \mathbb{R}$, and take the continuous maps $\cos \colon Z \to X$ and $\sin \colon Z \to Y$. The pair map $t \mapsto (\cos t, \sin t)$ goes from $Z$ to $X \times Y$, and it traces the unit circle. G1 proved that a map into a product is continuous exactly when its coordinates are continuous (G1, @thm:spq-product-universal). So the pair map is continuous. It is also the only map $h$ with $p_1 \circ h = \cos$ and $p_2 \circ h = \sin$, since a point of $X \times Y$ is fixed by its two coordinates. Panel (c) draws $h$ as the dashed arrow, with the two projections $p_1$ and $p_2$ out of $X \times Y$.

## The least upper bound

Order the divisors of $12$ by divisibility: $a \le c$ when $a$ divides $c$. The least upper bound of $4$ and $6$ is $12$, their least common multiple. F1 defined the least upper bound by two conditions: it is an upper bound, and it is below each upper bound (F1, @def:least-upper-bound). Write $a \vee b$ for it. The second condition says: if $a \le c$ and $b \le c$, then $a \vee b \le c$. Panel (d) draws the relations $a \le c$ and $b \le c$ as arrows, and $a \vee b \le c$ as the dashed arrow. Here there is at most one arrow between two elements, so uniqueness is free, and only existence says something.

## What the four pictures share

Each statement has the same form.

1. Some objects are given: a set and a group, two rings, three spaces, three elements of a poset.
2. Some arrows between them are given.
3. Then one more arrow exists, and it is the only arrow that makes the triangles agree.

To state this form once for all four cases, we need a setting with objects, arrows between them, and a way to put two arrows end to end. We also need the rule "the triangle agrees", which means that two ways to go round the picture give the same arrow. Nothing else enters the four pictures.

What do the arrows have in common? A homomorphism of groups, a ring homomorphism, a continuous map and a relation $a \le c$ are different things. But in each case:

1. two arrows $X \to Y$ and $Y \to Z$ give an arrow $X \to Z$;
2. this composition is associative;
3. each object has an arrow to itself that changes nothing when you compose with it.

For maps these facts are the associativity of composition and the identity map. For a poset they are transitivity and reflexivity. The next section takes these three facts as the definition of a category. In the language of categories, the four dashed arrows are four cases of one notion, the universal property of Chapter 4.

## The question of the book

The four proofs in the earlier books had different details. The proof for the free group worked with reduced words, and the proof for the polynomial ring worked with coefficients. This book asks which parts of such a proof depend on the elements and which parts depend only on the arrows.

A part that depends only on the arrows can be proved once and used in every category. Here is a first example, which Chapter 4 proves with the Yoneda lemma. Take two objects with the same universal property, for example two groups that both satisfy the statement of the free group on $S$. Then there is exactly one isomorphism between them that respects the given arrows. That one proof covers free groups, polynomial rings, products of spaces and least upper bounds.

The cost is a new habit. An arrow is not always a function, and an object need not have elements. In the category of a poset an arrow is the fact $a \le c$. In the category of a group there is one object and an arrow is an element of the group. The examples in @sec:cat-small make these cases concrete.

::: check chk:cat-opening
1. In panel (a), what is $\varphi(a b)$, as a permutation of $\{1, 2, 3\}$?
2. In panel (b), what is $\Phi(x^3 + 2x)$ in $\mathbb{Z}/7$?
3. In panel (d), with $a = 2$ and $b = 3$ in the divisors of $12$, what is $a \vee b$, and which $c$ satisfy $a \le c$ and $b \le c$?
:::
