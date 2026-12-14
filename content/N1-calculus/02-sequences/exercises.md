---
title: Exercises
---

::: exercise exr:seq-rational-limits {level=1}
Find each limit with @thm:limit-algebra. Divide the top and the bottom by the largest power of $n$ first.

1. $\dfrac{3n^2 - n}{2n^2 + 5}$.
2. $\dfrac{n + 1}{n^2 + 1}$.
3. $\dfrac{2n - \sqrt{n}}{n + 3}$.
4. $\dfrac{(1 - 2n)^3}{n^3 + n}$.
:::

::: exercise exr:seq-epsilon-proofs {level=1}
Prove each limit from @def:sequence-limit. Then find the smallest $N$ that works for $\varepsilon = 0.01$.

1. $\dfrac{2n + 3}{n} \to 2$.
2. $\dfrac{n^2 - 1}{n^2 + 1} \to 1$.
3. $\dfrac{1}{n + \sqrt{n}} \to 0$.
:::

::: exercise exr:seq-negation {level=1}
1. Write out in full, with quantifiers, what it means that $(a_n)$ does not converge to $L$.
2. Use your statement to show that $1/n$ does not converge to $0.1$. Give the $\varepsilon$ and say why no $N$ works.
3. Show that the constant sequence $5, 5, 5, \dots$ does not converge to $5.01$.
:::

::: exercise exr:seq-standard-limits {level=1}
Find each limit with the results of @sec:seq-standard-limits and @thm:limit-algebra.

1. $0.99^n \, n^5$.
2. $\sqrt[n]{5}$ and $\sqrt[n]{n^2}$.
3. $\dfrac{n^3 + 2^n}{3^n}$.
4. $\dfrac{2^n + n}{2^n - n}$.
:::

::: exercise exr:seq-cesaro {level=2}
Let $a_n \to L$ and let $s_n = (a_1 + a_2 + \dots + a_n)/n$ be the mean of the first $n$ terms.

1. Prove that $s_n \to L$. Split the sum at an index $K$ after which $\lvert a_k - L \rvert < \varepsilon/2$.
2. Show with $a_n = (-1)^n$ that $(s_n)$ can converge while $(a_n)$ diverges.
:::

::: exercise exr:seq-abs-limit {level=2}
1. Prove that $a_n \to L$ implies $\lvert a_n \rvert \to \lvert L \rvert$. Use $\big\lvert \lvert x \rvert - \lvert y \rvert \big\rvert \le \lvert x - y \rvert$.
2. Show that the converse is false.
3. Prove that $\lvert a_n \rvert \to 0$ implies $a_n \to 0$.
:::

::: exercise exr:seq-root-limit {level=2}
Let $a_n \ge 0$ for all $n$ and $a_n \to a$. Prove that $\sqrt{a_n} \to \sqrt{a}$. Treat the cases $a > 0$ and $a = 0$ apart. In the first case use $\sqrt{x} - \sqrt{y} = (x - y)/(\sqrt{x} + \sqrt{y})$.
:::

::: exercise exr:seq-sqrt-difference {level=2}
1. Prove that $\sqrt{n + 1} - \sqrt{n} \to 0$.
2. Find $\lim (\sqrt{n^2 + n} - n)$. Compute the term for $n = 100$ first and guess.
3. Explain why the two parts do not contradict each other, although both have the form $\infty - \infty$.
:::

::: exercise exr:seq-squeeze-roots {level=2}
1. Prove that $\sqrt[n]{2^n + 3^n} \to 3$. Find bounds of the form $3 \le a_n \le 3 \sqrt[n]{c}$.
2. Prove that $\sqrt[n]{n^2 + 5} \to 1$.
3. Compute $\sqrt[n]{2^n + 3^n}$ for $n = 1, 5, 20$ to four places.
:::

::: exercise exr:seq-index-compute {level=2 compute=true}
Let $d_n = 1 + (-1)^n \, 10/n^2$, so that $d_n \to 1$.

1. Find by hand the smallest $N$ with $\lvert d_n - 1 \rvert < \varepsilon$ for all $n \ge N$, for $\varepsilon = 1/10$, $1/100$ and $1/1000$.
2. Write $d_n$ as a function of type `Seq` and check your answers with `Index` from @sec:seq-limit-definition, with `max` equal to $100000$.
3. What does `Index` return for $\varepsilon = 1/1000$ with `max` equal to 20? Why does this not show that $d_n$ diverges?
:::

::: exercise exr:seq-even-odd {level=2}
Suppose that $a_{2k} \to L$ and $a_{2k+1} \to L$ as $k \to \infty$. Prove that $a_n \to L$. Then give an example where $a_{2k}$ and $a_{2k+1}$ converge, but $(a_n)$ diverges.
:::

::: exercise exr:seq-infinity-rules {level=2}
1. Prove from @def:tends-to-infinity that $(n^2 - 3n)/(n + 1) \to \infty$.
2. Prove that $2^n/n^2 \to \infty$ with @prop:seq-power-over-exp and @prop:seq-reciprocal-infinity.
3. Give sequences $a_n \to \infty$ and $b_n \to \infty$ such that $a_n / b_n$ tends to 0, to 5 and to $\infty$.
:::

::: exercise exr:seq-nth-root-amgm {level=3}
The inequality of arithmetic and geometric means says that $\sqrt[n]{x_1 x_2 \cdots x_n} \le (x_1 + x_2 + \dots + x_n)/n$ for $x_1, \dots, x_n \ge 0$. Apply it to the $n$ numbers $\sqrt{n}, \sqrt{n}, 1, 1, \dots, 1$ to prove that
$$ 1 \le \sqrt[n]{n} < 1 + \frac{2}{\sqrt{n}} \qquad (n \ge 2) . $$
Deduce @prop:seq-nth-root-n again. Compare this bound with the bound $1 + \sqrt{2/(n - 1)}$ at $n = 100$.
:::

::: exercise exr:seq-golden-ratio {level=3}
Let $a_1 = 1$ and $a_{n+1} = 1 + 1/a_n$, and let $\varphi = (1 + \sqrt{5})/2$, so that $\varphi = 1 + 1/\varphi$.

1. Compute $a_1$ to $a_6$ and compare them with $\varphi \approx 1.618034$. Which numbers appear in the fractions?
2. Prove that $a_n \ge 1$ for all $n$.
3. Prove that $\lvert a_{n+1} - \varphi \rvert \le \lvert a_n - \varphi \rvert / \varphi$, and deduce $\lvert a_n - \varphi \rvert \le \varphi^{-(n-1)}$.
4. Conclude that $a_n \to \varphi$.
:::

::: exercise exr:seq-ratio-limit {level=3}
Let $a_n > 0$ for all $n$ and $a_{n+1}/a_n \to q$ with $q < 1$. Prove that $a_n \to 0$. Use the result to find the limits of $n^5/2^n$ and $10^n/n!$. Show with $a_n = 1/n$ and $a_n = n$ that the case $q = 1$ decides nothing.
:::

::: exercise exr:seq-root-ratio {level=3}
Let $a_n > 0$ for all $n$ and $a_{n+1}/a_n \to q$ with $q > 0$. Prove that $\sqrt[n]{a_n} \to q$. Use the result to find $\lim \sqrt[n]{n}$ once more and $\lim \sqrt[n]{\binom{2n}{n}}$.
:::

::: exercise exr:seq-sine-iteration {level=4 source=polya1972}
Let $0 < a_1 < \pi$ and $a_{n+1} = \sin a_n$. Prove that $a_n \to 0$ and that $\sqrt{n} \, a_n \to \sqrt{3}$. The problem is in the collection of Pólya and Szegő [@polya1972, Part One]. You may use $\sin x < x$ for $x > 0$ and the bound $\lvert \sin x - x + x^3/6 \rvert \le x^5/120$ for $x > 0$.
:::

## Talk about it

- Explain to a friend why the order of "for every $\varepsilon$" and "there is an $N$" matters. Find a statement of daily life that changes its meaning when you swap the two.
- Play the game of @sec:seq-limit-definition with a partner for the sequence $(3n + 1)/(n + 2)$. One person picks $\varepsilon$, the other must answer with an $N$ and a reason.
- Discuss whether a computer can prove that a sequence converges. What does `Index` show, and what does it leave open?
- Compare the two proofs that $\sqrt[n]{n} \to 1$, by the binomial theorem and by the mean inequality. Which bound is better, and which proof is easier to remember?
- A small project: read the first pages of Grabiner's article on the origins of the $\varepsilon$ and $\delta$ language [@grabiner1983]. Write half a page on what Cauchy wrote and what Weierstrass added.
