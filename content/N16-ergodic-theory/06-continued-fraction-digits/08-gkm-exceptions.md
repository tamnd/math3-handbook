---
title: The exceptions
---

For which numbers do the theorems fail? A quadratic irrational is an irrational number $x$ with $A x^2 + B x + C = 0$ for some integers $A \ne 0$, $B$ and $C$. By @exr:gkm-quadratic these are exactly the numbers whose digits repeat from some place on. So their digits are bounded, and all digits larger than the bound have the frequency $0$. So no quadratic irrational has the frequencies of @cor:gkm-frequencies.

::: example ex:gkm-e (The number e)
The digits of $e - 2$ are $1, 2, 1, \ 1, 4, 1, \ 1, 6, 1, \dots$ [@euler1744]. The first $3N$ digits have the product $2 \cdot 4 \cdots 2N = 2^N N!$. By $N! \ge (N/3)^N$ their geometric mean is at least $(\frac{2N}{3})^{1/3}$, which tends to $\infty$. For $10$, $100$ and $1000$ digits it is $1.473$, $2.943$ and $6.270$. We have $q_n \ge a_1 a_2 \cdots a_n$ by @eq:gkm-recurrence. So $\frac1n \log q_n \to \infty$ too. Then $\frac1n \log m(I_n) \to -\infty$ by @eq:gkm-length, and the upper bound in the proof of @thm:gkm-lochs gives $\frac{d_n}{n} \to 0$. So $e$ is an exception to all theorems of Section 6.5.
:::

::: definition def:gkm-badly-approximable (Badly approximable number)
An irrational number $x$ is a **badly approximable number** if there is a $c > 0$ with $\lvert x - \frac pq \rvert \ge \frac{c}{q^2}$ for all fractions $\frac pq$.
:::

::: proposition prop:gkm-badly-approximable (Bounded digits)
An irrational number is badly approximable exactly if its digits are bounded. The set of the badly approximable numbers has measure $0$.
:::

::: proof
We may take $x \in X$. Let $\lvert x - \frac pq \rvert \ge \frac{c}{q^2}$ for all fractions. Then @eq:gkm-error gives $\frac{1}{a_{n+1} q_n^2} > \frac{c}{q_n^2}$, so $a_{n+1} < \frac1c$ for each $n \ge 0$. Conversely let $a_n \le M$ for all $n \ge 1$. By @eq:gkm-error each convergent has $\lvert x - \frac{p_n}{q_n} \rvert \ge \frac{1}{(M + 2) q_n^2}$. A fraction $\frac pq$ in lowest terms that is not a convergent has $\lvert x - \frac pq \rvert \ge \frac{1}{2q^2}$ by @lem:gkm-legendre. So $c = \frac{1}{M + 2}$ works.

By @thm:gkm-borel-bernstein with $b_n = M + 1$ almost every $x$ has a digit larger than $M$. So the numbers with digits at most $M$ form a null set. Take the union over $M$.
:::

So all quadratic irrationals are badly approximable, and $e$ is not. This null set is not countable: each sequence of digits $1$ and $2$ gives a member.

For most famous numbers nothing is proved. It is not known if the digits of $\pi$ are bounded, and the question is open for every real algebraic number of a degree larger than $2$ (see the survey [@shallit1992]). The first $9782$ digits of $\sqrt[3]{2}$ look like those of a random number (@exr:gkm-cube-root). But a computation shows only finitely many digits, and any change of finitely many digits keeps all limits of this chapter. So no computation can prove or refute that a number follows the law.

::: check chk:gkm-exceptions
1. Which limit does $\frac1n \log q_n$ have for $x = [0; 1, 1, 1, \dots]$?
2. Which of $\sqrt 3$, $e$ and $\frac{1 + \sqrt 5}{2}$ are badly approximable?
3. Find a number with unbounded digits in which the digit $1$ has the frequency $1$.
:::
