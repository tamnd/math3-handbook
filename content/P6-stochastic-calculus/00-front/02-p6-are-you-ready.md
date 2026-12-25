---
title: Are you ready?
---

This test checks the skills that this book uses from P3 Probability Theory, P4 Stochastic Processes, N7 Functional Analysis and N6 Measure. It has 15 questions. Do them with a pencil and no computer; a table of the normal distribution is allowed. Most people need about 60 minutes. The answers are at the back of the book, in @sec:p6-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 2, 3, 7 and 8 are needed for Chapter 1, and Questions 11, 12 and 15 for Chapter 2. Question 4 is needed for Chapter 3, and Question 9 for Chapters 4 and 9. Questions 5 and 6 are needed for Chapter 5, and Questions 1 and 14 for Chapter 7. Question 13 is needed for Chapter 8, and Question 10 for Chapter 12.

## Conditional expectations and martingales

1. Let $X$ and $Y$ be independent standard normal random variables. Find $\mathbb{E}[X \mid X + Y]$. What is the mean square error $\mathbb{E}\big[(X - \mathbb{E}[X \mid X + Y])^2\big]$? Why is the conditional expectation a linear function of $X + Y$ here?
2. A simple symmetric random walk starts at 0 and stops when it first reaches $-3$ or $5$. Use two martingales to find the probability that it stops at $5$ and the mean number of steps.
3. Let $\xi_1, \xi_2, \ldots$ be independent with $\mathbb{P}(\xi_k = 0) = \mathbb{P}(\xi_k = 2) = \frac12$, and let $M_n = \xi_1 \cdots \xi_n$. Show that $(M_n)$ is a martingale. Where does $M_n$ converge almost surely? Is the martingale uniformly integrable?
4. Let $B$ be a Brownian motion with $B_0 = 0$ and its own filtration $(\mathcal{F}_t)$. Find $\operatorname{Var}(B_1 + B_2)$ and $\mathbb{E}[B_2^2 \mid \mathcal{F}_1]$. Which constant $c$ makes $B_t^2 - ct$ a martingale?

## Gaussian processes and Brownian paths

5. Let $X_t = B_t - tB_1$ for $0 \le t \le 1$. Find $\operatorname{Var}(X_t)$ and $\operatorname{Cov}(X_s, X_t)$ for $s \le t$. What is the name of this process?
6. Find $\mathbb{E}\big[(B_t - B_s)^4\big]$. What order of Hölder continuity does the theorem of Kolmogorov and Chentsov give with this moment? What order does it give if you use all the moments $\mathbb{E}\big[\lvert B_t - B_s \rvert^{2m}\big]$?
7. Let $Q_n = \sum_{k=1}^{n} \big(B_{k/n} - B_{(k-1)/n}\big)^2$. Find the mean and the variance of $Q_n$. Show that $Q_{2^j} \to 1$ almost surely as $j \to \infty$.

## Stopping and hitting

8. A Brownian motion starts at 0 and stops at the first time $\tau$ at which it reaches $-1$ or $2$. Find $\mathbb{P}(B_\tau = 2)$ and $\mathbb{E}[\tau]$. Which theorem lets you use the martingales at the time $\tau$?
9. Use the reflection principle to find $\mathbb{P}\big(\max_{0 \le s \le 1} B_s \ge 1\big)$ to four places.
10. A Brownian motion in $\mathbb{R}^3$ starts at a point $x$ with $\lvert x \rvert = 2$. Find the probability that it ever reaches the closed unit ball. Which harmonic function gives the answer? Find the mean exit time from the ball of radius 3 about 0 for the same start.

## Hilbert spaces

11. In $L^2[0, 1]$, find the orthogonal projection of $t^2$ onto the span of $1$ and $t$, and the squared distance from $t^2$ to this span.
12. Let $\varphi(f) = \int_0^{1/2} f(t)\,dt$ on $L^2[0, 1]$. Find the norm of $\varphi$ and the function $g$ with $\varphi(f) = \langle f, g \rangle$ for all $f$. Name the theorem.
13. The functions $e_k(t) = \sqrt{2}\sin(k\pi t)$, $k = 1, 2, \ldots$, are an orthonormal basis of $L^2[0, 1]$. Find the coefficients of the constant function 1, and use Parseval's identity to find $\sum_{k \text{ odd}} \frac{1}{k^2}$.

## Measure

14. Let $\varphi$ be the standard normal density. Show that $\frac{d}{d\theta}\int_{\mathbb{R}} e^{\theta x}\varphi(x)\,dx = \theta e^{\theta^2/2}$, and say which theorem lets you differentiate under the integral sign.
15. Let $f_n \to f$ in $L^2$ of a probability space. What can you say about almost sure convergence? Give an example in $L^2[0, 1]$ in which $f_n \to 0$ in $L^2$ but $f_n(t)$ converges for no $t$.
