---
title: The area of a relation
---

In $\mathbb{Z}^2$ the word $x^n y^n x^{-n} y^{-n}$ names $1$. Its loop is the boundary of a square of side $n$. To prove the relation from $xy = yx$, you fill this square with unit squares, one for each use of the relator. How many uses do you need? The question measures how hard it is to prove that a word is $1$.

## Area

In this section $\langle S \mid R \rangle$ is a finite presentation of $G$. We leave the empty word out of $R$, and $M$ is the largest length of a relator.

::: definition def:wmet-area (Area of a word)
Let $w$ be a word in $S$ with $w = 1$ in $G$. The **area of a word** $w$, written $\operatorname{Area}(w)$, is the least $N$ for which there are $u_i \in F(S)$, $r_i \in R$ and $\varepsilon_i = \pm 1$ with
$$ w = \prod_{i=1}^{N} u_i r_i^{\varepsilon_i} u_i^{-1} \quad \text{in } F(S) . $$ {#eq:wmet-area}
:::

Such a product exists, since $w \in \langle\langle R \rangle\rangle$. From the definition you can read three rules. The words $w$, $w^{-1}$ and $uwu^{-1}$ have the same area, and $\operatorname{Area}(vw) \le \operatorname{Area}(v) + \operatorname{Area}(w)$. In pictures, $u r u^{-1}$ is a disc on a stick, and in a product of them the sticks fold together and the discs fill the loop of $w$ (@fig:wmet-area).

::: figure fig:wmet-area {fig=g17-wmet-area width=0.95}
The loop of $x^3 y^3 x^{-3} y^{-3}$ in the Cayley graph of $\mathbb{Z}^2$, with edges from $g$ to $gx$, to the right, and to $gy$, up. (a) Nine squares fill it. The numbers give the order of the product in the proof of @prop:wmet-area-square, and the heavy path is the stick $u_3 = x^2y^2$ of square $3$. (b) If you take square $1$ away, eight squares fill the loop $x^2 y x y^2 x^{-3} y^{-3}$ that is left.
:::

::: proposition prop:wmet-area-square (The area of a square)
In the presentation $\langle x, y \mid [x, y] \rangle$ of $\mathbb{Z}^2$, the word $x^n y^n x^{-n} y^{-n}$ has the area $n^2$ for each $n \ge 1$.
:::

::: proof
For the upper bound we use two identities, which hold in each group and follow by induction on $n$:
$$ [x^n, h] = \prod_{i=1}^{n} x^{n-i} [x, h] x^{-(n-i)} , \qquad [x, y^n] = \prod_{j=1}^{n} y^{j-1} [x, y] y^{-(j-1)} . $$ {#eq:wmet-commutator-powers}
With $h = y^n$ they write $[x^n, y^n]$ as a product of $n^2$ conjugates of $[x, y]$.

For the lower bound take the integer matrices
$$ X = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix} , \quad Y = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{pmatrix} , \quad Z = \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix} . $$
The matrix $Z^m$ has the entry $m$ in the corner, and $Z$ commutes with $X$ and $Y$. Multiply out: $X^nY^n = Z^{n^2} Y^nX^n$, so $[X^n, Y^n] = Z^{n^2}$, and $[X, Y] = Z$. Let $\varphi \colon F(\{x, y\}) \to \mathrm{GL}(3, \mathbb{Z})$ send $x$ to $X$ and $y$ to $Y$. It sends each conjugate of $[x, y]^{\pm 1}$ to $Z^{\pm 1}$. So a product of $N$ such conjugates goes to $Z^m$ with $|m| \le N$. The word $[x^n, y^n]$ goes to $Z^{n^2}$, so $N \ge n^2$.
:::

So $x^3y^3x^{-3}y^{-3}$ has area $9$: nine squares fill it, and no eight do. The lower bound comes from a larger group in which the relator is not $1$ but central. @sec:wmet-gallery studies this group.

## The Dehn function

::: definition def:wmet-dehn-function (Dehn function)
The **Dehn function** of the presentation is
$$ \delta(n) = \max \{ \operatorname{Area}(w) : w \text{ a word in } S , \ \ell(w) \le n , \ w = 1 \text{ in } G \} . $$
For functions $f, g \colon \mathbb{N} \to [0, \infty)$ we write $f \preceq g$ if there is a constant $C \ge 1$ with $f(n) \le C g(Cn + C) + Cn + C$ for all $n$.
:::

The maximum is over finitely many words, so $\delta(n)$ is finite. The linear term in the relation $\preceq$ is needed. The presentations $\langle a \mid \varnothing \rangle$ and $\langle a, b \mid b \rangle$ both give $\mathbb{Z}$. The first has $\delta = 0$. In the second the word $b^n$ has area $n$, since the homomorphism to $\mathbb{Z}$ that counts the letters $b$ sends each conjugate of $b^{\pm 1}$ to $\pm 1$.

::: proposition prop:wmet-dehn-invariant (The growth of the area belongs to the group)
Let $\delta$ and $\delta'$ be the Dehn functions of two finite presentations $\langle S \mid R \rangle$ and $\langle T \mid Q \rangle$ of the same group. Then $\delta \preceq \delta'$ and $\delta' \preceq \delta$.
:::

::: proof
By symmetry it is enough to show $\delta \preceq \delta'$. Take homomorphisms $\alpha \colon F(S) \to F(T)$ and $\beta \colon F(T) \to F(S)$ that keep the named element of $G$, as in the proof of @prop:wmet-fp-generators. Let $L$ be the largest length of a word $\alpha(s)$. The finitely many words $\beta(q)$ with $q \in Q$ and $s^{-1}\beta(\alpha(s))$ with $s \in S$ name $1$ in $G$. Let $A$ be the largest of their areas for $\langle S \mid R \rangle$.

Let $w = x_1 \cdots x_n$ be a word in $S$ with $w = 1$ in $G$. Then $\alpha(w)$ has length at most $Ln$, so it is a product of at most $\delta'(Ln)$ conjugates of elements $q^{\pm 1}$. Apply $\beta$: the word $\beta(\alpha(w))$ has area at most $A \delta'(Ln)$. Now compare it with $w$. We have $\beta(\alpha(x_i)) = x_ic_i$, where $c_i$ has area at most $A$ by the rules for the area. In the product $x_1c_1x_2c_2 \cdots x_nc_n$ move the $c_i$ to the left. Each becomes a conjugate, so $\beta(\alpha(w)) = c_1' \cdots c_n' w$ with $\operatorname{Area}(c_i') \le A$. So $\operatorname{Area}(w) \le A \delta'(Ln) + An$. Take for $C$ the largest of $A$, $L$ and $1$. The function $\delta'$ is increasing, so $\delta(n) \le C \delta'(Cn + C) + Cn + C$.
:::

For $\mathbb{Z}^2$ the word of @prop:wmet-area-square has length $4n$, so $\delta(4n) \ge n^2$. On the other side, a word of length $n$ that names $1$ can be sorted with at most $n^2$ exchanges of neighbouring letters, and each exchange costs one relator. So the Dehn function of $\mathbb{Z}^2$ grows like $n^2$. Chapter 4 shows that the groups with a linear Dehn function are the hyperbolic groups.

## The word problem

How far away from $1$ do the sticks $u_i$ in @eq:wmet-area go? We need a bound to turn the area into an algorithm.

::: lemma lem:wmet-sticks (Short sticks)
Let $w = 1$ in $G$, $\ell(w) = n$ and $\operatorname{Area}(w) = N \ge 1$. Then $w$ is a product as in @eq:wmet-area with $N$ factors and $\ell(u_i) \le 2n + 3MN$ for each $i$.
:::

::: proof
We may assume that $w$ is reduced. Take a product with $N$ factors and draw it in the plane. For each $i$ draw a stick that reads $u_i$ from a point $o$, and at its end a loop that reads $r_i^{\varepsilon_i}$ and bounds a face. The path round the whole figure reads the word $\prod u_i r_i^{\varepsilon_i} u_i^{-1}$. If this word is not reduced, two edges that follow each other on the outside read $x$ and $x^{-1}$. Let the first go from $a$ to $b$ and the second from $b$ to $c$. If $c \ne a$, fold them together in the plane. If $c = a$, they bound a part of the figure, or they are one edge run twice, and we cut this part off. In both cases the outside word loses the pair $xx^{-1}$, and no face is added. After finitely many steps the outside word is reduced, so it is $w$.

Now each edge lies on a face or on the outside, so there are at most $E = MN + n$ edges. We take the figure apart. If there is a face, some edge $x$ of a face lies on the outside. Let the outside word be $pxq$, and let the boundary of the face read $xv$ from the start of $x$. Then
$$ pxq = \left( p \, (xv) \, p^{-1} \right) \left( p v^{-1} q \right) \quad \text{in } F(S) . $$ {#eq:wmet-peel}
Delete the edge $x$ and the face. The figure that is left is connected, it has one face less, and its outside word is $pv^{-1}q$. When no face is left, the figure is a tree and its outside word is $1$ in $F(S)$. So $w$ is a product of at most $N$ conjugates $p(xv)p^{-1}$. The word $p$ runs along the outside, which passes each edge at most twice, so $\ell(p) \le 2E$. The word $xv$ is a relator or its inverse, read from another starting point. This changes $p$ by at most $M$ letters, and $2E + M \le 2n + 3MN$. The number of factors is $N$, since $N$ is the area.
:::

::: theorem thm:wmet-word-problem (Word problem and Dehn function)
Let $\langle S \mid R \rangle$ be a finite presentation with the Dehn function $\delta$. The word problem of $\langle S \mid R \rangle$ is solvable exactly if there is a computable function $f \colon \mathbb{N} \to \mathbb{N}$ with $\delta(n) \le f(n)$ for all $n$.
:::

::: proof
Suppose that $f$ exists, and let $w$ be a word of length $n$. List all products as in @eq:wmet-area with at most $f(n)$ factors and with $\ell(u_i) \le 2n + 3Mf(n)$. The list is finite. By @lem:wmet-sticks it contains the reduced form of $w$ if $w = 1$ in $G$, and otherwise it does not contain it.

Now suppose that an algorithm solves the word problem. For a given $n$, use it to find all words of length at most $n$ that are $1$ in $G$. For each of them list all products as in @eq:wmet-area, in some fixed order, until the word appears. This stops, since the word lies in $\langle\langle R \rangle\rangle$. Let $f(n)$ be the largest number of factors in the products found. Then $f$ is computable and $\delta(n) \le f(n)$.
:::

By the theorem of Novikov and Boone some finite presentation has an unsolvable word problem (@thm:pres-novikov-boone; A3 states this theorem and does not prove it). Let $\delta$ be its Dehn function, and let $f$ be a computable function. Then $\delta(n) > f(n)$ for infinitely many $n$. Otherwise we could change $f$ at finitely many places and get a computable bound for $\delta$. So for each computable function $f$ and infinitely many $n$ there is a word of length at most $n$ that is $1$ in this group, but each proof of it uses more than $f(n)$ relators.

::: check chk:wmet-dehn
1. What is the area of $x^2 y x^{-2} y^{-1}$ in $\langle x, y \mid [x, y] \rangle$?
2. In $\langle a \mid a^3 \rangle$, what is the area of $a^{3k}$?
3. A presentation has the Dehn function $\delta(n) = 5n + 3$. Is its word problem solvable?
:::
