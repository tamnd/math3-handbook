---
title: "Waves in the world"
---

Many quantities rise and fall again and again in the same way: the height of a seat on a wheel, the depth of the water in a harbour, the hours of daylight over a year. A sinusoid is often a good model for them. In this section we build such models from a description or from data, and we use them to answer questions.

## How to build a model

To model a quantity that repeats with the shape of a wave:

1. choose the variable and its unit, for example $t$ in hours after midnight;
2. find the largest value $M$ and the smallest value $m$, and get $A = \frac{M - m}{2}$ and $D = \frac{M + m}{2}$;
3. find the period $T$ and get $B = \frac{2\pi}{T}$;
4. find one time where the quantity is largest, and use the cosine with this time as $h$; or find a time where it crosses the midline going up, and use the sine;
5. check the formula at two other points of the data.

A model describes the data only approximately. Real waves are not exactly sinusoids, and their periods and heights change a little from one wave to the next.

## The wheel again

::: example ex:wav-wheel (Boarding at the bottom)
On most big wheels the passengers board at the lowest point. Our wheel has the radius 10 m, the centre at 12 m and one turn in 8 minutes. The seat starts at the bottom, at 2 m. Find its height after $t$ minutes, and the time it spends above 17 m in each turn.

Here $M = 22$, $m = 2$, so $A = 10$ and $D = 12$, and $T = 8$ gives $B = \frac{\pi}{4}$. At $t = 0$ the height is smallest. The function $-\cos$ has its smallest value at 0, so
$$ h(t) = 12 - 10\cos\frac{\pi t}{4} . $$
Check: $h(4) = 12 - 10\cos\pi = 22$ at the top, and $h(2) = 12$ after a quarter turn.

The seat is above 17 m when $\cos\frac{\pi t}{4} < -\frac12$. In one turn, $0 \le \frac{\pi t}{4} < 2\pi$, the cosine is below $-\frac12$ exactly between $\frac{2\pi}{3}$ and $\frac{4\pi}{3}$, by the values of Chapter 2 and the graph of the cosine. This gives $\frac{8}{3} < t < \frac{16}{3}$. So the seat is above 17 m for $\frac{8}{3}$ minutes, which is a third of each turn.
:::

## The tide

The water in a harbour on the sea rises and falls about twice a day. The time from one high water to the next is about 12 hours and 25 minutes. The tide follows the moon, and the moon comes back over the same place a little later each day.

::: example ex:wav-tide (A model of the tide)
In a harbour, the depth of the water at high water is 4.6 m, at 3:00. At the next low water, at 9:12, the depth is 0.8 m. Find a model, and the depth at noon.

Let $t$ be the time in hours after midnight. Then $M = 4.6$ and $m = 0.8$, so $A = 1.9$ and $D = 2.7$. From high water to low water is half a period, $6.2$ hours, so $T = 12.4$ and $B = \frac{2\pi}{12.4}$. The depth is largest at $t = 3$, so we use the cosine with $h = 3$:
$$ d(t) = 2.7 + 1.9\cos\frac{2\pi(t - 3)}{12.4} . $$
At noon, $t = 12$ and a calculator gives $d(12) \approx 2.7 + 1.9 \cdot (-0.152) \approx 2.41$ m. The water is rising: low water was at 9:12, and the next high water is at $15.4$ hours, that is, at 15:24. @fig:wav-tide shows the model for one day.
:::

::: figure fig:wav-tide {fig=s19-wav-tide width=0.85}
The model $d(t) = 2.7 + 1.9\cos\frac{2\pi(t - 3)}{12.4}$ of the depth of the water, with the midline $d = 2.7$ dashed.
:::

A boat that needs 2 m of water can enter only while $d(t) \ge 2$. On the graph this is where the wave lies above the line $d = 2$. To find the exact times we must solve an equation with the cosine, which is the subject of Chapter 12. For now we can read approximate times from the graph.

## Daylight

Away from the equator, the days are long in summer and short in winter. The length of the day repeats every year, and its graph over the year is close to a sinusoid with the period of 365 days.

::: example ex:wav-daylight (Hours of daylight)
At the latitude $21^\circ$ north, the longest day has about 13.3 hours of daylight, near 20 June, and the shortest day has about 10.7 hours, near 21 December. On the days of the equinox, near 21 March and 23 September, day and night are each about 12 hours.

Let $t$ be the number of the day in the year, with $t = 1$ on 1 January. Then $A = 1.3$, $D = 12$ and $B = \frac{2\pi}{365}$. The length is 12 hours and rising on 21 March, which is day 80. So the sine with $h = 80$ gives
$$ L(t) = 12 + 1.3\sin\frac{2\pi(t - 80)}{365} . $$
It has its largest value a quarter of a year later, at $t = 80 + 91.25 \approx 171$, which is 20 June. On 15 May, day 135, the model gives $L(135) \approx 12 + 1.3 \cdot 0.81 \approx 13.1$ hours.
:::

In this model the numbers are approximate. The length of a day also depends on the bending of light in the air and on what we call sunrise. But the model shows the main features: the length changes fastest near the equinoxes, where the sinusoid crosses its midline, and slowest near the longest and the shortest day.

::: check chk:wav-models
1. In @ex:wav-tide, at what times is the next low water after 15:24? What is the depth then?
2. A spring moves a weight up and down between the heights 20 cm and 50 cm, and it makes 3 full swings per second. At $t = 0$ the weight is at the top. Write its height as a function of $t$ in seconds.
3. In @ex:wav-daylight, what does the model give for 21 December, day 355?
:::
