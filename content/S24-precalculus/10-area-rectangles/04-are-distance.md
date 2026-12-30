---
title: "Distance from velocity"
---

A car's speedometer shows the speed at each moment, and the trip counter adds up the distance. How does the counter know the distance from the speeds? In S9, an object that moves at a constant speed $v$ for a time $t$ covers the distance $vt$. In a graph of the speed against the time, $vt$ is the area of a rectangle of height $v$ and width $t$. This section shows that the same holds when the speed changes: the distance is the area under the graph of the speed.

## Constant pieces

A real speed does not jump. It changes all the time. But over a short interval of time it changes little, and then it is nearly constant. If the speed is at least $m$ and at most $M$ during a time $\Delta t$, then the distance covered lies between $m\,\Delta t$ and $M\,\Delta t$. This is the one fact about motion that we use.

::: example ex:are-car (A car speeds up)
A car starts from rest, and a passenger reads the speedometer every 10 seconds:

| $t$ (s) | 0 | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $v$ (m/s) | 0 | 8 | 14 | 19 | 23 | 26 | 28 |

The speed increases all the time, so during each interval of 10 seconds it lies between the readings at the two ends. The distance in the first minute therefore lies between the left and the right sums:
$$ L_6 = 10(0 + 8 + 14 + 19 + 23 + 26) = 900, \qquad R_6 = 10(8 + 14 + 19 + 23 + 26 + 28) = 1180. $$
The trapezoid sum $T_6 = \frac{900 + 1180}{2} = 1040$ is a better estimate: the car covered about one kilometre. The gap $R_6 - L_6 = 10 \cdot 28 = 280$ is the one column of @fig:are-slivers. To narrow it, the passenger must read the speedometer more often.
:::

The argument of the example is the proof of @prop:are-between with words about motion instead of words about area. It gives the general rule.

::: proposition prop:are-distance (Distance is the area under the speed)
Let an object move along a line with a speed $v(t) \ge 0$ that increases or decreases on the time interval $[a, b]$. Then the distance it covers from time $a$ to time $b$ lies between the left and right sums of $v$ for every $n$. So the distance equals the area under the graph of $v$ from $a$ to $b$.
:::

::: proof
Let $v$ increase, and cut $[a, b]$ into $n$ intervals of length $\Delta t$. During the $k$-th interval the speed lies between $v(t_{k-1})$ and $v(t_k)$, so the distance covered then lies between $v(t_{k-1})\,\Delta t$ and $v(t_k)\,\Delta t$. Adding over the $n$ intervals, the distance $D$ satisfies $L_n \le D \le R_n$. The area $A$ under $v$ satisfies the same inequalities by @prop:are-between. So $|D - A| \le R_n - L_n = \frac{(v(b) - v(a))(b - a)}{n}$ for every $n$. The right side tends to 0, so $|D - A|$ is less than every positive number, and $D = A$. For a decreasing speed, exchange $L_n$ and $R_n$.
:::

::: example ex:are-galileo (A falling stone)
A stone dropped from rest falls with the speed $v(t) = 9.8\,t$ metres per second after $t$ seconds, if we ignore the air. The graph of $v$ is a straight line through the origin, and the region under it from 0 to $t$ is a triangle with base $t$ and height $9.8\,t$. So in $t$ seconds the stone falls
$$ \frac12 \cdot t \cdot 9.8\,t = 4.9\,t^2 \ \text{metres}. $$
In 1, 2 and 3 seconds it falls 4.9, 19.6 and 44.1 metres. The distances grow like the squares of the times, as Galileo found by rolling balls down a slope.
:::

## Velocity and signed area

A speed is never negative. But an object on a line can move forwards or backwards, and the *velocity* records this with a sign: positive when the object moves forwards, negative when it moves backwards. A thrown ball has a positive velocity on the way up and a negative velocity on the way down. The change in position is the distance forwards minus the distance backwards.

The left and right sums do this subtraction on their own. If $v(t_k) < 0$, the term $v(t_k)\,\Delta t$ is negative, and it counts the motion backwards with a minus sign. The rectangles of such terms hang below the axis. This leads to the following definition.

::: definition def:are-signed (Signed area)
Let $f$ be a function on $[a, b]$ whose graph lies partly above and partly below the $x$-axis. The **signed area** between the graph of $f$ and the $x$-axis from $a$ to $b$ is the area of the parts above the axis minus the area of the parts below it.
:::

For $f \ge 0$ the signed area is the area under $f$. For $f \le 0$ it is minus the area between the graph and the axis. The left, right, midpoint and trapezoid sums, with negative terms where $f$ is negative, tend to the signed area. The proofs of the earlier sections apply to each piece on which $f$ keeps its sign.

@fig:are-velocity shows a velocity that changes sign.

::: figure fig:are-velocity {fig=s24-are-velocity width=0.48}
The velocity $v(t) = 6 - 2t$ in metres per second for $0 \le t \le 5$. The triangle above the axis has area 9: the object moves 9 m forwards. The triangle below has area 4 and counts as $-4$: it moves 4 m back. The signed area is 5.
:::

::: example ex:are-back-and-forth (Forwards and back)
An object moves with the velocity $v(t) = 6 - 2t$ for $0 \le t \le 5$. The velocity is positive until $t = 3$ and negative after it. From $t = 0$ to $3$, the object moves forwards by the area of the upper triangle, $\frac12 \cdot 3 \cdot 6 = 9$ metres. From $t = 3$ to $5$, it moves back by the area of the lower triangle, $\frac12 \cdot 2 \cdot 4 = 4$ metres. So:

1. its position changes by the signed area $9 - 4 = 5$ metres, and it ends 5 metres ahead of its start;
2. the distance it travels, as a trip counter would count it, is the total area $9 + 4 = 13$ metres.

The sums agree. With $n = 5$ strips of 1 second, $L_5 = 6 + 4 + 2 + 0 - 2 = 10$ and $R_5 = 4 + 2 + 0 - 2 - 4 = 0$. The trapezoid sum is $T_5 = 5$, exact by @prop:are-lines.
:::

::: proposition prop:are-net (Change in position and distance travelled)
For an object that moves along a line with the velocity $v(t)$ from time $a$ to time $b$:

1. the change in position is the signed area between the graph of $v$ and the $t$-axis;
2. the distance travelled is the area between the graph of $v$ and the axis, all counted as positive, which is the area under the speed $|v(t)|$.
:::

The proposition follows from @prop:are-distance, applied to each interval on which the object moves only forwards or only backwards.

::: pitfall pit:are-net-total (Signed area is not total distance)
A runner who runs 200 metres along a straight track and then 200 metres back to the start has changed her position by 0 and has run 400 metres. The signed area under her velocity is 0, and the area under her speed is 400. Before computing an area, ask which one the question wants. In a sum, look for terms with a minus sign: they cancel some of the positive terms in the signed area, and they add to the total.
:::

## Other rates

The same reasoning works whenever a quantity grows at a known rate. If water flows into a tank at $r(t)$ litres per minute, then the volume that flows in from time $a$ to time $b$ is the area under the graph of $r$. If a house uses electric power $P(t)$ in kilowatts, then the energy it uses, in kilowatt-hours, is the area under the graph of $P$ against the time in hours.

::: check chk:are-distance
1. A car drives at 20 m/s for 30 s and then at 25 m/s for 40 s. How far does it go? Draw the graph of its speed.
2. The speed of a bicycle increases, with readings $v = 2, 3, 5, 6$ m/s at $t = 0, 5, 10, 15$ s. Give a lower and an upper bound for the distance from $t = 0$ to $t = 15$.
3. An object moves with the velocity $v(t) = t - 2$ for $0 \le t \le 6$. Find the change in its position and the distance it travels.
4. A ball is thrown up with the velocity $v(t) = 20 - 10t$ m/s. How high does it rise, and where is it at $t = 4$?
:::
