---
title: Explicit bounds
---

@thm:dbak-quantitative promises a constant $C$. To solve an equation we need its value. Three theorems are in daily use. We state them without proof. The two general ones have the same shape:
$$ \log\lvert\Lambda\rvert > -C(n, d) \cdot h_1 \cdots h_n \cdot \log B . $$ {#eq:dbak-shape}
Here $d$ is the degree of the field, $h_i$ is a modified height of $\alpha_i$, and $B$ bounds the integer coefficients. The heights come in as factors. The coefficients come in only through $\log B$, and so an unknown exponent can be bounded.

::: theorem thm:dbak-baker-wustholz (Baker and Wüstholz, stated) {lean="none: not in the pinned Mathlib"}
Let $\alpha_1, \dots, \alpha_n$ be algebraic numbers different from $0$ and $1$ with fixed logarithms, and let $d$ be the degree of $\mathbb{Q}(\alpha_1, \dots, \alpha_n)$. Let $b_1, \dots, b_n$ be integers with $\lvert b_i\rvert \leq B$, where $B \geq 3$. If $\Lambda = b_1\log\alpha_1 + \dots + b_n\log\alpha_n$ is not $0$, then
$$ \log\lvert\Lambda\rvert > -18(n+1)!\,n^{n+1}(32d)^{n+2}\log(2nd) \cdot h'(\alpha_1)\cdots h'(\alpha_n) \cdot \log B , $$ {#eq:dbak-baker-wustholz}
where $h'(\alpha) = \max\bigl(h(\alpha), \frac1d\lvert\log\alpha\rvert, \frac1d\bigr)$.
:::

This is the **Baker-Wüstholz theorem** of 1993 [@bakerwustholz1993], a little simplified. The number $\log\alpha$ in $h'$ is the fixed logarithm.

::: theorem thm:dbak-matveev (Matveev, stated) {lean="none: not in the pinned Mathlib"}
Let $K \subset \mathbb{R}$ be a real number field of degree $d$, and let $\alpha_1, \dots, \alpha_n \in K$ be positive. Let $b_1, \dots, b_n$ be integers that are not all $0$, with $\lvert b_i\rvert \leq B$, and let $\Gamma = \alpha_1^{b_1}\cdots\alpha_n^{b_n} - 1$. Take real numbers $A_i \geq \max\bigl(d\,h(\alpha_i), \lvert\log\alpha_i\rvert, 0.16\bigr)$ with the real logarithm. If $\Gamma \neq 0$, then
$$ \log\lvert\Gamma\rvert > -1.4 \cdot 30^{n+3} \cdot n^{4.5} \cdot d^2(1 + \log d)(1 + \log B) \cdot A_1 \cdots A_n . $$ {#eq:dbak-matveev}
:::

**Matveev's theorem** is from the year 2000 [@matveev2000]. The form above is a corollary that Bugeaud, Mignotte and Siksek took from his paper for their work on Fibonacci numbers [@bugeaudmignottesiksek2006, Theorem 9.4]. The numbers $A_i$ contain the factor $d$, and $h'$ does not. For $\Gamma$ near $0$ the number $\Lambda = b_1\log\alpha_1 + \dots + b_n\log\alpha_n$ satisfies $e^\Lambda = 1 + \Gamma$. So bounds for $\Gamma$ and for $\Lambda$ are the same up to a factor near $1$. For a complex field there is a similar bound with a larger constant.

For two logarithms a different method, with the interpolation determinants of Chapter 5, gives a much smaller constant. The price is the square of $\log B$.

::: theorem thm:dbak-two-logs (Laurent, Mignotte and Nesterenko, stated) {lean="none: not in the pinned Mathlib"}
Let $\alpha_1, \alpha_2$ be real positive algebraic numbers that are multiplicatively independent, and let $d = [\mathbb{Q}(\alpha_1, \alpha_2) : \mathbb{Q}]$. Let $a_i \geq \max\bigl(h(\alpha_i), \frac1d\lvert\log\alpha_i\rvert, \frac1d\bigr)$ for $i = 1, 2$, let $b_1, b_2$ be positive integers, $b' = \frac{b_1}{d\,a_2} + \frac{b_2}{d\,a_1}$ and $\Lambda = b_2\log\alpha_2 - b_1\log\alpha_1$. Then
$$ \log\lvert\Lambda\rvert \geq -24.34\,d^4\Bigl(\max\bigl(\log b' + 0.14, \tfrac{21}d, \tfrac12\bigr)\Bigr)^2a_1a_2 . $$ {#eq:dbak-two-logs}
:::

This is Corollary 2 of the paper [@laurentmignottenesterenko1995]. The independence means that $\alpha_1^{b_1} \neq \alpha_2^{b_2}$ for integers that are not both $0$, so $\Lambda \neq 0$ is automatic.

::: example ex:dbak-three-constants (Powers of 2 and 3 again)
Let $\Lambda = a\log2 - b\log3$ with positive integers and $B = \max(a, b)$. Here $n = 2$ and $d = 1$. The heights are $\log2$ and $\log3$. In @eq:dbak-baker-wustholz and @eq:dbak-two-logs the first one must be replaced by $1$. We get
$$ \begin{aligned} \log\lvert\Lambda\rvert &> -1.38 \cdot 10^9 \cdot \log B &&\text{(Baker and Wüstholz)}, \\ \log\lvert\Gamma\rvert &> -5.87 \cdot 10^8 \cdot (1 + \log B) &&\text{(Matveev)}, \\ \log\lvert\Lambda\rvert &\geq -26.8\max(\log b' + 0.14, 21)^2 &&\text{(two logarithms)} . \end{aligned} $$
The third one is better for all $B$ that occur in practice. How far are they from the truth? For $(1054, 665)$ the third bound is $\lvert\Lambda\rvert \geq e^{-11793}$, and the value is $e^{-10.04}$. The first bound of @sec:dbak-opening is $e^{-731}$ there, so it is better. With the best $a$ for each $b$, it becomes worse from $b = 10734$ on.
:::

So the theorems say nothing useful for small numbers. They bound the solutions of an equation by an explicit huge number, and a computation must find the solutions below it. The next section does this. For the history of the constants see [@bakerwustholz2007] and [@bugeaud2018]. Yu has $p$-adic theorems of the same type [@yu2007].

::: pitfall pit:dbak-hypotheses (Before you use a bound)
Prove separately that $\Lambda \neq 0$ or $\Gamma \neq 0$. Take for $d$ the degree of a field that contains *all* $\alpha_i$, and for $B$ a bound for *every* exponent.
:::

::: check chk:dbak-explicit
1. In @thm:dbak-matveev let $n$ and $d$ be fixed. By what factor does the bound for $\log\lvert\Gamma\rvert$ change if $B$ is replaced by $B^2$?
2. Which $A_i$ belongs to $\alpha = 1.1$ in $K = \mathbb{Q}$?
3. Why can @thm:dbak-two-logs not be used with $\alpha_1 = 2$ and $\alpha_2 = 8$?
:::
