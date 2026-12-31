---
title: The formula of Margulis and Russo
---

Let the two bits of $\{0, 1\}^2$ have different biases: $x_1 = 1$ with probability $p_1$ and $x_2 = 1$ with probability $p_2$, independently. For the OR, $A = \{ x : x \ne 0 \}$,

$$ \mu(A) = 1 - (1 - p_1)(1 - p_2) , \qquad \frac{\partial \mu(A)}{\partial p_1} = 1 - p_2 . $$

The number $1 - p_2$ is the probability that $x_2 = 0$, that is, that coordinate $1$ is a pivotal coordinate for $A$. A small rise of $p_1$ moves some points into $A$, but the change of $x_1$ matters only at such points. @fig:shth-russo shows the level curves of $\mu(A)$ in the square of all $(p_1, p_2)$.

::: figure fig:shth-russo {fig=d9-shth-russo width=0.7}
The level curves $\mu(A) = 0.2$, $0.4$, $0.6$ and $0.8$ of the OR of two bits, in the square of the pairs $(p_1, p_2)$. At the point $(0.3, 0.3)$ the arrow shows the gradient $(1 - p_2, 1 - p_1) = (0.7, 0.7)$ at $0.3$ of its length. Its entries are the probabilities that coordinate $1$ and coordinate $2$ are pivotal coordinates. The dashed diagonal is the line $p_1 = p_2 = p$, on which $\mu(A) = \mu_p(A)$.
:::

For a vector $\mathbf{p} = (p_1, \dots, p_n) \in [0, 1]^n$ let $\mu_{\mathbf{p}}$ be the product measure on $\{0, 1\}^n$ under which $x_i = 1$ with probability $p_i$, independently. This is @eq:corr-product in the language of points. Write $\Pr_{\mathbf{p}}$ for probabilities under it. The next theorem is the **formula of Margulis and Russo**.

::: theorem thm:shth-margulis-russo (The formula of Margulis and Russo) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Let $A \subseteq \{0, 1\}^n$.

1. The function $\mathbf{p} \mapsto \mu_{\mathbf{p}}(A)$ is a polynomial in $p_1, \dots, p_n$ of degree at most $1$ in each $p_i$. For each $i$ and each $\mathbf{p} \in [0, 1]^n$,
$$ \frac{\partial \mu_{\mathbf{p}}(A)}{\partial p_i} = \Pr_{\mathbf{p}}[x^{i \to 1} \in A] - \Pr_{\mathbf{p}}[x^{i \to 0} \in A] . $$
2. If $A$ is an up-set, this partial derivative is $\Pr_{\mathbf{p}}[i \text{ is a pivotal coordinate for } A \text{ at } x] \ge 0$.
3. If $A$ is an up-set, then for $0 \le p \le 1$
$$ \frac{d}{dp} \mu_p(A) = \sum_{i = 1}^n \operatorname{Inf}_i^{(p)}[A] = \mathbf{I}^{(p)}[A] , $$ {#eq:shth-margulis-russo}
where at $p = 0$ and $p = 1$ the derivative is the one-sided derivative from the right and from the left.
:::

::: proof
Part 1. By the definition of the product measure,
$$ \mu_{\mathbf{p}}(A) = \sum_{x \in A} \prod_{j = 1}^n p_j^{x_j} (1 - p_j)^{1 - x_j} , $$
with $0^0 = 1$. Each product has degree at most $1$ in each $p_j$, so the sum is a polynomial of this kind. Fix $i$. The points $x^{i \to 0}$ and $x^{i \to 1}$ do not depend on $x_i$, so the numbers $a = \Pr_{\mathbf{p}}[x^{i \to 0} \in A]$ and $b = \Pr_{\mathbf{p}}[x^{i \to 1} \in A]$ do not depend on $p_i$. Condition on the value of $x_i$. If $x_i = 0$ then $x = x^{i \to 0}$, and if $x_i = 1$ then $x = x^{i \to 1}$. The bit $x_i$ is independent of the others, so

$$ \mu_{\mathbf{p}}(A) = (1 - p_i) \, a + p_i \, b . $$

This holds as an identity of polynomials, so for every $\mathbf{p} \in [0, 1]^n$. Its partial derivative in $p_i$ is $b - a$.

Part 2. Write $b - a = \mathbb{E}_{\mathbf{p}}[1_A(x^{i \to 1}) - 1_A(x^{i \to 0})]$. Since $x^{i \to 0} \le x^{i \to 1}$ and $A$ is an up-set, $x^{i \to 0} \in A$ gives $x^{i \to 1} \in A$. So the difference inside the mean is $0$ or $1$. It is $1$ exactly when one of the two points is in $A$ and the other is not, that is, when $i$ is a pivotal coordinate at $x$.

Part 3. The function $p \mapsto \mu_p(A)$ is the polynomial of part 1 at $p_1 = \dots = p_n = p$. By the chain rule its derivative is the sum of the partial derivatives at $(p, \dots, p)$, which by part 2 is $\sum_i \operatorname{Inf}_i^{(p)}[A]$. A polynomial is differentiable on $\mathbb{R}$, and its restriction to $[0, 1]$ has one-sided derivatives at $0$ and $1$ equal to the derivative of the polynomial there.
:::

At $p = 0$ only the point $0$ has mass, and for a nontrivial up-set $\mathbf{I}^{(0)}[A]$ is the number of $i$ with $e_i \in A$, where $e_i$ has one $1$, at $i$. For the OR this is $n$, the slope of $1 - (1 - p)^n$ at $0$. For a set that is not an up-set the derivative can be negative. The exclusive OR of two bits has $\mu_p = 2p(1 - p)$ and derivative $2 - 4p$, while $\mathbf{I}^{(p)} = 2$ (@exr:shth-signed).

::: example ex:shth-majority (Majority on biased bits)
Let $n = 2m + 1$ and let $A$ be the set of points with at least $m + 1$ ones. Coordinate $i$ is a pivotal coordinate exactly when the other $2m$ bits have $m$ ones. So
$$ \frac{d}{dp} \mu_p(A) = n \binom{2m}{m} \big( p(1 - p) \big)^m . $$
The map $x \mapsto 1 - x$ sends $A$ to its complement and $\mu_p$ to $\mu_{1 - p}$. So $\mu_{1 - p}(A) = 1 - \mu_p(A)$, and $p_c = \frac{1}{2}$. At $p = \frac{1}{2}$ the slope is $n \binom{2m}{m} 4^{-m}$, the total influence of $\mathrm{Maj}_n$ in @eq:infl-majority-total. For $n = 3$, $11$ and $101$ it is $1.5$, $2.707$ and $8.039$. The windows are $W(0.1) = 0.6084$, $0.3646$ and $0.1267$. @fig:shth-majority shows the three curves.
:::

::: figure fig:shth-majority {fig=d9-shth-majority width=0.75}
The probability $\mu_p(A)$ for the majority of $3$, $11$ and $101$ bits, with the dictator $\mu_p = p$ dotted. All curves pass through $(\frac{1}{2}, \frac{1}{2})$. Their slopes there are $1$, $1.5$, $2.707$ and $8.039$, the total influences at $p = \frac{1}{2}$.
:::

## A first bound on every window

The formula turns facts about influences into facts about the curve $\mu_p(A)$. The first fact is the inequality of Poincaré, @cor:shth-influence-fourier. It holds for every set and gives a bound that holds for every up-set. Write $\operatorname{logit}(u) = \ln(u/(1 - u))$ for $0 < u < 1$.

::: corollary cor:shth-window (No up-set is slower than a dictator) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Let $A$ be a nontrivial up-set, and write $\mu(p) = \mu_p(A)$.

1. For $0 < p < 1$, $p(1 - p) \, \mu'(p) \ge \mu(p) (1 - \mu(p))$.
2. The function $p \mapsto \operatorname{logit}(\mu(p)) - \operatorname{logit}(p)$ is nondecreasing on $(0, 1)$.
3. For $0 < s < t < 1$, $\operatorname{logit}(p_t) - \operatorname{logit}(p_s) \le \operatorname{logit}(t) - \operatorname{logit}(s)$. In particular, for $0 < \varepsilon < \frac{1}{2}$,
$$ \operatorname{logit}(p_{1 - \varepsilon}) - \operatorname{logit}(p_\varepsilon) \le 2 \ln \frac{1 - \varepsilon}{\varepsilon} . $$

For the dictator, parts 1 and 3 are equalities, and the function in part 2 is $0$.
:::

::: proof
Part 1. By @thm:shth-margulis-russo, $\mu'(p) = \mathbf{I}^{(p)}[A]$, and @cor:shth-influence-fourier gives $\mu(1 - \mu) \le p(1 - p) \, \mathbf{I}^{(p)}[A]$.

Part 2. On $(0, 1)$ we have $0 < \mu(p) < 1$, since $\mu$ is strictly increasing from $\mu(0) = 0$ to $\mu(1) = 1$. So $\operatorname{logit}(\mu(p))$ is differentiable, with derivative $\mu'/(\mu (1 - \mu))$. By part 1 this is at least $1/(p(1 - p))$, the derivative of $\operatorname{logit}(p)$. So the difference has a derivative $\ge 0$, and by the mean value theorem it is nondecreasing.

Part 3. Apply part 2 at $p_s < p_t$. Since $\mu(p_s) = s$ and $\mu(p_t) = t$, it gives $\operatorname{logit}(s) - \operatorname{logit}(p_s) \le \operatorname{logit}(t) - \operatorname{logit}(p_t)$. For $s = \varepsilon$ and $t = 1 - \varepsilon$, $\operatorname{logit}(1 - \varepsilon) - \operatorname{logit}(\varepsilon) = 2 \ln((1 - \varepsilon)/\varepsilon)$. For the dictator $\mu(p) = p$, and each side equals the other.
:::

On the scale of $\operatorname{logit}(p)$, every nontrivial up-set climbs from $\varepsilon$ to $1 - \varepsilon$ at least as fast as the dictator. With $t = \frac{1}{2}$ and the odds $u/(1 - u)$, part 3 gives

$$ \frac{p_{1 - \varepsilon}}{1 - p_{1 - \varepsilon}} \le \frac{1 - \varepsilon}{\varepsilon} \cdot \frac{p_c}{1 - p_c} , \qquad \frac{p_\varepsilon}{1 - p_\varepsilon} \ge \frac{\varepsilon}{1 - \varepsilon} \cdot \frac{p_c}{1 - p_c} . $$

So for $p_c \le \frac{1}{2}$ the window is at most $p_c$ times a constant that depends only on $\varepsilon$. This is a form of the theorem of Bollobás and Thomason, which Chapter 12 of D4 states for every up-set after @def:kkc-critical.

The bound of @cor:shth-window is exact for the dictator. A better bound needs a reason why $\mathbf{I}^{(p)}[A]$ is large compared with $\mu(1 - \mu)/(p(1 - p))$. For the majority, many coordinates share the work. The next section proves that symmetry forces this.

::: check chk:shth-russo

1. Let $A = \{ x \in \{0, 1\}^3 : x_1 = 1 \text{ or } x_2 = x_3 = 1 \}$. Find $\operatorname{Inf}_i^{(p)}[A]$ for $i = 1, 2, 3$, and check @eq:shth-margulis-russo against $\mu_p(A)$.
2. Where does the proof of part 2 of @thm:shth-margulis-russo use that $A$ is an up-set?
3. Let $A$ be a nontrivial up-set with $p_c = 0.01$. What does @cor:shth-window say about $p_{0.9}$?
:::
