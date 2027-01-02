---
title: Rectification
---

This section proves that all orders of slides give the same tableau. A slide changes the reading word only by Knuth moves. So the final tableau has a reading word in the Knuth class of $w(T)$, and by @thm:jdtq-plactic-classes only one tableau has this property.

## The reading word of a skew tableau

The reading word $w(T)$ of a skew tableau $T$ lists the entries of $T$ row by row, from the bottom row to the top row. It reads each row from left to right. The cells of the inner shape have no entries, and we skip them. For a tableau this is the reading word of Chapter 6. For example, $w(\cdot\,\cdot\,2 \mid \cdot\,1 \mid 3\,4) = 3\,4\,1\,2$. For a filling with an empty cell we also skip the empty cell.

Let $T$ be a skew tableau of shape $\lambda/\mu$, and let $j \ge 0$. The cells of $\mu$ and the cells of $T$ with entries at most $j$ form a partition $\kappa$. Indeed, let $(r, s)$ be such a cell. If $(r, s) \in \mu$, the cells left of it and above it are in $\mu$. Otherwise the cells of $T$ left of it and above it have smaller or equal entries, and the other cells there are in $\mu$. We write $T|_{> j}$ for the skew tableau of shape $\lambda/\kappa$ with the entries of $T$. Its reading word is $w(T)|_{> j}$, since both skip the same letters in the same order.

## Slides and Knuth moves

::: proposition prop:jdtq-slide-knuth (Slides keep the Knuth class) {lean="none: Mathlib has no Knuth relations"}
Let $T'$ be the result of a forward slide on a skew tableau $T$. Then $w(T') \equiv w(T)$. The same holds for a reverse slide.
:::

::: proof
Follow the fillings of the slide. At the start the empty cell is the inner corner $c$, and $w$ of the filling is $w(T)$. At the end the empty cell leaves, and $w$ of the filling is $w(T')$. So it suffices to show that each move keeps $w$ of the filling in its Knuth class.

A horizontal move takes an entry to the left neighbor cell in the same row. The order of the entries in the row does not change, so $w$ does not change.

Consider a vertical move. Let the empty cell be $h = (i, j)$ before the move, so the entry $x$ of $(i + 1, j)$ moves up. Only the rows $i$ and $i + 1$ change, and they are adjacent in $w$. Knuth equivalence is a congruence (@sec:jdtq-plactic), so it suffices to compare the words of these two rows. Let row $i + 1$ end in column $j + r$. The filled cells of row $i$ hold $u_1, \dots, u_p$ in the columns $j - p, \dots, j - 1$ and $v_1, \dots, v_r$ in the columns $j + 1, \dots, j + r$. Then comes the rest $v'$ of the row. Write row $i + 1$ as $y'$, then $y_1, \dots, y_p$ in the columns $j - p, \dots, j - 1$, then $x$ in column $j$, then $z_1, \dots, z_r$. Here $y'$ is the part of row $i + 1$ below cells of the inner shape. The cells $(i + 1, j - k)$ below $u$ are in $\lambda$, since $(i + 1, j)$ is. They are not in the inner shape, since the cells above them are filled. So the pieces fit as stated. We write $u = u_1 \cdots u_p$, and in the same way $v$, $y$ and $z$. Then the move changes the word of the two rows from

$$ y'\,y\,x\,z\;u\,v\,v' \qquad \text{to} \qquad y'\,y\,z\;u\,x\,v\,v' . $$

The filling is ordered before the move. This gives $u_k < y_k$ and $v_k < z_k$ in the columns, $y_p \le x \le z_1$ in row $i + 1$, and $u_p \le v_1$ in row $i$. Also $x \le v_1$ if $r \ge 1$, since $x$ moves and not $v_1$.

We compute $P(y\,x\,z\,u\,v)$. The word $y\,x\,z$ is weakly increasing, so it gives one row. The letter $u_1$ bumps $y_1$, since $u_1 < y_1$. Then $u_2 \ge u_1$ bumps $y_2$, and so on, until $u_p$ bumps $y_p$. The bumped letters form the second row $y_1 \cdots y_p$. Now the first row is $u\,x\,z$. The letter $v_1$ is at least $u_p$ and $x$, and it is less than $z_1$. So it bumps $z_1$, which goes to the end of the second row, since $z_1 \ge y_p$. In the same way $v_k$ bumps $z_k$ for $k = 2, \dots, r$. So

$$ P(y\,x\,z\,u\,v) = u\,x\,v \mid y\,z , $$

the tableau with the first row $u\,x\,v$ and the second row $y\,z$. Its reading word is $y\,z\,u\,x\,v$. By part 2 of @prop:rskc-knuth-word, $y\,x\,z\,u\,v \equiv y\,z\,u\,x\,v$. Put $y'$ in front and $v'$ at the end. This gives the equivalence of the two words of the rows.

A reverse slide is undone by a forward slide (@prop:jdtq-slide). So it also keeps the Knuth class.
:::

@fig:jdtq-word shows the pieces of the proof for one vertical move.

::: figure fig:jdtq-word {fig=d6-jdtq-word width=0.97}
A vertical move in the rows $i$ and $i + 1$. Left, before the move: row $i$ holds $u = 1\,2$, the empty cell, $v = 4\,5$ and $v' = 6$. Row $i + 1$ holds $y' = 1$, $y = 2\,3$, $x = 3$ and $z = 5\,6$. The entry $x$ moves up. Right, after the move. The word of the two rows changes from $1\,2\,3\,3\,5\,6\,1\,2\,4\,5\,6$ to $1\,2\,3\,5\,6\,1\,2\,3\,4\,5\,6$. Both are Knuth equivalent, since $P(2\,3\,3\,5\,6\,1\,2\,4\,5) = 1\,2\,3\,4\,5 \mid 2\,3\,5\,6$ has the reading word $2\,3\,5\,6\,1\,2\,3\,4\,5$.
:::

In the example of @sec:jdtq-opening the pieces are small. The slide of $\cdot\,\cdot\,1\,3 \mid \cdot\,2\,2 \mid 1\,4$ into $(2, 1)$ first moves $1$ up and then $4$ left. The vertical move has $p = 0$, $x = 1$, $z = 4$, $v = 2$ and $v' = 2$. It changes the reading word from $1\,4\,2\,2\,1\,3$ to $4\,1\,2\,2\,1\,3$. The move $1\,4\,2 \to 4\,1\,2$ is a Knuth move with $x = 1$, $y = 2$ and $z = 4$.

## All orders give the same tableau

::: theorem thm:jdtq-rectification (Rectification) {lean="none: Mathlib has no slides on skew tableaux"}
Let $T$ be a skew tableau of shape $\lambda/\mu$.

1. Do forward slides into inner corners, in any order, until the inner shape is empty. This takes exactly $\lvert \mu \rvert$ slides, and the result is the tableau $P(w(T))$.
2. Let $U = P(w(T))$, and let $j \ge 0$. Then $T|_{> j}$ and $U|_{> j}$ give the same tableau in part 1.
:::

The plan of the proof has four steps:

1. Each slide removes one cell from the inner shape, and a nonempty inner shape has a corner.
2. Each slide keeps the Knuth class of the reading word, by @prop:jdtq-slide-knuth.
3. So the final tableau $U$ has $w(U) \equiv w(T)$.
4. The class of $w(T)$ holds only one reading word of a tableau, so $U$ is determined.

::: proof
Part 1. Each slide removes one cell from the inner shape. A nonempty partition has a corner, for example the last cell of its last row. So we can slide until the inner shape is empty, and this takes $\lvert \mu \rvert$ slides. The result $U$ is a tableau by @prop:jdtq-slide. By @prop:jdtq-slide-knuth, $w(U) \equiv w(T)$. By @thm:jdtq-plactic-classes and part 3 of @prop:rskc-knuth-word, $U = P(w(U)) = P(w(T))$.

Part 2. By part 1, the two tableaux are $P(w(T|_{> j}))$ and $P(w(U|_{> j}))$. Now $w(T|_{> j}) = w(T)|_{> j}$ and $w(U|_{> j}) = w(U)|_{> j}$. Since $w(U) \equiv w(T)$, @lem:jdtq-restriction with the interval $\{j + 1, j + 2, \dots\}$ gives $w(U)|_{> j} \equiv w(T)|_{> j}$. So the two tableaux are equal by @thm:jdtq-plactic-classes.
:::

The tableau $P(w(T))$ of part 1 is the **rectification** of $T$. We write it $\operatorname{Rect}(T)$. So $\operatorname{Rect}(T)$ is the tableau that every order of slides reaches, and part 2 says $\operatorname{Rect}(T|_{> j}) = \operatorname{Rect}(\operatorname{Rect}(T)|_{> j})$. If $T$ is a tableau, then $\operatorname{Rect}(T) = T$, with no slides. By @thm:rskc-greene, the shape of $\operatorname{Rect}(T)$ is determined by the increasing subsequences of $w(T)$.

The proof is short because the hard work is in @thm:jdtq-plactic-classes. It never compares two orders of slides directly. Instead it shows that each order ends in the Knuth class of $w(T)$, and that the class contains only one tableau. The theorem is due to Schützenberger [@schutzenberger1977]. Fulton also proves it with Knuth equivalence and Greene's theorem [@fulton1997, Chapters 2 and 3].

Reverse slides also keep the Knuth class. So if a skew tableau $S$ comes from a tableau $U$ by reverse slides, then $\operatorname{Rect}(S) = U$ (@exr:jdtq-reverse-knuth).

Our test program checked @prop:jdtq-slide-knuth at each move of the slides into each inner corner. It took each skew shape with $\lvert \lambda \rvert \le 9$ and at most $6$ cells, with all standard fillings and all semistandard fillings with entries at most $3$. It computed $P$ of the reading word at all $97{,}465$ positions of the empty cell. It also did all orders of slides on all skew tableaux of this kind with $\lvert \lambda \rvert \le 10$. These are $50{,}694$ skew tableaux and $329{,}765$ orders, and each order ended in $P(w(T))$.

::: check chk:jdtq-rectification
1. Rectify $\cdot\,1\,3 \mid 2$ and $\cdot\,2 \mid 1\,3$, and compare the results with $P$ of their reading words.
2. For $T = \cdot\,\cdot\,1\,3 \mid \cdot\,2\,2 \mid 1\,4$, find $T|_{> 1}$ and its rectification.
3. Show that a skew tableau with one row rectifies to the row of its entries.
:::
