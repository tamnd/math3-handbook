---
title: Orders of magnitude
---

A bacterium is about 2 micrometres long, that is $2 \cdot 10^{-6}$ m. The Earth is about $1.27 \cdot 10^7$ m across. Try to show both lengths, and some lengths between them, on one ordinary number line. @fig:lsc-linear (a) shows the result: the bacterium, an ant, a person, the Eiffel Tower and Mount Everest all sit on the mark 0. On this line, Everest is less than one thousandth of the way to the Earth.

::: figure fig:lsc-linear {fig=s18-lsc-linear width=1}
Six lengths in metres on two scales. (a) On a linear scale from 0 to 13 million metres, five of them fall on 0. (b) On a logarithmic scale, each length $x$ stands at $\log x$, and the six lengths spread out.
:::

In @fig:lsc-linear (b) each length $x$ stands at the place $\log x$ instead. The bacterium is at $\log(2 \cdot 10^{-6}) \approx -5.7$, the person at $\log 1.7 \approx 0.23$ and the Earth at $\log(1.27 \cdot 10^7) \approx 7.1$. Now all six lengths are visible, and the line tells us how many factors of 10 separate them.

## The logarithmic scale

::: definition def:lsc-scale (Logarithmic scale)
Choose a length $k > 0$. A **logarithmic scale** puts each number $x > 0$ at the distance $k \log x$ from the mark of the number 1. Numbers greater than 1 go to the right, and numbers between 0 and 1 go to the left.
:::

Chapter 7 drew this scale in @fig:logd-common, and Chapter 8 used it for the slide rule. The marks $1, 10, 100, 1000$ stand at the distances $0, k, 2k, 3k$. The mark $0.1$ stands at $-k$. No mark exists for 0 or for negative numbers, because $\log x$ exists only for $x > 0$.

::: proposition prop:lsc-ratios (Equal ratios, equal distances)
On a logarithmic scale with the length $k$, the distance from the mark of $x$ to the mark of $y$ is $k \log \frac{y}{x}$, for all $x, y > 0$. So two pairs of numbers with the same ratio are at the same distance, and multiplying a number by 10 moves its mark by $k$.
:::

::: proof
The mark of $y$ is at $k \log y$ and the mark of $x$ is at $k \log x$. The distance is $k \log y - k \log x = k \log \frac{y}{x}$, by the law of the quotient (@thm:logl-quotient). This depends only on the ratio $\frac{y}{x}$. For $y = 10x$ it is $k \log 10 = k$.
:::

On an ordinary line, equal steps add the same number. On a logarithmic scale, equal steps multiply by the same number. This is the meaning of the title of the chapter.

## The order of magnitude

When two numbers are far apart, we often care only about the power of 10 nearest to each of them.

::: definition def:lsc-order (Order of magnitude)
The **order of magnitude** of a number $x > 0$ is the integer $n$ closest to $\log x$. If $\log x$ is exactly halfway between two integers, we take the larger one. Two numbers differ by $m$ orders of magnitude when their orders of magnitude differ by $m$.
:::

So $10^n$ is the power of 10 nearest to $x$ on a logarithmic scale. For example, $\log 450 \approx 2.65$, so 450 has the order of magnitude 3, and 1000 is the nearest power of 10. A person and the Earth differ by $7 - 0 = 7$ orders of magnitude, since $\log 1.7 \approx 0.23$ rounds to 0 and $\log(1.27 \cdot 10^7) \approx 7.10$ rounds to 7.

Where is the cut between the order 2 and the order 3? It is at $\log x = 2.5$, that is, at $x = 10^{2.5} = 100\sqrt{10} \approx 316$. In general:

::: proposition prop:lsc-cut (The cuts at $\sqrt{10}$)
A number $x > 0$ has the order of magnitude $n$ if and only if
$$ 10^{n - 1/2} \le x < 10^{n + 1/2}, \qquad \text{that is,} \qquad \frac{10^n}{\sqrt{10}} \le x < 10^n \sqrt{10}. $$
:::

::: proof
By the definition, $x$ has the order $n$ exactly when $n - \frac12 \le \log x < n + \frac12$. The functions $\log$ and $t \mapsto 10^t$ both increase (@thm:logd-inverse), so this holds exactly when $10^{n - 1/2} \le 10^{\log x} = x < 10^{n + 1/2}$. Finally $10^{1/2} = \sqrt{10} \approx 3.16$.
:::

@fig:lsc-orders shows the numbers of the order 3. They run from about 316 to about 3162, and 1000 is not in their middle on an ordinary line. It is in their middle on the logarithmic scale.

::: figure fig:lsc-orders {fig=s18-lsc-orders width=1}
The numbers of the order of magnitude 3 lie in the shaded band, from $10^{2.5} \approx 316$ to $10^{3.5} \approx 3162$. The numbers 450 and 2500 round to 1000, and 4000 rounds to 10000.
:::

::: pitfall pit:lsc-order-exponent
In [[scientific-notation|scientific notation]], $4000 = 4 \cdot 10^3$ has the exponent 3, but its order of magnitude is 4, because $4 > \sqrt{10}$. Some books use the exponent of scientific notation as the order of magnitude. Both habits agree when the first factor is less than about 3.16. When the difference matters, say which one you use.
:::

::: example ex:lsc-heartbeats (An estimate of heartbeats)
A heart beats about 70 times a minute. About how many times does it beat in a life of 80 years?

We multiply: $70 \cdot 60 \cdot 24 \cdot 365 \cdot 80 \approx 2.94 \cdot 10^9$. Since $\log(2.94 \cdot 10^9) \approx 9.47$, the order of magnitude is 9. A life of 60 years gives the logarithm $9.34$ and the same order. But $9.47$ is close to the cut at $9.5$: a life of 95 years gives $9.54$, and its order of magnitude is 10. All three counts lie between 2 and 4 billion, so near a cut the number itself says more than its order.
:::

## The middle of a logarithmic scale

Where is the middle of the marks 1 and 100 on a logarithmic scale? On an ordinary line the middle is $\frac{1 + 100}{2} = 50.5$. On the logarithmic scale it is 10, because 10 is one factor of 10 from each end.

::: proposition prop:lsc-middle (The middle is the geometric mean)
Let $a, b > 0$. On a logarithmic scale, the point halfway between the marks of $a$ and $b$ is the mark of $\sqrt{ab}$.
:::

::: proof
The halfway point is at the distance $\frac{k \log a + k \log b}{2}$. By the laws of logarithms (@thm:logl-product and @thm:logl-power),
$$ \frac{\log a + \log b}{2} = \frac12 \log(ab) = \log (ab)^{1/2} = \log \sqrt{ab}. $$
So the halfway point is the mark of $\sqrt{ab}$.
:::

The number $\sqrt{ab}$ is the geometric mean of $a$ and $b$. It is the same factor from each end: $\frac{\sqrt{ab}}{a} = \frac{b}{\sqrt{ab}}$. For example, the middle of a sound of intensity $10^{-6}$ and one of intensity $10^{-2}$ watts per square metre is the intensity $10^{-4}$.

## Two logarithmic axes

A graph can use logarithmic scales on both axes. Let $y = c x^k$ with $c > 0$ and $x > 0$. The laws of logarithms give $\log y = \log c + k \log x$. So on a graph with $\log x$ across and $\log y$ up, the power $y = c x^k$ becomes a straight line with the slope $k$. For example, the volume $y = x^3$ of a cube gives a line of slope 3. Scientists use such graphs to find the exponent $k$ of a law from data.

::: check chk:lsc-orders
1. Find the order of magnitude of 2500, 0.004 and $8 \cdot 10^{-5}$.
2. On a logarithmic scale with $k = 5$ cm, how far apart are the marks of 3 and 300? Of 7 and 70?
3. What is the middle of 4 and 400 on a logarithmic scale? Of 2 and 50?
4. The exponent of 2500 in scientific notation is 3. Is its order of magnitude also 3?
:::
