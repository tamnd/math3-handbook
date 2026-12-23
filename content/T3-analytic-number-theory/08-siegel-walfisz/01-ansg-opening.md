---
title: Modulus and range
---

## One modulus with a small L-value

The character $\chi_{-163}$ was the dangerous one in Chapter 6, because $L(1, \chi_{-163})$ is small. We look at all $162$ classes modulo $163$. The fair share of a class in $\psi(x)$ is $\frac{x}{162}$. The table shows the least and the largest value of $\psi(x; 163, a)$ over the classes, and the largest distance from the share.

| $x$ | share | least | largest | largest distance | the same, divided by the share |
|---|---|---|---|---|---|
| $10^3$ | $6.17$ | $0$ | $14.30$ | $8.13$ | $1.32$ |
| $10^4$ | $61.73$ | $32.43$ | $96.83$ | $35.10$ | $0.569$ |
| $10^5$ | $617.28$ | $525.19$ | $739.16$ | $121.87$ | $0.197$ |
| $10^6$ | $6172.84$ | $5768.02$ | $6498.82$ | $404.82$ | $0.0656$ |

At $x = 1000$ there are $28$ classes without any prime power, because there are only $193$ prime powers for $162$ classes. At $x = 10^6$ all classes are within $7$ percent of the share. The largest distance grows about like $\sqrt x$, but the share grows like $x$. So the classes become equal, and for this modulus they do it early.

@thm:anpr-prime-number proves $\psi(x; q, a) \sim \frac{x}{\varphi(q)}$ for every fixed $q$. It gives no $x$ from which on the classes are nearly equal. Such an $x$ depends on $q$, and the question of this chapter is how.

## Four ranges

There are $\varphi(q)$ classes. If $\varphi(q) > \pi(x) + \sqrt x$, some of them have no prime power up to $x$. So the equal share needs at least $q < x$, and the theorems stop much earlier.

- *A fixed modulus.* This is Chapter 5.
- *A power of the logarithm.* For $q \le (\log x)^A$ with a fixed $A$ the theorem of Siegel and Walfisz gives the equal share for every class and every modulus. This is the main theorem of the chapter.
- *Up to $e^{c \sqrt{\log x}}$.* Here the proof works for all moduli, except perhaps for the multiples of one number.
- *Almost up to $\sqrt x$.* The generalized Riemann hypothesis gives the error $O(\sqrt x \log^2 x)$ for all $q \le x$ (@cor:anxf-grh-progressions). The share $\frac{x}{\varphi(q)}$ is larger than this for $q$ up to about $\frac{\sqrt x}{\log^2 x}$.

::: figure fig:ansg-ranges {fig=t3-ansg-ranges width=0.9}
How large the modulus $q$ may be, with logarithmic scales for $\log x$ and $\log q$: the line $q = x$ (solid), $q = \sqrt x$ (dashed), $q = e^{\sqrt{\log x}}$ (dash and dot) and $q = \log^2 x$ (dotted). A fixed modulus is a horizontal line.
:::

For $x = 10^{10}$ the four functions of @fig:ansg-ranges are $10^{10}$, $10^5$, $121$ and $530$. So here $\log^2 x$ is larger than $e^{\sqrt{\log x}}$. The order changes only at $x \approx 10^{32}$. These theorems speak about large $x$.

## Where the difficulty sits

By the explicit formula of Chapter 7, each zero of an L-function modulo $q$ adds a wave to $\psi(x; q, a)$. The classical zero-free region controls all zeros but one. A real zero $\beta_1$ of a real character would add a term of the size $\frac{x^{\beta_1}}{\varphi(q)}$, almost as large as the share itself. So we need an upper bound for $\beta_1$.

Section 5.4 gives $L(1, \chi) \ge \frac{c}{\sqrt q \log q}$, and in Chapter 6 this led to $\beta_1 \le 1 - \frac{c_1}{\sqrt q \log^3 q}$. How far does this go? The term $x^{\beta_1 - 1}$ is small only if $(1 - \beta_1) \log x$ is large. With this bound that means $\sqrt q \log^3 q$ is much smaller than $\log x$. So $q$ can go up to a power $(\log x)^A$ with $A < 2$, and no further. For larger $A$ we need a bound for $L(1, \chi)$ that is better than each power $q^{-\varepsilon}$. This is Siegel's theorem.

::: check chk:ansg-opening
1. Let $x = 10^{100}$. Compute $\log^2 x$ and $e^{\sqrt{\log x}}$.
2. Why can $\psi(x; q, a) \sim \frac{x}{\varphi(q)}$ not hold for $q = x$?
:::
