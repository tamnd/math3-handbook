---
title: Summary
---

1. At the start of the chapter, the cosine button of a calculator, pressed again and again, settled at $0.739\,085$. A sequence can be pictured as dots $(n, a_n)$, and a recursive rule $x_{n+1} = g(x_n)$ as a cobweb between the graph of $g$ and the line $y = x$.
2. Heron's rule $x_{n+1} = \frac12\left(x_n + \frac{2}{x_n}\right)$ gives $\sqrt2$. Its error obeys $x_{n+1} - \sqrt2 = \frac{(x_n - \sqrt2)^2}{2x_n}$, so the number of correct digits about doubles at each step.
3. A number $L$ is the limit of $a_n$ if for every $\varepsilon > 0$ there is an $N$ with $|a_n - L| < \varepsilon$ for every $n \ge N$. We write $a_n \to L$ or $\lim_{n \to \infty} a_n = L$. Getting closer is not enough, and the terms need not approach step by step.
4. A sequence has at most one limit, and a convergent sequence is bounded. The sequence $(-1)^n$ is bounded and has no limit.
5. If $a_n \to A$ and $b_n \to B$, then sums, differences, products and quotients (with $B \ne 0$) tend to the sums, differences, products and quotients of the limits. The rules need both limits to exist. To find the limit of a quotient of polynomials in $n$, divide by the highest power of $n$ in the denominator.
6. The squeeze: if $a_n \le c_n \le b_n$ and $a_n$ and $b_n$ tend to $L$, so does $c_n$. With it, $\frac{\sin n}{n} \to 0$, $r^n \to 0$ for $|r| < 1$ and $b^{1/n} \to 1$ for $b > 0$. Limits pass inside $\cos$, $\sin$ and $\sqrt{\phantom{x}}$, so a limit of $x_{n+1} = g(x_n)$ satisfies $g(L) = L$, if the limit exists.
7. A sequence tends to infinity if for every level $M$ all terms from some index on are above $M$. Unbounded is not the same. For positive terms, $a_n \to \infty$ exactly when $\frac{1}{a_n} \to 0$.
8. If $\frac{a_{n+1}}{a_n} \to \rho < 1$ for positive terms, then $a_n \to 0$. This ranks the ladder of growth $\log_2 n$, $n^k$, $b^n$ (with $b > 1$), $n!$, $n^n$, each growing faster than the one before. A table of the first terms can mislead.
9. An increasing sequence that is bounded above has a limit, and so does a decreasing sequence that is bounded below. The proof halves intervals and uses the completeness of the real numbers. It proves that the cosine button tends to the one solution of $\cos L = L$ from every start.
10. $\left(1 + \frac1n\right)^n \to e$ with an error of about $\frac{e}{2n}$, and $\left(1 - \frac1n\right)^n \to \frac1e$. The sums $s_n = \sum_{k=0}^{n} \frac{1}{k!}$ tend to $e$ much faster, with an error at most $\frac{1}{n! \cdot n}$, and this small error proves that $e$ is irrational.
11. The half perimeters $n\sin\frac{\pi}{n}$ of regular polygons inside the unit circle tend to $\pi$, with an error at most $\frac{\pi^3}{2n^2}$.

## Symbols

$\lim_{n \to \infty} a_n = L$ and $a_n \to L$ say that the sequence $a_n$ has the limit $L$. $a_n \to \infty$ says that it tends to infinity, and $\infty$ is not a number. The Greek letter $\varepsilon$ is a tolerance, and $N$ an index from which the terms are within it. The cobweb of a rule is drawn with the graph of $g$ and the line $y = x$. $\lfloor x \rfloor$ is the largest whole number at most $x$. $p_n = n\sin\frac{\pi}{n}$ is half the perimeter of the regular polygon with $n$ sides inside the unit circle.
