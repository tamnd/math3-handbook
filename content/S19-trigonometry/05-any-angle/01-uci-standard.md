---
title: "Angles that turn"
---

The minute hand of a clock turns through $360^\circ$ in one hour, and through $720^\circ$ in two hours. A screw that you turn back by a quarter turn moves through $90^\circ$ in the other direction. In these examples an angle is an amount of turning, with a direction. An angle of a triangle is never larger than $180^\circ$, but an amount of turning can be any number of degrees. In this section we put such angles on a coordinate plane.

## Standard position

We measure every angle from one fixed ray, the positive $x$-axis. A ray from the origin that turns about the origin starts on this ray and stops on another ray.

::: definition def:uci-standard (Angle in standard position)
An angle is in **standard position** when its vertex is the origin $O$ and it starts at the positive $x$-axis. The positive $x$-axis is its initial side. The ray where the turn stops is its terminal side. A positive angle turns counterclockwise, and a negative angle turns clockwise.
:::

The sign rule is the one of S12, where a turn through a positive angle is counterclockwise (@def:mov-turn). @fig:uci-standard shows three angles in standard position. The angle $120^\circ$ turns counterclockwise past the positive $y$-axis and stops in the second quadrant. The angle $-45^\circ$ turns clockwise and stops in the fourth quadrant. The angle $405^\circ$ makes a full turn and then $45^\circ$ more.

::: figure fig:uci-standard {fig=s19-uci-standard width=1}
Three angles in standard position: (a) $120^\circ$, (b) $-45^\circ$, (c) $405^\circ = 360^\circ + 45^\circ$. The initial side is the positive $x$-axis, and the arrow shows the turn to the terminal side.
:::

An angle in standard position "lies in" a quadrant when its terminal side lies in that quadrant. So $120^\circ$ lies in the second quadrant, and $-45^\circ$ lies in the fourth. When the terminal side lies on an axis, as for $0^\circ$, $90^\circ$, $180^\circ$ and $270^\circ$, the angle lies in no quadrant. We call these angles quadrantal angles.

## Angles with the same terminal side

The angles $45^\circ$ and $405^\circ$ stop on the same ray. So do $-45^\circ$ and $315^\circ$: a clockwise turn through $45^\circ$ ends where a counterclockwise turn through $315^\circ$ ends, because $45 + 315 = 360$.

::: definition def:uci-coterminal (Coterminal angles)
Two angles in standard position are **coterminal angles** when they have the same terminal side.
:::

::: proposition prop:uci-coterminal (Coterminal angles differ by whole turns)
The angles $\alpha$ and $\beta$ are coterminal exactly when $\beta = \alpha + k \cdot 360^\circ$ for an integer $k$.
:::

::: proof
A full turn, through $360^\circ$ or $-360^\circ$, brings each ray back to itself. So if $\beta = \alpha + k \cdot 360^\circ$, the angle $\beta$ is the angle $\alpha$ followed by $|k|$ full turns, and it stops on the same ray.

Conversely, let $\alpha$ and $\beta$ be coterminal, and let $\gamma = \beta - \alpha$. A turn through $\alpha$ followed by a turn through $\gamma$ is a turn through $\beta$. So the turn through $\gamma$ takes the terminal side of $\alpha$ to itself. Divide $\gamma$ by 360 with a remainder: $\gamma = k \cdot 360^\circ + \rho$ with an integer $k$ and $0 \le \rho < 360^\circ$. The full turns do not move the ray, so the turn through $\rho$ also takes the ray to itself. A turn through an angle strictly between $0^\circ$ and $360^\circ$ moves every ray from the origin to another ray. So $\rho = 0$, and $\beta = \alpha + k \cdot 360^\circ$.
:::

Each angle has exactly one coterminal angle in the interval $0^\circ \le \theta < 360^\circ$. To find it, add or subtract $360^\circ$ until the result lies in this interval.

::: example ex:uci-coterminal (Finding coterminal angles)
(a) $1000^\circ = 2 \cdot 360^\circ + 280^\circ$, so $1000^\circ$ is coterminal with $280^\circ$, and it lies in the fourth quadrant.

(b) $-200^\circ + 360^\circ = 160^\circ$, so $-200^\circ$ lies in the second quadrant.

(c) The angles coterminal with $60^\circ$ are $\ldots, -660^\circ, -300^\circ, 60^\circ, 420^\circ, 780^\circ, \ldots$. Only $60^\circ$ lies between $0^\circ$ and $360^\circ$.
:::

::: pitfall pit:uci-negative-quadrant (A negative angle in the wrong quadrant)
The angle $-120^\circ$ does not lie in the second quadrant. It turns clockwise from the positive $x$-axis, past the negative $y$-axis, and stops in the third quadrant. Its coterminal angle between $0^\circ$ and $360^\circ$ is $-120^\circ + 360^\circ = 240^\circ$, which confirms it. Draw the turn before you name the quadrant.
:::

## Turning and counting

An angle in standard position records more than its terminal side. The wheel of @fig:uci-opening turns through $30^\circ$ or through $390^\circ$, and the seat stops at the same place. But in the second case it went around once more. For the position of the seat only the terminal side counts. So everything in this chapter that depends on a point of the terminal side, as the sine and the cosine will, takes the same value at coterminal angles.

::: example ex:uci-clock (The minute hand)
At 3:00 the minute hand of a clock points to 12. We put the centre of the clock at the origin and the 3 on the positive $x$-axis, so the hand starts at the angle $90^\circ$. In one minute it turns $6^\circ$ clockwise, that is, through $-6^\circ$. At 3:25 it has turned through $-150^\circ$, and it stands at $90^\circ - 150^\circ = -60^\circ$. This angle lies in the fourth quadrant, and the hand points to 5. At 5:25 it has turned two more full turns, through $-870^\circ$ in all, and it points to 5 again.
:::

::: check chk:uci-standard
1. In which quadrant does each angle lie: $200^\circ$, $-30^\circ$, $480^\circ$, $-400^\circ$?
2. Find the angle between $0^\circ$ and $360^\circ$ that is coterminal with $-1000^\circ$.
3. Are $-75^\circ$ and $645^\circ$ coterminal? Give a reason.
:::
