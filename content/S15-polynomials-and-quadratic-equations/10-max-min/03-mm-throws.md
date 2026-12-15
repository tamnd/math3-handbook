---
title: How high does a ball go?
---

A ball thrown straight up slows down, stops for an instant at the top, and falls back. Near the ground of the Earth, its height after $t$ seconds is close to
$$ h(t) = h_0 + vt - 5t^2 \ \text{metres}. $$
Here $h_0$ is the height where the ball leaves the hand, in metres, and $v$ is its speed upward at that time, in metres per second. The number $5$ is half of the acceleration of a falling body, about $10\ \text{m}/\text{s}^2$, and the model does not count the air. Chapter 9 met the same model for the fountain.

## The highest point

::: proposition prop:mm-throw (The highest point of a throw)
Let $v > 0$, and let $h(t) = h_0 + vt - 5t^2$.

1. The greatest height is $h_0 + \frac{v^2}{20}$, at the time $t = \frac{v}{10}$.
2. For every $s$, the heights at the times $\frac{v}{10} - s$ and $\frac{v}{10} + s$ are equal.
:::

::: proof
Here $a = -5 < 0$, and the vertex is at $t = -\frac{v}{2 \cdot (-5)} = \frac{v}{10}$. By @thm:mm-quadratic-extreme the greatest height is
$$ h\left(\frac{v}{10}\right) = h_0 + \frac{v^2}{10} - \frac{5v^2}{100} = h_0 + \frac{v^2}{20}. $$
For part 2, write $h$ in vertex form: $h(t) = -5\left(t - \frac{v}{10}\right)^2 + h_0 + \frac{v^2}{20}$. At $t = \frac{v}{10} \pm s$ the square is $s^2$ for both signs, so the two heights are equal.
:::

Part 2 says that the ball takes as much time to rise from a height to the top as to fall from the top back to that height.

::: example ex:mm-throw
A ball leaves the hand at the height 1.5 m with the speed 20 m/s upward. Then $h(t) = 1.5 + 20t - 5t^2$ (@fig:mm-ball).

The top: $t = \frac{20}{10} = 2$ s, and $h = 1.5 + \frac{400}{20} = 21.5$ m.

Back at the height of the hand: by part 2, at $t = 4$ s, since $0$ is 2 s before the top.

On the ground: $1.5 + 20t - 5t^2 = 0$, that is, $5t^2 - 20t - 1.5 = 0$. The vertex form gives $5(t - 2)^2 = 21.5$, so $(t - 2)^2 = 4.3$. The time is after the throw, so $t = 2 + \sqrt{4.3} \approx 4.07$ s.
:::

::: figure fig:mm-ball {fig=s15-mm-ball width=0.8}
The height $h = 1.5 + 20t - 5t^2$ of the ball against the time. The top is $(2, 21.5)$. The ball is at the height of the hand, 1.5 m, at $t = 0$ and $t = 4$, and on the ground near $t = 4.07$ s.
:::

::: pitfall pit:mm-graph-not-path
@fig:mm-ball is not a picture of the path of the ball. The ball moves straight up and down on one vertical line. The parabola is the graph of the height against the time.
:::

## Speed and height

The greatest height above the hand is $\frac{v^2}{20}$. It grows with the square of the speed.

::: example ex:mm-speed
(a) How fast must a ball leave the hand to rise 5 m above it? We need $\frac{v^2}{20} = 5$, so $v^2 = 100$ and $v = 10$ m/s.

(b) With twice this speed, 20 m/s, the ball rises $\frac{400}{20} = 20$ m above the hand. Twice the speed gives four times the height.
:::

::: example ex:mm-time-above
For how long is the ball of @ex:mm-throw higher than 16.5 m?

Solve $1.5 + 20t - 5t^2 = 16.5$: $5t^2 - 20t + 15 = 0$, that is, $t^2 - 4t + 3 = 0$, with the roots $1$ and $3$. Between these times the ball is higher than 16.5 m, because the parabola opens downward. So it is higher for $3 - 1 = 2$ s. The two times are symmetric about the top, $t = 2$, as part 2 of @prop:mm-throw says.
:::

::: pitfall pit:mm-negative-time
The equation $h(t) = 0$ in @ex:mm-throw also has the root $2 - \sqrt{4.3} \approx -0.07$. It is not a time of the flight, because the flight starts at $t = 0$. Always check the allowed values.
:::

::: check chk:mm-throws
1. A stone is thrown up from the ground with the speed 15 m/s. Find its greatest height and the time when it lands.
2. A ball has the greatest height 45 m above the hand. With what speed did it leave the hand?
3. The ball of @ex:mm-throw is at the height 16.5 m at $t = 1$. When is it at this height again, without a computation?
:::
