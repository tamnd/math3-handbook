---
title: Adding arrows
---

Walk 300 m east and then 400 m north. You end 500 m from where you started, in a direction between east and north. The two walks together make a third move, and by fact 3 of @sec:moves-and-arrows this move is again a translation. This is how vectors add.

::: definition def:vector-sum (Sum of two vectors)
Let $\mathbf{u}$ and $\mathbf{v}$ be vectors. The sum $\mathbf{u} + \mathbf{v}$ is the translation "first $\mathbf{u}$, then $\mathbf{v}$": it moves each point $P$ to the point to which $\mathbf{v}$ moves the image of $P$ under $\mathbf{u}$.
:::

::: lean def:vector-sum
:::

The definition speaks about moves. The next theorem says what it means for arrows, and it is the rule that you use in every computation.

::: theorem thm:triangle-rule (Triangle rule)
Let $A$, $B$ and $C$ be points. Then
$$ \overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}. $$ {#eq:triangle-rule}
:::

::: proof
The vector $\overrightarrow{AB}$ moves $A$ to $B$, and $\overrightarrow{BC}$ moves $B$ to $C$. So the sum, first $\overrightarrow{AB}$ and then $\overrightarrow{BC}$, moves $A$ to $C$. The sum is a translation, and the only translation that moves $A$ to $C$ is $\overrightarrow{AC}$.
:::

We call @eq:triangle-rule the **triangle rule**. To remember it, read the letters: the inner letters $B$ and $B$ meet and drop out. To draw $\mathbf{u} + \mathbf{v}$, draw an arrow of $\mathbf{u}$, then draw $\mathbf{v}$ from the end of that arrow. The sum goes from the start of the first arrow to the end of the second (@fig:head-to-tail). This is often called adding [head to tail]{.idx}.

::: figure fig:head-to-tail {fig=s23-head-to-tail width=0.95}
The triangle rule in three steps. (a) Two vectors $\mathbf{u}$ and $\mathbf{v}$, drawn anywhere. (b) Draw $\mathbf{v}$ from the end $A$ of an arrow $\overrightarrow{OA}$ of $\mathbf{u}$. (c) The sum $\mathbf{u} + \mathbf{v}$ goes from $O$ to $B$.
:::

::: lean thm:triangle-rule
:::

The box above shows the triangle rule as the proof assistant Lean states it, in the library of this book that a computer has checked. You do not need it to read on; if you want to try, Section 1.6 of F1 Proofs explains the parts of such a statement.

## The parallelogram rule

Often both vectors start at the same point: two forces pull on one ring, or two moves start from one place. Then a parallelogram gives the sum.

::: proposition prop:parallelogram-rule (Parallelogram rule)
Let $O$, $A$ and $B$ be points that do not lie on one line, and let $C$ be the point for which $OACB$ is a parallelogram. Then
$$ \overrightarrow{OA} + \overrightarrow{OB} = \overrightarrow{OC}. $$
:::

::: proof
The diagonals of the parallelogram $OACB$ are $OC$ and $AB$, and they have the same midpoint. By @prop:equal-arrows-midpoint, applied to the points $O$, $B$, $A$, $C$, this says $\overrightarrow{OB} = \overrightarrow{AC}$. So, by the triangle rule,
$$ \overrightarrow{OA} + \overrightarrow{OB} = \overrightarrow{OA} + \overrightarrow{AC} = \overrightarrow{OC}. $$
:::

::: lean prop:parallelogram-rule
:::

This is the **parallelogram rule**: the sum of two arrows from $O$ is the diagonal from $O$ of the parallelogram that they span (@fig:parallelogram). The figure shows a second fact. Going around the parallelogram the other way, first $\mathbf{v}$ from $O$ to $B$ and then $\mathbf{u}$ from $B$ to $C$, you also arrive at $C$. So $\mathbf{u} + \mathbf{v} = \mathbf{v} + \mathbf{u}$: the order of two moves does not change where you end.

::: figure fig:parallelogram {fig=s23-parallelogram width=0.6}
The parallelogram rule. Both paths, $\mathbf{u}$ then $\mathbf{v}$ and $\mathbf{v}$ then $\mathbf{u}$, lead from $O$ to $C$, so $\mathbf{u} + \mathbf{v} = \mathbf{v} + \mathbf{u}$ is the diagonal $\overrightarrow{OC}$.
:::

::: example ex:boat-speed
In the opening of the chapter, let $\mathbf{b}$ be the move of the boat in one hour in still water, 4 km across, and let $\mathbf{c}$ be the move of the water, 3 km downstream. The two arrows from $P$ are at a right angle, so the parallelogram is a rectangle with sides 4 and 3. Its diagonal $\mathbf{b} + \mathbf{c}$ has length $\sqrt{4^2 + 3^2} = 5$. The boat moves 5 km in each hour, at 5 km/h, along the diagonal.
:::

## Rules of addition

Numbers obey rules such as $a + b = b + a$. Vectors obey the same rules, and that is why you can compute with them as with numbers.

::: theorem thm:addition-rules (Rules of addition)
Let $\mathbf{u}$, $\mathbf{v}$ and $\mathbf{w}$ be vectors. Then

(a) $\mathbf{u} + \mathbf{v} = \mathbf{v} + \mathbf{u}$;

(b) $(\mathbf{u} + \mathbf{v}) + \mathbf{w} = \mathbf{u} + (\mathbf{v} + \mathbf{w})$;

(c) $\mathbf{u} + \mathbf{0} = \mathbf{u}$.
:::

::: proof
(a) Draw $\mathbf{u}$ and $\mathbf{v}$ from one point $O$, as $\overrightarrow{OA}$ and $\overrightarrow{OB}$. If $O$, $A$ and $B$ do not lie on one line, let $OACB$ be the parallelogram. As in the proof of @prop:parallelogram-rule, $\overrightarrow{AC} = \mathbf{v}$ and $\overrightarrow{BC} = \mathbf{u}$, so by the triangle rule $\mathbf{u} + \mathbf{v} = \overrightarrow{OA} + \overrightarrow{AC} = \overrightarrow{OC}$ and $\mathbf{v} + \mathbf{u} = \overrightarrow{OB} + \overrightarrow{BC} = \overrightarrow{OC}$. If $O$, $A$ and $B$ lie on one line, put a number line on it with $O$ at $0$, $A$ at $a$ and $B$ at $b$. Then $\mathbf{u}$ moves each point $x$ of the line to $x + a$ and $\mathbf{v}$ moves it to $x + b$. In either order, $O$ goes to $a + b$, so both sums are the translation that moves $O$ to the point $a + b$.

(b) Draw $\mathbf{u}$ from a point $P$ to $P_1$, then $\mathbf{v}$ from $P_1$ to $P_2$, then $\mathbf{w}$ from $P_2$ to $Q$ (@fig:three-arrows). By the triangle rule, $(\mathbf{u} + \mathbf{v}) + \mathbf{w} = \overrightarrow{PP_2} + \overrightarrow{P_2Q} = \overrightarrow{PQ}$, and $\mathbf{u} + (\mathbf{v} + \mathbf{w}) = \overrightarrow{PP_1} + \overrightarrow{P_1Q} = \overrightarrow{PQ}$.

(c) First $\mathbf{u}$, then the move that moves nothing: this is $\mathbf{u}$.
:::

::: lean thm:addition-rules
:::

::: figure fig:three-arrows {fig=s23-three-arrows width=0.75}
Three arrows head to tail. (a) Group the first two: the dashed arrow is $\mathbf{u} + \mathbf{v}$. (b) Group the last two: the dashed arrow is $\mathbf{v} + \mathbf{w}$. In both panels the sum goes from $P$ to $Q$.
:::

Because of (b), we can leave out the brackets and write $\mathbf{u} + \mathbf{v} + \mathbf{w}$. Because of (a) and (b) together, a sum of many vectors does not depend on the order of the terms. For a path of arrows, the triangle rule extends: $\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD} = \overrightarrow{AD}$, and so on for any number of steps.

## Opposite vectors and differences

Walk from $A$ to $B$ and back again, and you have not moved. The move back has a name.

::: definition def:opposite-vector (Opposite vector)
Let $\mathbf{v} = \overrightarrow{AB}$ be a vector. The **opposite vector** of $\mathbf{v}$ is $-\mathbf{v} = \overrightarrow{BA}$. For two vectors $\mathbf{u}$ and $\mathbf{v}$, the [difference]{.idx sub="of two vectors"} is $\mathbf{u} - \mathbf{v} = \mathbf{u} + (-\mathbf{v})$.
:::

::: lean def:opposite-vector
:::

The opposite vector does not depend on the arrow that you pick. If $\overrightarrow{AB} = \overrightarrow{CD}$, then $AD$ and $BC$ have the same midpoint by @prop:equal-arrows-midpoint, and the same proposition, read for the points $B$, $A$, $D$, $C$, gives $\overrightarrow{BA} = \overrightarrow{DC}$. By the triangle rule, $\mathbf{v} + (-\mathbf{v}) = \overrightarrow{AB} + \overrightarrow{BA} = \overrightarrow{AA} = \mathbf{0}$.

The difference has a picture of its own when both vectors start at one point.

::: proposition prop:difference-from-one-point (Difference of two arrows from one point)
Let $O$, $A$ and $B$ be points. Then
$$ \overrightarrow{OA} - \overrightarrow{OB} = \overrightarrow{BA}. $$ {#eq:difference}
:::

::: proof
By the triangle rule and the rules of addition, $\overrightarrow{BA} = \overrightarrow{BO} + \overrightarrow{OA} = \overrightarrow{OA} + \overrightarrow{BO} = \overrightarrow{OA} + (-\overrightarrow{OB}) = \overrightarrow{OA} - \overrightarrow{OB}$.
:::

::: lean prop:difference-from-one-point
:::

So $\mathbf{u} - \mathbf{v}$ goes from the end of $\mathbf{v}$ to the end of $\mathbf{u}$, when both start at $O$ (@fig:difference). Read it as: $\mathbf{u} - \mathbf{v}$ is the move that you still need after $\mathbf{v}$ to reach the end of $\mathbf{u}$, since $\mathbf{v} + (\mathbf{u} - \mathbf{v}) = \mathbf{u}$.

::: figure fig:difference {fig=s23-difference width=0.5}
With $\mathbf{u}$ and $\mathbf{v}$ drawn from $O$, the difference $\mathbf{u} - \mathbf{v}$ goes from the end $B$ of $\mathbf{v}$ to the end $A$ of $\mathbf{u}$.
:::

::: example ex:closed-path
Let $A$, $B$, $C$ and $D$ be any four points. Then
$$ \overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD} + \overrightarrow{DA} = \overrightarrow{AA} = \mathbf{0}. $$
A path that returns to its start adds up to the zero vector. Here is a second computation, step by step. To simplify $\overrightarrow{AB} - \overrightarrow{CB} + \overrightarrow{CD}$, first replace $-\overrightarrow{CB}$ by $\overrightarrow{BC}$. Then the sum is $\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD} = \overrightarrow{AD}$.
:::

::: pitfall pit:sum-of-lengths (Lengths do not add)
The length of $\mathbf{u} + \mathbf{v}$ is not, in general, the sum of the lengths. In @ex:boat-speed the lengths are 4 and 3, and the sum has length 5, not 7. The three arrows of the triangle rule form a triangle, and a side of a triangle is shorter than the sum of the other two sides. So $\lVert \mathbf{u} + \mathbf{v} \rVert \le \lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert$, with equality only when $\mathbf{u}$ and $\mathbf{v}$ point the same way (or one of them is $\mathbf{0}$).
:::

::: pitfall pit:difference-direction (The direction of a difference)
With $\mathbf{u} = \overrightarrow{OA}$ and $\mathbf{v} = \overrightarrow{OB}$, the difference $\mathbf{u} - \mathbf{v}$ points from $B$ to $A$, toward the end of the first vector. A common slip is to draw it from $A$ to $B$; that arrow is $\mathbf{v} - \mathbf{u}$. Check with @eq:difference: the letters $O$ cancel and $\overrightarrow{BA}$ is left.
:::

::: check chk:adding-arrows
1. Simplify $\overrightarrow{PQ} + \overrightarrow{QR} + \overrightarrow{RP}$.
2. Simplify $\overrightarrow{OB} - \overrightarrow{OA}$.
3. Two forces of 6 N and 8 N pull on a ring at a right angle. How strong is their sum?
4. Can two vectors of lengths 2 and 5 have a sum of length 2?
:::
