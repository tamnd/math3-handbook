---
title: Families closed under unions
---

## The conjecture

::: definition def:sunf-union-closed (Union-closed family)
A family $\mathcal{F}$ is a **union-closed family** if $A \cup B \in \mathcal{F}$ for all $A, B \in \mathcal{F}$. The *frequency* of a point $i$ in a finite nonempty family $\mathcal{F}$ is the share of the members of $\mathcal{F}$ that contain $i$.
:::

The [[power-set]] $\mathcal{P}([n])$ is union-closed, and every point has the frequency $\frac 12$. The family $\emptyset$, $\{1\}$, $\{1, 2\}$ is union-closed too. There the point 1 has the frequency $\frac 23$, and the point 2 has the frequency $\frac 13$. Each finite list of sets generates a union-closed family: take all unions of one or more of them. @fig:sunf-union-closed shows an example.

::: figure fig:sunf-union-closed {fig=d7-sunf-union-closed width=1}
The family of $\emptyset$ and all unions of the sets $12$, $23$ and $34$. It has seven members. A line goes from a set up to the next larger ones. The numbers on the right are the frequencies: the points 2 and 3 lie in five of the seven members.
:::

::: remark rem:sunf-frankl (The conjecture of Frankl)
The **union-closed sets conjecture** says that in each finite union-closed family with at least one nonempty member some point has a frequency of at least $\frac 12$. P. Frankl asked this in 1979, and it is open. The power sets show that $\frac 12$ would be best possible. The family $\{\emptyset\}$ must be excluded, because it has no point at all.
:::

The conjecture is known for many special families [@bruhnschaudt2015]. If some member has one or two points, then one of them has a frequency of at least $\frac 12$ (@exr:sunf-small-member). But for general families no constant bound was known for more than forty years. In November 2022 J. Gilmer proved the first one, with the constant $0.01$ [@gilmer2022]. His idea is short. Take two independent random members $A$ and $B$. If every point has a small frequency, then the union $A \cup B$ has more entropy than $A$. But $A \cup B$ is a random member of the same family, and a uniform random member has the largest possible entropy.

Within days several authors found the best constant that this argument gives [@chaselovett2022; @alweisshuang2024]. It is
$$ \psi = \frac{3 - \sqrt 5}{2} = 0.38196\ldots $$ {#eq:sunf-psi}

## An inequality in one variable

Let $\varphi = \frac{1 + \sqrt 5}{2} = 1.618\ldots$ be the golden ratio, and $\lambda = \frac 1\varphi = \varphi - 1 = 0.618\ldots$ From $\varphi^2 = \varphi + 1$ we get
$$ \psi = 2 - \varphi = 1 - \lambda = \lambda^2 . $$ {#eq:sunf-golden}

If a point is missing from $A$ with probability $x$, independently of all other points, then it is missing from $A \cup B$ with probability $x^2$. So we compare $h(x^2)$ with $h(x)$.

::: lemma lem:sunf-entropy-inequality (The entropy of a square)
For $0 \le x \le 1$ we have $h(x^2) \ge \varphi \, x \, h(x)$. Equality holds exactly for $x = 0$, $x = \lambda$ and $x = 1$.
:::

@fig:sunf-inequality shows the quotient of the two sides. It has the value $\varphi$ only at one point, and there the graph touches the line. So the inequality has no room at $\lambda$, and a proof with rough estimates cannot work. We count zeros of derivatives.

::: figure fig:sunf-inequality {fig=d7-sunf-inequality width=1}
The quotient $\frac{h(x^2)}{x \, h(x)}$ for $0 < x < 1$. It tends to 2 at both ends, and its smallest value is $\varphi$, at $x = \lambda = \frac 1\varphi$.
:::

::: proof
Plan: multiply the difference of the two sides by $\ln 2$ and call it $g$. It has double zeros at $0$ and $\lambda$ and a zero at 1. One more zero would force three zeros of $g'''$ by Rolle's theorem, but $g'''$ has only two.

*Step 1, the derivatives.* Let $g(x) = \ln 2 \cdot \big( h(x^2) - \varphi x \, h(x) \big)$ on $[0, 1]$. It is continuous, with $g(0) = g(1) = 0$. For $0 < x < 1$ we write $\ln(1 - x^2) = \ln(1-x) + \ln(1+x)$ and use $2 - \varphi = \psi$ and $1 + x - \varphi x = 1 - \lambda x$. Then
$$ g(x) = -\psi x^2 \ln x - (1-x)(1 - \lambda x) \ln(1-x) - (1 - x^2) \ln(1+x) . $$ {#eq:sunf-g}
In the derivative the terms without a logarithm are $-\psi x + (1 - \lambda x) - (1 - x) = (1 - \psi - \lambda) x = 0$. Since $1 + \lambda = \varphi$,
$$ g'(x) = -2 \psi x \ln x + (\varphi - 2 \lambda x) \ln(1-x) + 2x \ln(1+x) . $$ {#eq:sunf-g-one}
Two more derivatives, with $\varphi - 2\lambda = \psi$, give
$$ g'''(x) = -\frac{2\psi}{x} + \frac{2\lambda}{1-x} - \frac{\psi}{(1-x)^2} + \frac{4 + 2x}{(1+x)^2} . $$
Multiply by $x (1-x)^2 (1+x)^2$, which is positive on $(0, 1)$, and use @eq:sunf-golden. The result is the polynomial
$$ N(x) = -2\psi + 3 \varphi x - 4x^2 - \varphi x^3 . $$
On $(0, 1)$ we have $N''(x) = -8 - 6 \varphi x < 0$, so $N$ is strictly concave. Its values are $N(0) = -2\psi < 0$, $N(\frac 12) = 0.46\ldots > 0$ and $N(1) = 4\varphi - 8 < 0$. So $N$, and with it $g'''$, has exactly two zeros in $(0, 1)$.

*Step 2, the known zeros.* By @eq:sunf-golden, $h(\lambda^2) = h(1 - \lambda) = h(\lambda)$, and $\varphi \lambda = 1$. So $g(\lambda) = 0$. We put $\ln(1 - \lambda) = 2 \ln \lambda$ and $\ln(1 + \lambda) = \ln \varphi = -\ln \lambda$ into @eq:sunf-g-one. This gives
$$ g'(\lambda) = \big( -2 \psi \lambda + 2 \varphi - 4 \lambda^2 - 2 \lambda \big) \ln \lambda = 0 , $$
since $\psi \lambda + \lambda = (3 - \varphi) \lambda = 3\lambda - 1 = 3\varphi - 4$ and $\varphi - 2 \lambda^2 = \varphi - 2(2 - \varphi) = 3\varphi - 4$. Also $g'(x) \to 0$ for $x \to 0$. So $g$ has the one-sided derivative $g'(0) = 0$, and $g'$ is continuous on $[0, 1)$.

*Step 3, near the ends.* For $x \to 0$ the last two terms of @eq:sunf-g are $x + (\frac 12 - \varphi) x^2 + O(x^3)$ and $-x + \frac 12 x^2 + O(x^3)$. So $g(x) = x^2 \big( \psi \ln \frac 1x - \lambda + O(x) \big)$, and this is positive for all small $x > 0$. For $x = 1 - s$ with $s \to 0$ the first and the third term of @eq:sunf-g are $O(s)$, and the second one is $s (\psi + \lambda s) \ln \frac 1s$. So $g(1 - s) = s \big( \psi \ln \frac 1s + O(1) \big)$ is positive for all small $s > 0$.

*Step 4, no other zero.* Suppose that $g(x_0) \le 0$ for some $x_0 \ne \lambda$ in $(0, 1)$. If $x_0 < \lambda$, then $g$ has a zero in $(0, x_0]$, since it is positive near 0. If $x_0 > \lambda$, then it has a zero in $[x_0, 1)$, since it is positive near 1. So $g$ has at least four zeros in $[0, 1]$: the points $0$, $\lambda$, 1 and a new one. By Rolle's theorem $g'$ has a zero strictly between every two neighbors of them, and it also vanishes at $0$ and at $\lambda$. This makes five zeros of $g'$ in $[0, 1)$. Then $g''$ has at least four zeros in $(0, 1)$, and $g'''$ has at least three. This contradicts Step 1. So $g > 0$ on $(0, 1)$ except at $\lambda$.
:::

## Two variables

::: lemma lem:sunf-two-variables (The entropy of a product)
For all $x, y \in [0, 1]$
$$ h(xy) \ge \frac{\varphi}{2} \big( x \, h(y) + y \, h(x) \big) . $$ {#eq:sunf-two-variables}
:::

::: proof
If $x = 0$ or $y = 0$, then both sides are 0. Let $x, y > 0$. For $t \ge 0$ let $f(t) = e^t \, h(e^{-t})$. We write $x = e^{-s}$ and $y = e^{-t}$ with $s, t \ge 0$ and divide @eq:sunf-two-variables by $xy$. It becomes
$$ f(s + t) \ge \frac{\varphi}{2} \big( f(s) + f(t) \big) . $$

First we show that $f$ is concave. For $t > 0$ the series $-\ln(1 - e^{-t}) = \sum_{j \ge 1} \frac 1j e^{-jt}$ gives
$$ \ln 2 \cdot f(t) = t + (e^t - 1) \sum_{j \ge 1} \frac{e^{-jt}}{j} = t + 1 - \sum_{j \ge 1} \frac{e^{-jt}}{j(j+1)} , $$
because $e^{-(j-1)t}$ has the coefficient $\frac 1j$ in the first product, and $e^{-jt}$ has $\frac{1}{j+1} - \frac 1j$ in total. For $t = 0$ the right side is $1 - 1 = 0 = f(0)$. Each function $-e^{-jt}$ is concave, so $f$ is concave on $[0, \infty)$.

Now let $u = \frac{s+t}{2}$. @lem:sunf-entropy-inequality for $e^{-u}$, divided by $e^{-2u}$, says $f(2u) \ge \varphi f(u)$. By concavity $f(u) \ge \frac 12 (f(s) + f(t))$. The two steps together are the claim.
:::

## A constant for all families

::: theorem thm:sunf-gilmer (Gilmer's method with the constant ψ)
Let $\mathcal{F}$ be a finite union-closed family of finite sets with at least one nonempty member. Then some point lies in at least $\psi \, \lvert \mathcal{F} \rvert$ members of $\mathcal{F}$, where $\psi = \frac{3 - \sqrt 5}{2} = 0.38196\ldots$
:::

::: proof
Plan: suppose that all frequencies are smaller than $\psi$. Uncover a random union point by point. In each step it has at least as much entropy as a single random member, and in some step more. This contradicts rule 1.

We name the points of the union of all members $1, \dots, n$, with $n \ge 1$. If $\mathcal{F}$ has only one member, then this member is not empty, and its points have the frequency 1. So let $\lvert \mathcal{F} \rvert \ge 2$, and suppose that every point $i$ has a frequency $p_i < \psi$.

*Step 1, the random sets.* Let $A$ and $B$ be independent uniform random members of $\mathcal{F}$, and let $U = A \cup B$. Let $A_i = 1$ if $i \in A$ and $A_i = 0$ otherwise, and let $A_{<i} = (A_1, \dots, A_{i-1})$. In the same way define $B_i$, $B_{<i}$, $U_i$ and $U_{<i}$. The list $U_{<i}$ is a function of the pair $(A_{<i}, B_{<i})$. By the chain rule and rule 4,
$$ H(U) = \sum_{i=1}^n H(U_i \mid U_{<i}) \ge \sum_{i=1}^n H(U_i \mid A_{<i}, B_{<i}) . $$ {#eq:sunf-union-chain}

*Step 2, one point.* Fix $i$. For each value $\alpha$ of $A_{<i}$ with positive probability let $q(\alpha) = \mathbb{P}(A_i = 0 \mid A_{<i} = \alpha)$. Since $B$ has the same distribution as $A$, also $\mathbb{P}(B_i = 0 \mid B_{<i} = \beta) = q(\beta)$. We have $U_i = 0$ exactly if $A_i = 0$ and $B_i = 0$. The sets $A$ and $B$ are independent, so
$$ \mathbb{P}(U_i = 0 \mid A_{<i} = \alpha, \, B_{<i} = \beta) = q(\alpha) \, q(\beta) . $$
Let $x = q(A_{<i})$ and $y = q(B_{<i})$. These are two independent random numbers in $[0, 1]$ with the same distribution. The last formula and @lem:sunf-two-variables give
$$ H(U_i \mid A_{<i}, B_{<i}) = \mathbb{E}[h(xy)] \ge \frac{\varphi}{2} \, \mathbb{E}\big[ x \, h(y) + y \, h(x) \big] = \varphi \, \mathbb{E}[x] \, \mathbb{E}[h(x)] . $$
The last step uses the independence of $x$ and $y$. Here $\mathbb{E}[x] = \mathbb{P}(A_i = 0) = 1 - p_i$, and $\mathbb{E}[h(x)] = H(A_i \mid A_{<i})$ by the definition of the conditional entropy. So
$$ H(U_i \mid A_{<i}, B_{<i}) \ge \varphi (1 - p_i) \, H(A_i \mid A_{<i}) . $$ {#eq:sunf-one-point}

*Step 3, the sum.* From $p_i < \psi$ we get $\varphi (1 - p_i) > \varphi (1 - \psi) = \varphi \lambda = 1$. The numbers $H(A_i \mid A_{<i})$ are at least 0, and their sum is $H(A) = \log_2 \lvert \mathcal{F} \rvert > 0$. So at least one of them is positive, and @eq:sunf-union-chain and @eq:sunf-one-point give
$$ H(U) \ge \sum_{i=1}^n \varphi (1 - p_i) \, H(A_i \mid A_{<i}) > \sum_{i=1}^n H(A_i \mid A_{<i}) = \log_2 \lvert \mathcal{F} \rvert . $$
But $\mathcal{F}$ is union-closed, so all values of $U$ are members of $\mathcal{F}$. By rule 1, $H(U) \le \log_2 \lvert \mathcal{F} \rvert$. This is a contradiction.
:::

The number $\psi$ is irrational, and a frequency is a rational number. So the point of the theorem has a frequency strictly larger than $\psi$.

::: example ex:sunf-hundred (One hundred sets)
In a union-closed family with 100 members the theorem gives a point in at least $38.196\ldots$ of them, so in at least 39. The conjecture says 50. The family $\emptyset, \{1\}, \{1, 2\}$ shows how the entropy moves. The union of two independent random members is $\emptyset$ with probability $\frac 19$, $\{1\}$ with probability $\frac 39$, and $\{1, 2\}$ with probability $\frac 59$. Its entropy is $1.352$, less than $H(A) = 1.585$. So some frequency must be at least $\psi$, and in fact 1 has the frequency $\frac 23$.
:::

::: pitfall pit:sunf-infinite (The family must be finite)
For infinite families the conjecture has no meaning as a statement about shares, and a simple version with "infinitely many" and "all but finitely many" is false. For $k \ge 1$ let $A_k = \{k, k+1, k+2, \dots\}$. The union of two of these sets is the larger one, so the family is union-closed. But each point $i$ lies in only $i$ of the sets, namely in $A_1, \dots, A_i$.
:::

## What is known beyond this

The constant $\psi$ is the limit of this proof, because it also works for families that are only nearly closed under unions, and for them $\psi$ is the truth. Z. Chase and S. Lovett made this precise [@chaselovett2022]. There are families of subsets of $[n]$ in which almost all pairs $A, B$ have $A \cup B$ in the family, and all frequencies are close to $\psi$ (@exr:sunf-nearly-closed). So a better constant needs an argument that does not work for these families.

There are such arguments. The members $A$ and $B$ need not be independent. With a suitable dependence L. Yu got a constant slightly larger than $\psi$, about $0.38234$ [@yu2023]. The step from there to $\frac 12$ is open.

::: check chk:sunf-union-closed
1. The family $\mathcal{F}$ has the members $\{1, 2\}$, $\{3, 4\}$ and $\{1, 2, 3, 4\}$. Is it union-closed? Find all frequencies.
2. Where does the proof of @thm:sunf-gilmer use that $\mathcal{F}$ is union-closed?
3. Let all points have the same frequency $p$ in a finite union-closed family. What does the theorem say about $p$?
:::
