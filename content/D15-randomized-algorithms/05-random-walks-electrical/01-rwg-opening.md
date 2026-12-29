---
title: A walk on a small graph
---

Take the cycle $C_4$ with the vertices $0, 1, 2, 3$ in this order around it. A walker starts at the vertex $0$. At each step it flips a fair coin and moves to one of its two neighbours. How many steps does it need, on average, to reach the opposite corner $2$ and to come back to $0$?

Try a few walks with a coin before you read on. The number of steps is random, and it has no upper bound, but its mean is a simple number.

::: example ex:rwg-c4 (The cycle $C_4$ by first steps)
Let $h(x)$ be the mean number of steps from the vertex $x$ to the vertex $2$. Then $h(2) = 0$. From any other vertex the walker makes one step, and then it needs $h$ of the new vertex. So
$$ h(0) = 1 + \tfrac{1}{2}h(1) + \tfrac{1}{2}h(3) , \qquad h(1) = 1 + \tfrac{1}{2}h(0) + \tfrac{1}{2}h(2) , $$
and $h(3) = h(1)$ by symmetry. The first equation gives $h(0) = 1 + h(1)$, and the second gives $h(1) = 1 + \frac{1}{2}(1 + h(1))$. So $h(1) = 3$ and $h(0) = 4$. By symmetry the way back from $2$ to $0$ also takes $4$ steps on average. The mean time to go and come back is $8$.
:::

Now add the chord from $0$ to $2$. The vertices $0$ and $2$ have three neighbours each, and $1$ and $3$ still have two. The same method gives
$$ h(0) = 1 + \tfrac{1}{3}\bigl(h(1) + h(3) + 0\bigr) , \qquad h(1) = 1 + \tfrac{1}{2}h(0) . $$
With $h(3) = h(1)$ we get $h(0) = 1 + \frac{2}{3}(1 + \frac{1}{2}h(0))$, so $h(0) = \frac{5}{2}$ and $h(1) = \frac{9}{4}$. The mean time to go and come back is now $5$. @fig:rwg-c4 shows both graphs with the values of $h$.

There is a second way to get the numbers $8$ and $5$. Make each edge a wire with a resistance of one ohm. Connect a battery to the vertices $0$ and $2$. On $C_4$ the current has two paths of resistance $2$ side by side, so the resistance between $0$ and $2$ is $1$. With the chord there are three paths, of resistances $2$, $2$ and $1$, and the resistance is $1/(\frac{1}{2} + \frac{1}{2} + 1) = \frac{1}{2}$. Now multiply by twice the number of edges: $2 \cdot 4 \cdot 1 = 8$ and $2 \cdot 5 \cdot \frac{1}{2} = 5$. These are the two mean times of the walks. This is not luck. @sec:rwg-commute proves that the mean time to go from $u$ to $v$ and back is always $2m$ times the resistance between $u$ and $v$.

::: check chk:rwg-opening

1. On $C_4$ without the chord, what is the mean time from the vertex $1$ to the vertex $2$? Why is it not $1$?
2. On $C_4$, what is the resistance between the neighbours $0$ and $1$? Use it to guess the mean time to go from $0$ to $1$ and back.
:::
