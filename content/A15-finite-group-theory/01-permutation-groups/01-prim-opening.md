---
title: Two shuffles of twelve cards
---

Number the places of a deck of twelve cards from 0 at the top to 11 at the bottom. A shuffle is a permutation of the places: it sends the card in place $t$ to a new place. The two shuffles of @fig:prim-opening are

$$
r(t) = 11 - t, \qquad s(t) = \min(2t, \, 23 - 2t) .
$$ {#eq:prim-shuffles}

For $t \le 5$ the smaller number is $2t$, so the upper half goes to the places $0, 2, 4, 6, 8, 10$. For $t \ge 6$ it is $23 - 2t$, so the lower half goes to $11, 9, 7, 5, 3, 1$. Here are both shuffles as products of cycles:

$$
r = (0\ 11)(1\ 10)(2\ 9)(3\ 8)(4\ 7)(5\ 6), \qquad s = (1\ 2\ 4\ 8\ 7\ 9\ 5\ 10\ 3\ 6\ 11) .
$$ {#eq:prim-shuffle-cycles}

The shuffle $r$ undoes itself, and $s$ has order 11. A sequence of shuffles is a product of the letters $r$ and $s$. Since $r^{-1} = r$ and $s^{-1} = s^{10}$, the products already form a group. Call it $G$. The question of the chapter opening is the order of $G$.

## What you see by hand

The shuffle $s$ fixes the place 0 and moves the other eleven places in one cycle. The shuffle $r$ sends 0 to 11. So the powers of $s$ and the shuffle $r$ bring a card from any place to any other place. More is true: we can bring any two cards to any two places. Let the two cards lie in the places $x$ and $y$. Bring the first one to place 0 by some product. The second card is now in a place other than 0, and a power of $s$ moves it to place 1 and does not disturb the first one. So every pair of places goes to $(0, 1)$, and by going backwards $(0, 1)$ goes to every pair.

The numbers follow from the orbit-stabilizer theorem (@thm:act-orbit-stabilizer). The orbit of 0 has 12 places. The orbit of 1 under the stabilizer of 0 has 11 places. So $12 \cdot 11 = 132$ divides the order of $G$. The next steps are not so easy by hand, and we let a computer continue.

## A stabilizer chain

A3 gave the tool, the stabilizer chain (@def:alt-stabilizer-chain). Fix the places $0, 1, 2, \dots$ one after the other. At each step, find the orbit of the next place under the subgroup that fixes all earlier ones. The algorithm of Schreier and Sims (@alg:alt-schreier-sims) computes generators for each of these subgroups. The program of this chapter, tested in `TestTwoShuffles`, finds the orbits in the table.

| Places that are fixed | Next place | Length of its orbit | Product so far |
| --- | --- | --- | --- |
| none | 0 | 12 | 12 |
| 0 | 1 | 11 | 132 |
| 0, 1 | 2 | 10 | 1320 |
| 0, 1, 2 | 3 | 9 | 11880 |
| 0, 1, 2, 3 | 4 | 8 | 95040 |
| 0, 1, 2, 3, 4 | none, the subgroup is trivial | | 95040 |

By @prop:alt-chain-order the order of $G$ is the product of the lengths, $12 \cdot 11 \cdot 10 \cdot 9 \cdot 8 = 95040$. It is the number of ways to choose five different places in order. The identity is the only element that fixes the places $0, 1, 2, 3, 4$. Hence two elements of $G$ that agree on these five places are equal. So the 95040 elements send $(0, 1, 2, 3, 4)$ to 95040 different sequences of five places, and these are all such sequences. This proves the claim of the opening: any five cards go to any five places, and there is exactly one element of $G$ that does it.

Then $G$ is a small part of $S_{12}$. After five cards are placed, there are $7! = 5040$ ways to place the other seven, and $G$ reaches one of them. A computer has found this fact, and it is not an explanation. Chapter 11 builds the group again by hand, and there it gets its name.

::: example ex:prim-other-shuffles (Two perfect shuffles)
Change the shuffles a little. Cut the deck in the middle again, but interleave the two halves without turning one round. There are two ways to do it: the old top card stays on top, or it goes to the second place. The out-shuffle and the in-shuffle are
$$
o(t) = \begin{cases} 2t & t \le 5 \\ 2t - 11 & t \ge 6 , \end{cases} \qquad i(t) = \begin{cases} 2t + 1 & t \le 5 \\ 2t - 12 & t \ge 6 . \end{cases}
$$ {#eq:prim-perfect-shuffles}
The program finds the orbits $12, 10, 8, 2, 2, 2$ and the order $7680$. Now two cards do not go to any two places. The second number is 10 and not 11, so there is a place that $0$ and $1$ cannot reach together. Compute $o(11 - t) = 11 - o(t)$ and $i(11 - t) = 11 - i(t)$. Two cards that lie in mirror places $t$ and $11 - t$ lie in mirror places after each shuffle. So the six pairs $\{t, 11 - t\}$ stay together for ever. Section 1.4 shows how to find such pairs without a lucky guess.
:::

## Words for the whole chapter

*All groups in this book are finite, unless the text says something else.* So are all sets on which a group acts, and we take them nonempty. A group acts on the left. We write $gx$ for the image of the point $x$ under $g$, and $G_x$ for the stabilizer of $x$. The number of points is the *degree* of the action. A *permutation group* on $X$ is a subgroup of $\operatorname{Sym}(X)$, the group of all permutations of $X$. A group $G$ that acts on $X$ gives a permutation group, the image of $G \to \operatorname{Sym}(X)$, and the action is faithful when no element other than 1 fixes every point (@def:act-faithful). An action is transitive if it has only one orbit (@def:act-fixed-points).

For a subset $Y$ of $X$ there are two stabilizers. The *pointwise stabilizer* $G_{(Y)}$ has the elements that fix each point of $Y$. The *setwise stabilizer* $G_{\{Y\}}$ has the elements $g$ with $gY = Y$. The first one is normal in the second one, since it is the kernel of the action of $G_{\{Y\}}$ on $Y$. For the group of the two shuffles and $Y = \{0, 1, 2, 3, 4\}$ the pointwise stabilizer is trivial. The setwise stabilizer has $5! = 120$ elements, one for each order of the five places.

Two facts come back in almost every proof.

::: lemma lem:prim-transitive (Stabilizers in a transitive group) {lean="none: two facts of one line, Mathlib has the first one as a lemma on conjugate stabilizers"}
Let $G$ act transitively on $X$, and let $x \in X$.

1. For $g \in G$ the stabilizer of $gx$ is $g G_x g^{-1}$. So the point stabilizers are all the conjugates of one subgroup.
2. A subgroup $H$ of $G$ is transitive on $X$ if and only if $G = H G_x$.
:::

::: proof
For 1, an element $a$ fixes $gx$ if and only if $g^{-1}ag$ fixes $x$. This says $g^{-1} a g \in G_x$, or $a \in g G_x g^{-1}$. Each point of $X$ is some $gx$, so each stabilizer is one of these conjugates.

For 2, let $H$ be transitive and let $g \in G$. There is an $h \in H$ with $hx = gx$. Then $h^{-1}g \in G_x$ and $g = h (h^{-1} g) \in H G_x$. Conversely, let $G = HG_x$ and let $y \in X$. Then $y = gx$ for some $g = hk$ with $h \in H$ and $k \in G_x$, and $y = hkx = hx$ lies in the orbit of $x$ under $H$.
:::

Inversion turns $G = HG_x$ into $G = G_xH$, so the order of the factors does not matter. For the shuffles, the subgroup $\langle s \rangle$ fixes 0 and is not transitive. So $\langle s \rangle G_x \ne G$ for every place $x$.

::: check chk:prim-opening
1. Where does the card in place 3 go under $rs$, first $s$ and then $r$? Where does it go under $sr$?
2. Show that $r$ and $s$ are both even permutations. What does this say about the number of orders that you can reach?
3. How many elements of $G$ fix the places 0 and 1? How many elements of $G$ exchange them?
:::
