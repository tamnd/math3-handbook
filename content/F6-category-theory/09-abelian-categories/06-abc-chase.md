---
title: Diagram chases
---

This section proves the five lemma, the snake lemma and the three by three lemma for modules. The proofs follow elements around a commutative diagram, and the method is called a diagram chase. @sec:abc-embedding shows that the same lemmas hold in every abelian category.

## Chasing elements

A **diagram chase** proves a statement about a commutative diagram of modules with exact rows by following elements. Each step uses one of three moves: apply a map and use a commuting square, use exactness to find a preimage, or use that a map is mono or epi. The five lemma is the first instance.

::: theorem thm:abc-five (The five lemma)
Let $R$ be a ring, and consider a commutative diagram of $R$-modules
$$ \begin{array}{ccccccccc} A_1 & \xrightarrow{f_1} & A_2 & \xrightarrow{f_2} & A_3 & \xrightarrow{f_3} & A_4 & \xrightarrow{f_4} & A_5 \\ \downarrow a_1 & & \downarrow a_2 & & \downarrow a_3 & & \downarrow a_4 & & \downarrow a_5 \\ B_1 & \xrightarrow{g_1} & B_2 & \xrightarrow{g_2} & B_3 & \xrightarrow{g_3} & B_4 & \xrightarrow{g_4} & B_5 \end{array} $$
with exact rows.

1. If $a_2$ and $a_4$ are mono and $a_1$ is epi, then $a_3$ is mono.
2. If $a_2$ and $a_4$ are epi and $a_5$ is mono, then $a_3$ is epi.
3. If $a_1$ is epi, $a_2$ and $a_4$ are isomorphisms and $a_5$ is mono, then $a_3$ is an isomorphism.
:::

::: proof
For part 1, let $x \in A_3$ with $a_3(x) = 0$. Then $a_4(f_3(x)) = g_3(a_3(x)) = 0$, so $f_3(x) = 0$ since $a_4$ is mono. By exactness at $A_3$, $x = f_2(y)$ for some $y \in A_2$. Then $g_2(a_2(y)) = a_3(f_2(y)) = 0$, so by exactness at $B_2$, $a_2(y) = g_1(z')$ for some $z' \in B_1$. Since $a_1$ is epi, $z' = a_1(z)$ for some $z \in A_1$. Then $a_2(f_1(z)) = g_1(a_1(z)) = a_2(y)$, so $f_1(z) = y$ since $a_2$ is mono. So $x = f_2(f_1(z)) = 0$, and $a_3$ is mono.

Part 2 is the dual chase, and @exr:abc-prove-five carries it out. Part 3 follows from parts 1 and 2, since a bijective homomorphism of modules is an isomorphism.
:::

::: lean thm:abc-five
:::

@fig:abc-five shows the six steps of the chase in part 1.

::: figure fig:abc-five {fig=f6-abc-five width=0.95}
The five lemma, and the diagram chase that proves that the middle map is a monomorphism. Left: two exact rows of five objects and four commuting squares. If $a_1$ is an epimorphism, $a_2$ and $a_4$ are isomorphisms and $a_5$ is a monomorphism, then $a_3$ is an isomorphism. Right: the chase for $a_3$ mono, from $x$ in $A_3$ with $a_3(x) = 0$. Step 1 is $a_3(x) = 0$. Step 2: $a_4(f_3(x)) = g_3(a_3(x)) = 0$, so $f_3(x) = 0$ as $a_4$ is mono. Step 3: $x = f_2(y)$ by exactness at $A_3$. Step 4: $g_2(a_2(y)) = a_3(x) = 0$, so $a_2(y) = g_1(z')$ by exactness at $B_2$. Step 5: $z' = a_1(z)$ as $a_1$ is epi. Step 6: $a_2(f_1(z)) = g_1(z') = a_2(y)$, so $y = f_1(z)$ as $a_2$ is mono, and $x = f_2(f_1(z)) = 0$. The program checks the lemma on all $73728$ diagrams that meet the hypotheses when each object is $\mathbb{Z}/12$ and each map is multiplication by an element of $\mathbb{Z}/12$.
:::

Three instances follow.

1. *The short five lemma.* Take $A_1 = A_5 = B_1 = B_5 = 0$. For a map of short exact sequences $0 \to A \to B \to C \to 0$ with the outer maps isomorphisms, the middle map is an isomorphism.
2. *Splitting.* Let $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ be short exact, and let $r \colon B \to A$ satisfy $r f = 1_A$. Then $(r, g) \colon B \to A \oplus C$ is a map to the split sequence with the identities on $A$ and $C$. By the short five lemma it is an isomorphism, which is part of the splitting lemma (@thm:modh-split).
3. *Finite groups.* The test `TestFive` of the package finds the $72$ exact rows of four multiplications on $\mathbb{Z}/12$. It draws $40000$ diagrams from two such rows, with units of $\mathbb{Z}/12$ as the outer vertical maps and a random middle map. The $182$ diagrams that commute meet the hypotheses of part 3, and in each of them $a_3$ is one of the units $1, 5, 7, 11$.

The lemma also shows that some maps do not exist. The sequences $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ and $0 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \oplus \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$ have the same outer terms. A commuting map between them with identities at both ends would be an isomorphism by the short five lemma. The middle groups are not isomorphic, so there is no such map.

## The snake lemma

A map of two short exact sequences gives maps between the kernels and between the cokernels of the three vertical maps. The snake lemma joins the two short sequences into one exact sequence of six terms. The connecting map $\delta$ goes from the last kernel to the first cokernel, and in a picture of the diagram it winds like a snake.

::: theorem thm:abc-snake (The snake lemma)
Let $R$ be a ring, and consider a commutative diagram of $R$-modules
$$ \begin{array}{cccccccc} & & A & \xrightarrow{i} & B & \xrightarrow{p} & C & \to 0 \\ & & \downarrow a & & \downarrow b & & \downarrow c \\ 0 \to & & A' & \xrightarrow{i'} & B' & \xrightarrow{p'} & C' \end{array} $$
with exact rows. Then there is a homomorphism $\delta \colon \ker c \to \operatorname{coker} a$ such that
$$ \ker a \to \ker b \to \ker c \xrightarrow{\delta} \operatorname{coker} a \to \operatorname{coker} b \to \operatorname{coker} c $$
is exact, where the other maps come from $i$, $p$, $i'$ and $p'$. If $i$ is mono, then $\ker a \to \ker b$ is mono. If $p'$ is epi, then $\operatorname{coker} b \to \operatorname{coker} c$ is epi.
:::

::: proof
The map $i$ sends $\ker a$ into $\ker b$, since $b(i(x)) = i'(a(x))$. In the same way $p$ sends $\ker b$ into $\ker c$. The map $i'$ sends $\operatorname{im} a$ into $\operatorname{im} b$, so it induces $\operatorname{coker} a \to \operatorname{coker} b$, and $p'$ induces $\operatorname{coker} b \to \operatorname{coker} c$.

To define $\delta$, let $z \in \ker c$. Since $p$ is epi, $z = p(y)$ for some $y \in B$. Then $p'(b(y)) = c(p(y)) = c(z) = 0$, so $b(y) = i'(x)$ for some $x \in A'$, by exactness at $B'$. This $x$ is unique, since $i'$ is mono. Put $\delta(z) = x + \operatorname{im} a$. If $y_1$ is another lift of $z$, then $p(y - y_1) = 0$, so $y - y_1 = i(w)$ for some $w \in A$. Then $b(y - y_1) = b(i(w)) = i'(a(w))$, so the two values of $x$ differ by $a(w) \in \operatorname{im} a$. So $\delta(z)$ does not depend on the lift. If $y$ lifts $z$ and $y_1$ lifts $z_1$, then $y + y_1$ lifts $z + z_1$ and $r y$ lifts $r z$, so $\delta$ is a homomorphism.

Exactness at $\ker c$: for $y \in \ker b$ we may lift $p(y)$ by $y$, and then $b(y) = 0$ gives $x = 0$, so $\delta(p(y)) = 0$. Conversely, let $\delta(z) = 0$, so $x = a(w)$ for some $w \in A$. Then $b(y - i(w)) = i'(x) - i'(a(w)) = 0$, so $y - i(w) \in \ker b$, and $p(y - i(w)) = p(y) = z$.

Exactness at $\operatorname{coker} a$: the class of $\delta(z)$ maps to the class of $i'(x) = b(y)$ in $\operatorname{coker} b$, which is $0$. Conversely, let $x \in A'$ with $i'(x) = b(y)$ for some $y \in B$. Then $c(p(y)) = p'(b(y)) = p'(i'(x)) = 0$, so $z = p(y) \in \ker c$, and $\delta(z) = x + \operatorname{im} a$ by the definition. Exactness at $\ker b$ and at $\operatorname{coker} b$, and the last two statements, are chases of the same kind, and @exr:abc-prove-snake carries them out.
:::

::: lean thm:abc-snake
:::

@fig:abc-snake shows the construction of $\delta$, and an instance where $\delta$ is an isomorphism.

::: figure fig:abc-snake {fig=f6-abc-snake width=0.95}
The snake lemma: a map of exact rows gives a six-term exact sequence through the kernels and the cokernels of the vertical maps. Left: rows $A \to B \to C \to 0$ and $0 \to A' \to B' \to C'$ with vertical maps $a$, $b$, $c$. The connecting map $\delta \colon \ker c \to \operatorname{coker} a$ lifts $z$ to $y$ in $B$, sends $y$ by $b$ into the image of $A'$, and takes the class of the preimage in $\operatorname{coker} a$. Right: both rows are $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$, and the vertical maps are $0$, $2$ and $0$. Each of the six groups has $2$ elements, and $\delta$ is an isomorphism. The program checks that the squares commute and the rows are exact, checks that $\delta$ does not depend on the lift, and checks exactness at the four inner places of the sequence.
:::

Three instances follow.

1. *Multiplication.* Let both rows be $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$, and let each vertical map be multiplication by an odd integer $n$. On $\mathbb{Z}/2$ this map is $1$, and all six groups but $\operatorname{coker} a = \operatorname{coker} b = \mathbb{Z}/n$ vanish. The sequence says $\mathbb{Z}/n \to \mathbb{Z}/n$ is an isomorphism, and it is multiplication by $2$, which is invertible mod $n$.
2. *Integers mod $6$.* In `TestSnakeZ6` both rows are $0 \to \mathbb{Z}/2 \to \mathbb{Z}/6 \to \mathbb{Z}/3 \to 0$, and each vertical map is multiplication by $k$. For $k = 2$ the six groups have the orders $2, 2, 1, 2, 2, 1$, and for $k = 3$ they have the orders $1, 3, 3, 1, 3, 3$.
3. *Orders.* In an exact sequence of finite groups that starts and ends with $0$, the alternating product of the orders is $1$. For short exact rows of finite groups, the six-term sequence starts and ends with $0$. So the ratio $|\operatorname{coker} b| / |\ker b|$ is the product of the same ratios for $a$ and $c$.

The package computes $\delta$ on finite groups by trying every lift.

::: algorithm alg:abc-snake (The connecting map on finite groups)
1. let $z \in \ker c$, and set $d$ to none
2. for each $y \in B$ with $p(y) = z$
3. | find the $x \in A'$ with $i'(x) = b(y)$; if there is none, fail
4. | let $e$ be the class of $x$ in $A' / \operatorname{im} a$
5. | if $d$ is not none and $d \ne e$, fail; otherwise set $d = e$
6. return $d$
:::

::: lean alg:abc-snake
:::

Step 3 searches $A'$, so the cost is $O(|B| \, |A'|)$ evaluations, plus $O(|\operatorname{im} a|)$ additions for each class in step 4. A run that does not fail checks that $\delta(z)$ does not depend on the lift. Here is the body of the loop.

```go file=examples/F6/abelian/abelian.go region=snake
y := s.B.Src.Element(i)
if s.C.Src.Index(s.P.Apply(y)) != s.C.Src.Index(z) {
    continue // y is not a lift of z
}
by := s.B.Apply(y) // P2(b(y)) = c(P(y)) = c(z) = 0
x := -1            // the unique x in A2 with I2(x) = b(y)
for j := 0; j < s.I2.Src.Order(); j++ {
    if s.I2.Dst.Index(s.I2.Apply(s.I2.Src.Element(j))) == s.B.Dst.Index(by) {
        x = j
    }
}
if x < 0 {
    return 0, fmt.Errorf("abelian: b(y) is not in the image of I2")
}
cls := coset(s.A.Dst, imA, s.A.Dst.Element(x)) // δ(z) = x + im a
```

## The three by three lemma

::: lemma lem:abc-three-by-three (The three by three lemma) {lean="none: the proof is three diagram chases on modules with nine objects and twelve maps, or the snake lemma moved over from modules, over 150 lines in all"}
Consider a commutative diagram of $R$-modules with three rows $0 \to A_1 \to A_2 \to A_3 \to 0$, $0 \to B_1 \to B_2 \to B_3 \to 0$ and $0 \to C_1 \to C_2 \to C_3 \to 0$, and with exact columns $0 \to A_j \to B_j \to C_j \to 0$ for $j = 1, 2, 3$. If the first two rows are exact, then the third row is exact.
:::

::: proof
Apply @thm:abc-snake to the map from the first row to the second, with the vertical maps $\alpha_j \colon A_j \to B_j$. Each $\alpha_j$ is mono, so its kernel is $0$, and its cokernel is $B_j \to C_j$. The maps between the cokernels are the maps $C_1 \to C_2 \to C_3$ of the third row, since the diagram commutes and $B_j \to C_j$ is epi. The six-term sequence is $0 \to 0 \to 0 \to C_1 \to C_2 \to C_3$, and it is exact at $C_2$. Exactness at $C_1$ says that $C_1 \to C_2$ is mono, since its kernel is the image of $\ker \alpha_3 = 0$. The map $B_2 \to B_3$ is epi, so $C_2 \to C_3$ is epi. So $0 \to C_1 \to C_2 \to C_3 \to 0$ is exact.
:::

For instance, let the first two rows both be $0 \to \mathbb{Z} \xrightarrow{i_1} \mathbb{Z}^2 \xrightarrow{p_2} \mathbb{Z} \to 0$, and let each map $\alpha_j$ be multiplication by $2$. The columns are $0 \to \mathbb{Z}^{n} \xrightarrow{2} \mathbb{Z}^{n} \to (\mathbb{Z}/2)^{n} \to 0$ for $n = 1, 2, 1$, and the lemma shows that $0 \to \mathbb{Z}/2 \to (\mathbb{Z}/2)^2 \to \mathbb{Z}/2 \to 0$ is exact.

::: check chk:abc-chase
1. In the five lemma, which hypothesis does part 1 not use?
2. Compute $\delta$ for the snake diagram with both rows $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ and the vertical maps $0$, $0$, $0$.
3. For the rows $0 \to \mathbb{Z} \xrightarrow{1} \mathbb{Z} \to 0 \to 0$ and vertical maps $3$, $3$, $0$, write the six-term sequence.
:::
