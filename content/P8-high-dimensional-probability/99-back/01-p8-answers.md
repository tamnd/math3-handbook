---
title: Answers to the test
---

## Are you ready?

These are the answers to @sec:p8-are-you-ready at the start of the book. After each answer, the brackets name the section of an earlier book that teaches the skill. If you missed a question, read that section, and then do the question again.

1. $A^\top A$ has the rows $(25, 20)$ and $(20, 25)$, with the eigenvalues 45 and 5. So the singular values are $\sqrt{45}$ and $\sqrt{5}$, and the operator norm is $\sqrt{45} \approx 6.71$. The Frobenius norm is $\sqrt{9 + 16 + 25} = \sqrt{50} \approx 7.07$, which is also $\sqrt{45 + 5}$. (A1, Sections 13.2 and 13.4.)
2. The largest eigenvalue of a symmetric matrix is the largest value of $\langle Ax, x\rangle$ over the unit vectors $x$. For each of them $\langle Bx, x\rangle - \langle Ax, x\rangle = \langle (B - A)x, x\rangle \ge 0$. (A1, Sections 12.4 and 12.6.)
3. The sphere is closed and bounded in $\mathbb{R}^n$, so it is compact and totally bounded. Let $a$ be the largest value of $|f|$ on $S$, taken at the point $x$, and choose $y \in M$ with $|x - y| \le \frac{1}{2}$. Then $a = |f(x)| \le |f(y)| + |f(x - y)| \le 1 + \frac{a}{2}$, so $a \le 2$. (N3, Sections 4.3, 4.5 and 7.5.)
4. $\mathbb{E}[Y^2] = \int_0^\infty 2t\,\mathbb{P}(Y > t)\,dt \le \int_0^\infty 4te^{-t^2}\,dt = 2$. (N6, Section 7.6, and P1, Section 4.8.)
5. The ball of radius $1 - 1/n$ has the volume $(1 - 1/n)^n$ times that of the unit ball. So the probability is $1 - (1 - 1/n)^n$, and its limit is $1 - 1/e \approx 0.632$. (N6, Sections 11.1 and 11.4.)
6. Hölder's inequality with the exponents $\frac{3}{2}$ and 3 gives $\mathbb{E}[X^2] \le \mathbb{E}[|X|]^{2/3}\,\mathbb{E}[X^4]^{1/3}$. The third power of both sides is the claim. (N6, Section 8.2.)
7. The condition is false for each $x$ if $K$ is empty, so $K$ has a point. If $x$ were not in $K$, then a hyperplane would separate the point $x$ strictly from the closed convex set $K$. So there would be a $y$ with $\langle x, y\rangle > \sup_{z \in K}\langle z, y\rangle$, a contradiction. (N7, Section 4.6.)
8. By the Cauchy-Schwarz inequality $\sum_i |x_i| = \sum_{x_i \ne 0} 1 \cdot |x_i| \le \sqrt{s}\,|x|$. The sum is the largest value of $\langle x, y\rangle$ over all $y$ with $\max_i |y_i| \le 1$. It is taken at the vector of the signs of the $x_i$. (A1, Section 10.1, and N7, Sections 3.4 and 4.3.)
9. The number $S$ of heads has the mean 50 and the variance 25. Chebyshev's inequality gives $\mathbb{P}(|S - 50| \ge 20) \le 25/400 = 0.0625$. Hoeffding's inequality gives $\mathbb{P}(S - 50 \ge 20) \le e^{-2 \cdot 20^2/100} = e^{-8} \approx 0.00034$. (P1, Sections 4.6 and 10.3.)
10. $\mathbb{E}[e^{\lambda g}] = e^{\lambda^2/2}$. By Markov's inequality $\mathbb{P}(g \ge t) \le e^{-\lambda t + \lambda^2/2}$ for $\lambda \ge 0$, and $\lambda = t$ gives the bound. By the union bound the second probability is at most $1000\,e^{-5.3^2/2} \approx 0.0008$. No independence is needed. (P1, Sections 1.4, 9.4 and 10.3.)
11. $Ug$ is a Gaussian vector with the covariance matrix $UU^\top = I$, so it has the law of $g$. The covariance is $\langle u, v\rangle$. The pair is a Gaussian vector, so the two variables are independent exactly when $u$ and $v$ are orthogonal. (P3, Section 7.5.)
12. $B_t - B_s$ is normal with the mean 0 and the variance $|t - s|$, so its norm is $\sqrt{|t - s|}$. The increments of a Brownian motion over disjoint intervals are independent, and $B_{1/2} = B_{1/2} - B_0$. So the answer is yes. (P3, Section 13.2.)
13. Since $Y$ is independent of $X$ and has the mean 0, $\mathbb{E}[X + Y \mid X] = X$. Jensen's inequality for conditional expectations gives $\varphi(X) \le \mathbb{E}[\varphi(X + Y) \mid X]$. Take the mean of both sides. (P3, Section 9.3.)
14. $Z$ changes by at most 1. The inequality of Azuma and Hoeffding for functions of $n = 10^4$ independent variables gives at most $2e^{-400^2/(2 \cdot 10^4)} = 2e^{-8} \approx 0.0007$. (P3, Section 10.8.)
15. The limit is $\mathbb{E}[f(g)]$ with a standard normal variable $g$, by the central limit theorem. For $f(x) = x^2$ the value is $\mathbb{E}[S_n^2]/n = 1$ for each $n$, and $\mathbb{E}[g^2] = 1$ too. Convergence in distribution speaks only of bounded continuous functions. For other functions one needs uniform integrability, which holds here since $\mathbb{E}[S_n^4]/n^2 \le 3$. (P3, Sections 2.4, 5.2 and 6.7.)
