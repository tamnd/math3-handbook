---
title: Several places at the same time
---

## Three wishes for one number

Is there a rational number $x$ that satisfies the following three conditions?
$$ \lvert x - 1 \rvert_2 \leq \tfrac18 , \qquad \lvert x - 2 \rvert_3 \leq \tfrac19 , \qquad \lvert x - \tfrac12 \rvert_\infty < \tfrac{1}{100} . $$ {#eq:labs-three-wishes}
The first two are congruences: $x \equiv 1 \pmod 8$ and $x \equiv 2 \pmod 9$. The Chinese remainder theorem gives $x \equiv 65 \pmod{72}$. But no integer is near $\frac12$. A fraction is needed, and its denominator must not disturb the congruences.

::: example ex:labs-2657 (The number $\frac{2657}{5329}$)
Since $73 \equiv 1 \pmod{72}$, also $73^2 = 5329 \equiv 1 \pmod{72}$. So if $m \equiv 65 \pmod{72}$, then $x = \frac{m}{5329}$ satisfies both congruences. These fractions have the distance $\frac{72}{5329} \approx 0.0135$ from one to the next. Hence one of them is within $0.0068$ of $\frac12$. We need $m \equiv 65 \pmod{72}$ near $\frac{5329}{2} = 2664.5$, and $m = 65 + 36 \cdot 72 = 2657$ is such a number. We check:
$$ 2657 = 8 \cdot 332 + 1 , \quad 5329 = 8 \cdot 666 + 1 , \quad 2657 = 9 \cdot 295 + 2 , \quad 5329 = 9 \cdot 592 + 1 , $$
and $\frac{2657}{5329} = 0.49859\dots$ is less than $0.0015$ away from $\frac12$.
:::

::: figure fig:labs-approximation {fig=t5-labs-approximation width=0.95}
The three conditions for $x = \frac{2657}{5329}$. Top: the classes modulo $8$, with the class of $1$ filled. Middle: the classes modulo $9$, with the class of $2$ filled. Bottom: the real interval from $0.49$ to $0.51$ with the fractions $\frac{m}{5329}$, $m \equiv 65 \pmod{72}$. The number $x$ is the filled point.
:::

@fig:labs-approximation shows the three conditions in one picture. The number $\frac{2657}{5329}$ is near $1$, near $2$ and near $\frac12$, each time for another place. We now show that such a number exists for every field, for each finite set of different places, and for every accuracy.

## An element that separates places

We look first for an element that is large at one place and small at the others. For $\mathbb{Q}$ and the places $\infty, 2, 3$ the numbers $6$, $\frac32$ and $\frac43$ do this. For example, $\frac32$ has the $2$-adic size $2$, but it is large on the real line too. So we take $\frac{3}{10}$, with the sizes $\lvert \frac{3}{10} \rvert_2 = 2$, $\lvert \frac{3}{10} \rvert_3 = \frac13$ and $\lvert \frac{3}{10} \rvert_\infty = 0.3$. In general the following limit helps.

Let $x \in K$ with $\lvert x \rvert \neq 1$. Then $x^m \neq -1$ for all $m \geq 1$, and for $m \to \infty$
$$ \frac{x^m}{1 + x^m} \to \begin{cases} 0 & \text{if } \lvert x \rvert < 1 , \\ 1 & \text{if } \lvert x \rvert > 1 . \end{cases} $$ {#eq:labs-switch}
In the first case the size is at most $\frac{\lvert x \rvert^m}{1 - \lvert x \rvert^m}$, and this converges to $0$. In the second case we write the quotient as $1 - \frac{y^m}{1 + y^m}$ with $y = x^{-1}$. So the function is a switch between $0$ and $1$.

::: lemma lem:labs-separate (An element for one place)
Let $\lvert x \rvert_1, \dots, \lvert x \rvert_n$ be nontrivial absolute values on a field $K$, no two of them equivalent. Then there is $a \in K$ with $\lvert a \rvert_1 > 1$ and $\lvert a \rvert_i < 1$ for $i = 2, \dots, n$.
:::

::: proof
We use induction on $n$. For $n = 1$ the absolute value is nontrivial, so an element of size larger than $1$ exists.

Let $n = 2$. The two absolute values are not equivalent. So part 3 of @prop:padl-equivalent fails, in both directions. There are $x, y \in K$ with
$$ \lvert x \rvert_1 < 1 , \quad \lvert x \rvert_2 \geq 1 , \qquad \lvert y \rvert_2 < 1 , \quad \lvert y \rvert_1 \geq 1 . $$
Then $x \neq 0$, and $a = \frac yx$ has $\lvert a \rvert_1 > 1$ and $\lvert a \rvert_2 < 1$.

Let $n \geq 3$. By induction there is $a$ with $\lvert a \rvert_1 > 1$ and $\lvert a \rvert_i < 1$ for $2 \leq i \leq n - 1$. By the case $n = 2$ there is $b$ with $\lvert b \rvert_1 > 1$ and $\lvert b \rvert_n < 1$.

If $\lvert a \rvert_n \leq 1$, we take $a^mb$. Its size at the first place is larger than $1$, and at the last place it is at most $\lvert b \rvert_n < 1$. At the places $2, \dots, n - 1$ it converges to $0$ for $m \to \infty$, so a large $m$ is good.

If $\lvert a \rvert_n > 1$, we take $c_m = \frac{a^m}{1 + a^m}\,b$. By @eq:labs-switch the first factor converges to $1$ at the places $1$ and $n$, and to $0$ at the others. So $\lvert c_m \rvert_1 \to \lvert b \rvert_1 > 1$, $\lvert c_m \rvert_n \to \lvert b \rvert_n < 1$, and $\lvert c_m \rvert_i \to 0$ for $2 \leq i \leq n - 1$. Again a large $m$ is good.
:::

## The theorem

::: theorem thm:labs-weak-approximation (Weak approximation)
Let $K$ be a field, let $\lvert x \rvert_1, \dots, \lvert x \rvert_n$ be nontrivial absolute values on $K$, no two of them equivalent, and let $a_1, \dots, a_n \in K$. For each $\varepsilon > 0$ there is $x \in K$ with
$$ \lvert x - a_i \rvert_i < \varepsilon \quad \text{for } i = 1, \dots, n . $$ {#eq:labs-weak-approximation}
:::

This is the **weak approximation theorem**. The plan of the proof is that of the Chinese remainder theorem. We look for elements $u_i$ that are near $1$ at the place $i$ and near $0$ at all other places. Then $\sum_i a_iu_i$ is the answer.

::: proof
For each $i$ the lemma gives $b_i \in K$ with $\lvert b_i \rvert_i > 1$ and $\lvert b_i \rvert_j < 1$ for all $j \neq i$. For $m \geq 1$ let
$$ u_{i, m} = \frac{b_i^m}{1 + b_i^m} , \qquad x_m = a_1u_{1, m} + \dots + a_nu_{n, m} . $$
The denominators are not $0$, since $\lvert b_i \rvert_i > 1$. By @eq:labs-switch, $u_{i, m} \to 1$ at the place $i$ and $u_{i, m} \to 0$ at each place $j \neq i$. At the place $i$ we have
$$ \lvert x_m - a_i \rvert_i \leq \lvert a_i \rvert_i \lvert u_{i, m} - 1 \rvert_i + \sum_{j \neq i} \lvert a_j \rvert_i \lvert u_{j, m} \rvert_i , $$
and the right side converges to $0$ for $m \to \infty$. There are finitely many places, so one large $m$ gives @eq:labs-weak-approximation for all of them.
:::

The proof used no property of the places except that they are different. It treats a real place and a prime in the same way.

::: corollary cor:labs-dense (The field is dense in the product)
Let $v_1, \dots, v_n$ be different places of $K$, with the completions $K_1, \dots, K_n$. Then the image of $K$ under $x \mapsto (x, \dots, x)$ is dense in $K_1 \times \dots \times K_n$.
:::

::: proof
Let $(y_1, \dots, y_n)$ be in the product and $\varepsilon > 0$. Since $K$ is dense in $K_i$, there are $a_i \in K$ with $\lvert y_i - a_i \rvert_i < \frac{\varepsilon}{2}$. The theorem gives $x \in K$ with $\lvert x - a_i \rvert_i < \frac{\varepsilon}{2}$ for all $i$, and then $\lvert x - y_i \rvert_i < \varepsilon$.
:::

For $\mathbb{Q}$ this is @exr:padl-density, proved there with congruences. The corollary answers the second question of @sec:labs-opening. The sizes at finitely many places are independent, because $\lvert x \rvert_i$ can be brought near each given size. The product formula is no contradiction. It speaks about all places, and the places that we do not control pay the bill. In our example, $73$ is such a place: $\lvert \frac{2657}{5329} \rvert_{73} = 73^2$.

::: pitfall pit:labs-infinitely-many (Only finitely many places, and all different)
For infinitely many places the theorem is false. No rational number $x$ has $\lvert x - \frac 1p \rvert_p < 1$ for all primes $p$, because $x$ has only finitely many primes in its denominator. It is also false for two equivalent absolute values: nothing is near $0$ for $\lvert x \rvert_5$ and near $1$ for $\lvert x \rvert_5^2$.
:::

## Comparison with the Chinese remainder theorem

Let $A$ be a Dedekind domain, for example $\mathbb{Z}$ or $k[t]$, and let $K$ be its field of fractions. Each nonzero prime $\mathfrak{p}$ of $A$ gives a place of $K$, with the valuation $v_{\mathfrak{p}}$. For these places @prop:dede-crt solves the same problem: there is $x$ with $x \equiv a_i \pmod{\mathfrak{p}_i^{n_i}}$ for given $a_i \in A$.

The two theorems are not the same. The solution of @prop:dede-crt lies in $A$, so it is also integral at all primes that are not in the list. Weak approximation does not promise this. For the primes of $A$ it says less. On the other hand it allows places that do not come from $A$, like the real place of $\mathbb{Q}$. There it says more. We cannot have both: an $x \in \mathbb{Z}$ with $\lvert x - \frac12 \rvert_\infty < \frac{1}{100}$ does not exist.

The word "weak" points to this gap. Strong approximation asks for a solution that is integral at all places outside of the list except one place that we may choose. For the numbers $\frac{2657}{73^2}$ the free place is $73$. T6 proves such a theorem for number fields.

::: check chk:labs-approximation
1. Find $a \in \mathbb{Q}$ with $\lvert a \rvert_3 > 1$, $\lvert a \rvert_2 < 1$ and $\lvert a \rvert_\infty < 1$.
2. Is there $x \in \mathbb{Q}$ with $\lvert x \rvert_2 = 8$, $\lvert x \rvert_3 = \frac19$ and $\lvert x - 100 \rvert_\infty < 10^{-6}$? Use the theorem, not a computation.
3. Where does the proof of @lem:labs-separate use that the absolute values are nontrivial?
:::
