---
title: Modular lattices
---

@sec:dml-opening found the modular law @eq:dml-modular as the part of the distributive law that survives for subspaces. This section proves that it holds for all subspaces, finds the one small lattice that breaks it, and gives its main consequence: two intervals of the same shape.

## The law

::: definition def:dml-modular (Modular lattice) {lean="none: Mathlib has the class `IsModularLattice` with one half of this law, and the other half always holds; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
A lattice $L$ is a **modular lattice** if for all $x, y, z \in L$ with $x \le z$,

$$ x \vee (y \wedge z) = (x \vee y) \wedge z . $$
:::

Half of the law holds in every lattice. Let $x \le z$. Then $x \le x \vee y$ and $x \le z$, so $x \le (x \vee y) \wedge z$. Also $y \wedge z \le y \le x \vee y$ and $y \wedge z \le z$, so $y \wedge z \le (x \vee y) \wedge z$. Together,

$$ x \vee (y \wedge z) \le (x \vee y) \wedge z \qquad \text{for } x \le z , $$ {#eq:dml-modular-inequality}

in every lattice. So to prove that $L$ is modular, you check only the inequality $\ge$. Mathlib defines `IsModularLattice` in exactly this way.

The modular law is its own dual. The dual law says: for $z \le x$, $x \wedge (y \vee z) = (x \wedge y) \vee z$. Write it with $z$ as the smaller element on the left: $z \vee (y \wedge x) = (z \vee y) \wedge x$ for $z \le x$. This is the modular law with the names $x$ and $z$ exchanged. So the dual of a modular lattice is modular.

::: proposition prop:dml-subspaces (Subspaces form a modular lattice) {lean="none: Mathlib has the instance for `Submodule`; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Let $V$ be a vector space over a field. The subspaces of $V$ form a modular lattice, with $X \vee Y = X + Y$ and $X \wedge Y = X \cap Y$. The normal subgroups of a group $G$ form a modular lattice, with $X \vee Y = XY$ and $X \wedge Y = X \cap Y$.
:::

::: proof
The intersection $X \cap Y$ is a subspace, and it contains each subspace that lies in both $X$ and $Y$. So it is the meet. The sum $X + Y = \{x + y : x \in X, y \in Y\}$ is a subspace that contains $X$ and $Y$. Each subspace that contains $X$ and $Y$ contains all sums $x + y$. So $X + Y$ is the join.

Let $X \subseteq Z$, and let $Y$ be any subspace. By @eq:dml-modular-inequality we must show $(X + Y) \cap Z \subseteq X + (Y \cap Z)$. Let $v \in (X + Y) \cap Z$. Then $v = x + y$ with $x \in X$ and $y \in Y$, and $v \in Z$. Now $x \in X \subseteq Z$, so $y = v - x$ is in $Z$, and so $y \in Y \cap Z$. Hence $v = x + y \in X + (Y \cap Z)$.

For normal subgroups the same steps work. The product $XY = \{xy : x \in X, y \in Y\}$ of two normal subgroups is a normal subgroup, and it is the smallest subgroup that contains $X$ and $Y$. Indeed $xy \cdot x'y' = x (y x' y^{-1}) \cdot y y'$, and $(xy)^{-1} = (y^{-1} x^{-1} y) \, y^{-1}$. Also $g (xy) g^{-1} = (g x g^{-1})(g y g^{-1})$. All three are in $XY$. If $X \subseteq Z$ and $v = xy \in Z$, then $y = x^{-1} v \in Z$.
:::

::: example ex:dml-f2-squared (The subspaces of the plane over two elements)
The space $\mathbb{F}_2^2$ has four vectors, $00$, $10$, $01$, $11$. Its subspaces are $\{00\}$, the three lines $\{00, 10\}$, $\{00, 01\}$, $\{00, 11\}$, and the whole space. Two different lines meet in $\{00\}$, and their sum holds three nonzero vectors, so it is the whole space. So $L_2(2)$ is the diamond $M_3$, and the three lines play the role of $U$, $W$, $Z$ in @fig:dml-lines. By @prop:dml-subspaces the diamond is modular. You can also check this by hand in @exr:dml-m3-modular.
:::

## The pentagon

::: theorem thm:dml-pentagon (Dedekind's criterion) {lean="none: Mathlib has no criterion with N_5 at commit fc4f59e577f; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
A lattice is modular if and only if it has no sublattice isomorphic to the pentagon $N_5$.
:::

::: proof
Plan: first we show that $N_5$ breaks the law. Then we show that three elements $a < c$ and $b$ give a sublattice $N_5$ when $a$ and $c$ have the same meet and the same join with $b$. Last, a failure of the law gives such three elements.

Step 1. Name the elements of $N_5$ as in @ex:dml-five-lattices: $\hat{0} < a < c < \hat{1}$ and $b$. Then $a \le c$, and

$$ a \vee (b \wedge c) = a \vee \hat{0} = a , \qquad (a \vee b) \wedge c = \hat{1} \wedge c = c \ne a . $$

A sublattice $S$ of $L$ uses the operations of $L$. So if $S \cong N_5$, the same three elements break the modular law in $L$, and $L$ is not modular.

Step 2. Let $a < c$ and $b$ be elements of $L$ with $a \wedge b = c \wedge b = o$ and $a \vee b = c \vee b = i$. We show that $b$ is comparable to neither $a$ nor $c$.

- If $b \le a$, then $b \le c$, so $a \wedge b = b$ and $c \wedge b = b$. Then $a \vee b = a$ and $c \vee b = c$, so $a = c$.
- If $a \le b$, then $a \vee b = b$. So $c \le c \vee b = a \vee b = b$, and $c = c \wedge b = a \wedge b = a$.
- If $b \le c$, then $b = c \wedge b = a \wedge b \le a$, the first case.
- If $c \le b$, then $a \le b$, the second case.

Each case gives $a = c$, which is false. So $b$ is incomparable to $a$ and $c$. Hence $o < a$, since $o = a$ would give $a \le b$. In the same way $c < i$, and $o < b < i$. The five elements $o < a < c < i$ and $b$ are distinct: $b$ differs from $a$ and $c$ since it is incomparable to them, and from $o$ and $i$ since $o < b < i$.

They form a sublattice. The join and the meet of two comparable elements is one of them. The pairs that are not comparable are $\{a, b\}$ and $\{c, b\}$, and their meets and joins are $o$ and $i$. So the set $\{o, a, b, c, i\}$ is closed under $\vee$ and $\wedge$. Its order is that of $N_5$, so it is a sublattice isomorphic to $N_5$, as in @fig:dml-pentagon.

Step 3. Let $L$ be not modular. Then there are $x \le z$ and $y$ with $x \vee (y \wedge z) \ne (x \vee y) \wedge z$. Let

$$ a = x \vee (y \wedge z) , \qquad c = (x \vee y) \wedge z , \qquad b = y . $$

By @eq:dml-modular-inequality, $a \le c$, and so $a < c$. We compute the four meets and joins.

- $c \wedge b = (x \vee y) \wedge z \wedge y = y \wedge z$, since $y \le x \vee y$.
- $y \wedge z \le a$ and $y \wedge z \le b$, so $y \wedge z \le a \wedge b \le c \wedge b = y \wedge z$. So $a \wedge b = y \wedge z$.
- $a \vee b = x \vee (y \wedge z) \vee y = x \vee y$, since $y \wedge z \le y$.
- $c \le x \vee y$ and $b \le x \vee y$, so $x \vee y = a \vee b \le c \vee b \le x \vee y$. So $c \vee b = x \vee y$.

So $a \wedge b = c \wedge b$ and $a \vee b = c \vee b$, and Step 2 gives a sublattice $N_5$.
:::

::: figure fig:dml-pentagon {fig=d13-dml-pentagon width=0.6}
The pentagon that a failure of the modular law gives. For $x \le z$, the elements $a = x \vee (y \wedge z)$ and $c = (x \vee y) \wedge z$ satisfy $a < c$, and together with $b = y$, $y \wedge z$ and $x \vee y$ they form a sublattice $N_5$.
:::

Step 2 gives a fast test, and the package `examples/D13/lattice` uses it. For each pair $a < c$, the loop looks for an element $b$ with the same meet and the same join with $a$ as with $c$.

```go file=examples/D13/lattice/lattice.go region=n5
for a = range l.N {
    for c = range l.N {
        if a == c || !l.Leq[a][c] {
            continue
        }
        for b = range l.N {
            if l.meet[a][b] == l.meet[c][b] && l.join[a][b] == l.join[c][b] {
                return a, b, c, true
            }
        }
    }
}
```

By Steps 2 and 3, this loop finds a triple exactly when the lattice is not modular. The tests check this against the law itself on all 78 lattices with at most 7 elements. Of the 53 lattices with 7 elements, 16 are modular.

::: example ex:dml-alternating (Subgroups need not form a modular lattice)
The normal subgroups of a group form a modular lattice, but all subgroups need not. Take the alternating group $A_4$, its subgroup $V = \{e, (12)(34), (13)(24), (14)(23)\}$ of order 4, the subgroup $A = \{e, (12)(34)\}$ of order 2, and the subgroup $B$ of order 3 generated by $(123)$. Orders show that $A \cap B = V \cap B = \{e\}$. The subgroup generated by $A$ and $B$ holds $(12)(34)$ and its conjugate $(123)(12)(34)(123)^{-1} = (14)(23)$, so it holds $V$ and $B$. Its order is then a multiple of 4 and of 3, so it is $A_4$. In the same way $V \vee B = A_4$. So $\{e\} < A < V < A_4$ and $B$ form a sublattice $N_5$ of the subgroups of $A_4$, as in Step 2.
:::

## Two intervals of the same shape

In a modular lattice, the interval below $a$ and above $a \wedge b$ has the same shape as the interval above $b$ and below $a \vee b$. For subspaces of a space of finite dimension, the two intervals then have the same length, and this is the rule $\dim a - \dim (a \cap b) = \dim (a + b) - \dim b$ of A1.

::: theorem thm:dml-transposition (Transposition) {lean="none: Mathlib has this isomorphism as `infIccOrderIsoIccSup`; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Let $L$ be a modular lattice, and let $a, b \in L$. The maps

$$ \begin{aligned} \varphi \colon [a \wedge b, \, a] &\to [b, \, a \vee b] , & x &\mapsto x \vee b , \\ \psi \colon [b, \, a \vee b] &\to [a \wedge b, \, a] , & y &\mapsto y \wedge a \end{aligned} $$

are isomorphisms of lattices, and each is the inverse of the other.
:::

::: proof
The maps land in the right intervals. If $a \wedge b \le x \le a$, then $b \le x \vee b \le a \vee b$. If $b \le y \le a \vee b$, then $a \wedge b \le y \wedge a \le a$. Both maps keep the order.

Let $x \in [a \wedge b, a]$. Since $x \le a$, the modular law gives

$$ \psi(\varphi(x)) = (x \vee b) \wedge a = x \vee (b \wedge a) = x , $$

where the last step uses $a \wedge b \le x$. Let $y \in [b, a \vee b]$. Since $b \le y$, the modular law with the smaller element $b$ gives

$$ \varphi(\psi(y)) = (y \wedge a) \vee b = b \vee (a \wedge y) = (b \vee a) \wedge y = y , $$

where the last step uses $y \le a \vee b$. So $\varphi$ and $\psi$ are inverse bijections that keep the order both ways. By @sec:dml-operations they are isomorphisms of lattices.
:::

::: pitfall pit:dml-transposition-n5 (The transposition fails without the law)
In $N_5$, with the names of @ex:dml-five-lattices, take $c$ and $b$. Then $c \wedge b = \hat{0}$ and $c \vee b = \hat{1}$. The interval $[\hat{0}, c] = \{\hat{0}, a, c\}$ has three elements, but $[b, \hat{1}] = \{b, \hat{1}\}$ has two. The map $x \mapsto x \vee b$ sends both $a$ and $c$ to $\hat{1}$.
:::

::: example ex:dml-f2-cubed (A transposition in three dimensions)
In $\mathbb{F}_2^3$ take the plane $a = \{000, 100, 010, 110\}$ and the line $b = \{000, 001\}$. Then $a \wedge b = \{000\}$ and $a \vee b = \mathbb{F}_2^3$. The interval $[\{000\}, a]$ holds $\{000\}$, the three lines of $a$, and $a$. The interval $[b, \mathbb{F}_2^3]$ holds $b$, the three planes that contain $001$, and $\mathbb{F}_2^3$. Both are diamonds $M_3$. The map $x \mapsto x + b$ sends the three lines to the three planes:

$$ \begin{aligned} \{000, 100\} &\mapsto \{000, 100, 001, 101\} , \\ \{000, 010\} &\mapsto \{000, 010, 001, 011\} , \\ \{000, 110\} &\mapsto \{000, 110, 001, 111\} . \end{aligned} $$

The map $y \mapsto y \cap a$ takes each plane back to its line. @fig:dml-transposition draws the two intervals inside $L_3(2)$.
:::

::: figure fig:dml-transposition {fig=d13-dml-transposition width=0.8}
The transposition of @ex:dml-f2-cubed. The lower interval $[a \wedge b, a]$ and the upper interval $[b, a \vee b]$ are both diamonds. The map $x \mapsto x \vee b$ sends each element of the lower diamond to the element in the same place of the upper diamond, and $y \mapsto y \wedge a$ sends it back.
:::

In a modular lattice, @thm:dml-transposition has a first consequence on covers. If $a \wedge b \lessdot a$, so that $[a \wedge b, a]$ has exactly two elements, then $[b, a \vee b]$ has two elements too, and $b \lessdot a \vee b$. Here we write $x \lessdot y$ when $y$ covers $x$ in the sense of D2 Chapter 9: $x < y$, and no $z$ has $x < z < y$. @sec:dml-semimodular builds on this condition on covers.

::: check chk:dml-modular

1. In the lattice of the subspaces of $\mathbb{R}^3$, take $x$ a line, $z$ a plane that contains $x$, and $y$ a line not in $z$. Compute both sides of the modular law.
2. Is the chain $C_3$ modular? Use @thm:dml-pentagon.
3. In $D_{12}$, take $a = 4$ and $b = 6$. List the intervals $[a \wedge b, a]$ and $[b, a \vee b]$ and the map $x \mapsto x \vee b$.
:::
