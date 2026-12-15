---
title: Weights and potentials
---

A monovariant can also prove that a state cannot be reached. If $f$ never rises, and $f$ is smaller at the start than at the target, no sequence of moves gets there. This is the test of @prop:ivt-unreachable with an inequality in place of an equality. Its most famous use is a puzzle that J. H. Conway found in 1961.

## Conway's soldiers

Draw a horizontal line across an infinite board of squares. Soldiers stand on some squares below the line, at most one on each square, and finitely many in all. A soldier moves as in peg solitaire: it jumps over a soldier on a square next to it, to the left, right, up or down, and lands on the empty square beyond. The soldier that it jumped over leaves the board. The goal is to bring a soldier as far above the line as possible.

Call the first row above the line row 1, the next row 2, and so on. Two soldiers reach row 1: one stands below the other, and the lower one jumps up over it. Four soldiers reach row 2, eight reach row 3, and twenty reach row 4 [@berlekamp2004, Chapter 23]. These counts are the least possible. No army, however large, reaches row 5.

::: proposition prop:mono-conway (Conway's soldiers)
No finite set of soldiers below the line can bring a soldier to row 5.
:::

The plan is to give each square a weight, so that the total weight of the squares with a soldier never rises, and then to show that the army starts with too little weight.

## The weight of a square

Fix a target square $T$ in row 5. For a square $Q$, let $d(Q)$ be the number of steps from $Q$ to $T$, moving one square left, right, up or down at each step. So $d(Q)$ is the horizontal distance plus the vertical distance. Choose a number $x$ with $0 < x < 1$, and give the square $Q$ the weight $x^{d(Q)}$. The target has weight $x^0 = 1$, and squares far from $T$ have small weights. @fig:mono-conway shows the distances near $T$.

::: figure fig:mono-conway {fig=d11-mono-conway}
Conway's soldiers. The soldiers fill the shaded squares below the thick line, and the target $T$ is in row 5. Each square shows its distance $d$ to $T$, and its weight is $x^d$ with $x = (\sqrt5 - 1)/2$. The squares right below the line have $d \ge 5$.
:::

Let $W$ be the total weight of the squares that hold a soldier. A jump moves a soldier two squares in a straight line and removes the soldier in between. Along a line, the distance to $T$ changes by 1 at each square, so a jump has one of three forms, by the distances of the three squares involved.

- Towards $T$: the jumper is at distance $d$, the soldier it jumps over at $d - 1$, and it lands at $d - 2$. The weight $x^d + x^{d-1}$ leaves and $x^{d-2}$ arrives.
- Away from $T$: the distances are $d$, $d + 1$ and $d + 2$. The weight $x^d + x^{d+1}$ leaves and $x^{d+2}$ arrives.
- Across the column or the row of $T$: the distances are $d$, $d - 1$ and $d$. The weight $x^d + x^{d-1}$ leaves and $x^d$ arrives, so $W$ falls by $x^{d-1}$.

We want $W$ never to rise. A jump towards $T$ is the dangerous one, since it brings a soldier closer. Choose $x$ so that it keeps $W$ fixed: $x^{d-2} = x^d + x^{d-1}$, that is,
$$ x^2 + x = 1 . $$
The positive root is $x = (\sqrt5 - 1)/2 \approx 0.618$. This is $1/\varphi = \varphi - 1$, where $\varphi = (1 + \sqrt5)/2$ is the [[golden-ratio|golden ratio]] of D1. With this $x$, a jump away from $T$ changes $W$ by $x^{d+2} - x^d - x^{d+1} = x^{d+2} - x^{d-1} < 0$, since $x^d + x^{d+1} = x^{d-1}(x + x^2) = x^{d-1}$. So no jump raises $W$, and $W$ is a monovariant.

## The weight of the half plane

If a soldier reaches $T$, then $W \ge 1$ at that moment, since the square $T$ has weight 1. So $W \ge 1$ at the start. We now show that $W < 1$ at the start, for every finite army.

Add up the weights of all squares below the line. Take the column of $T$ as column 0. In the top row below the line, the square in column 0 has distance 5, and the square in column $c$ has distance $5 + \lvert c \rvert$. The row has weight
$$ x^5 \left(1 + 2x + 2x^2 + 2x^3 + \cdots\right) = x^5 \left(1 + \frac{2x}{1 - x}\right) = x^5 \cdot \frac{1 + x}{1 - x} , $$
by the sum of a geometric series. Each row further down adds 1 to every distance, so it has $x$ times the weight of the row above. The whole half plane below the line has weight
$$ x^5 \cdot \frac{1 + x}{1 - x} \cdot \left(1 + x + x^2 + \cdots\right) = \frac{x^5 (1 + x)}{(1 - x)^2} . $$
Now use $x^2 + x = 1$ twice: $1 - x = x^2$, and $x(1 + x) = 1$, so $1 + x = 1/x$. The weight of the half plane is
$$ \frac{x^5 \cdot x^{-1}}{x^4} = 1 . $$

::: proof
(Of @prop:mono-conway.) A finite army fills only finitely many squares of the half plane, and the empty squares have positive weight. So its weight $W_0$ is less than 1, the weight of the whole half plane. A jump never raises $W$, so $W \le W_0 < 1$ at every moment. A soldier on $T$ would give $W \ge 1$. So no soldier ever reaches $T$. Every square of row 5 can be the target, so no soldier reaches row 5.
:::

The argument stops at row 5 for a reason. For a target in row 4, the half plane has weight $1/x > 1$, and the proof breaks down, as it must, since twenty soldiers do reach row 4. Even an infinite army that fills the whole half plane has weight exactly 1, and it still cannot reach row 5 in finitely many jumps. When a soldier stands on $T$, the soldiers that remain on the board carry a positive weight too, so $W$ would be more than 1.

## Weights and potentials

The weight $W$ is a sum over the soldiers of a value that depends only on the square. Such a monovariant is often called a potential, by analogy with the potential energy of physics. The pattern is common in problems about tokens on a board. Give each square a weight, write down the change of the total for each kind of move, and choose the weights so that no move raises the total. The best weights make the most dangerous move keep the total fixed. Here that move was the jump towards the target, and the choice gave the golden ratio.

::: check chk:mono-weights
1. Show that two soldiers reach row 1, and that four soldiers reach row 2. Draw the soldiers and the jumps.
2. Compute the weight of the half plane when the target is in row 1. Is the proof of @prop:mono-conway able to rule out row 1?
3. A soldier jumps along the row of $T$, from distance 2 over distance 1 to distance 0. Check the change of $W$ with $x^2 + x = 1$.
:::
