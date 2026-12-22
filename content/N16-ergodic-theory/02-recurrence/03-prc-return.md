---
title: The time of the return
---

How long does a return take? In this section $(X, \mathcal{B}, \mu, T)$ is a system and $\mu(A) > 0$.

## Return times and the induced map

::: definition def:prc-return-time (Return time and induced transformation)
The **return time to a set** $A$ is the function
$$ r_A(x) = \min \{ n \ge 1 : T^n x \in A \} , \qquad x \in X , $$ {#eq:prc-return-time}
with $r_A(x) = \infty$ if there is no such $n$. Let $\mu_A(E) = \mu(A \cap E) / \mu(A)$, a probability measure on $A$. The **induced transformation** of $T$ on $A$ is $T_A x = T^{r_A(x)} x$, for the points $x$ of $A$ with $r_A(x) < \infty$.
:::

The set $\{r_A \le n\}$ is $T^{-1}A \cup \dots \cup T^{-n}A$, so $r_A$ is measurable. By @thm:prc-poincare the points of $A$ that return infinitely often have full measure in $A$, and $T_A$ maps this set into itself. So we can apply $T_A$ again and again.

Does $T_A$ keep the measure $\mu_A$? If $T$ is invertible, the pieces $\{r_A = n\}$ of $A$ have disjoint images under $T^n$ that fill $A$ up to a null set. Without an inverse the images can overlap. So we count the points *before* they enter $A$, not after they leave it. For $n \ge 0$ and $C \subseteq A$ let
$$ E_n(C) = \{ x : T^n x \in C , \; T^j x \notin A \text{ for } 0 \le j < n \} , \qquad E_n = E_n(A) . $$ {#eq:prc-entry-sets}
So $E_n$ is the set of the points that enter $A$ first at the time $n$, where the time $0$ counts. The sets $E_0 = A, E_1, E_2, \dots$ are pairwise disjoint, and $E_0(C) = C$.

::: lemma lem:prc-entry (One step before the entry)
For $n \ge 0$ and $C \subseteq A$ the set $T^{-1}E_n(C)$ is the disjoint union of $E_{n+1}(C)$ and $\{ x \in A : r_A(x) = n + 1, \; T_A x \in C \}$. Hence
$$ \mu(E_n(C)) = \mu(E_{n+1}(C)) + \mu( \{ x \in A : r_A(x) = n + 1, \; T_A x \in C \} ) . $$ {#eq:prc-entry}
:::

::: proof
The point $Tx$ is in $E_n(C)$ exactly if $T^{n+1} x \in C$ and $T^j x \notin A$ for $1 \le j \le n$. If $x \notin A$, this says that $x \in E_{n+1}(C)$. If $x \in A$, it says that $x$ returns to $A$ first at the time $n + 1$, at a point of $C$. The equation follows since $T$ keeps $\mu$. It does not use that $\mu(X)$ is finite.
:::

::: proposition prop:prc-induced (The induced transformation keeps the measure)
Let $(X, \mathcal{B}, \mu, T)$ be a system and $\mu(A) > 0$. Then $\mu_A(T_A^{-1} C) = \mu_A(C)$ for each $C \subseteq A$.
:::

::: proof
Add @eq:prc-entry for $n = 0, 1, \dots, N - 1$. This gives
$$ \mu(C) = \mu(E_N(C)) + \mu( \{ x \in A : r_A(x) \le N, \; T_A x \in C \} ) . $$ {#eq:prc-entry-sum}
The sets $E_N$ are disjoint in a space of measure $1$, so $\mu(E_N(C)) \le \mu(E_N) \to 0$. The last term tends to $\mu(T_A^{-1}C)$ by the continuity of the measure.
:::

## Kac's theorem

::: theorem thm:prc-kac (Kac)
Let $(X, \mathcal{B}, \mu, T)$ be a system and $\mu(A) > 0$. Then
$$ \int_A r_A \, d\mu = \mu\Big( \bigcup_{n \ge 0} T^{-n}A \Big) , $$ {#eq:prc-kac}
the measure of the set of the points that ever enter $A$. If the system is ergodic, the integral is $1$, and the mean of $r_A$ for the measure $\mu_A$ is $1/\mu(A)$.
:::

This is **Kac's return time theorem**. For an invertible $T$ it has a picture. Put a column of $r_A(x)$ floors over each $x \in A$, with the points $x, Tx, \dots, T^{r_A(x) - 1}x$ on them (@fig:prc-kac). Up to a null set the columns hold each point that ever enters $A$ exactly once, so their area is the measure of the set of these points.

::: figure fig:prc-kac {fig=n16-prc-kac width=0.85}
The columns over $A = [0, 0.1)$ for the rotation by $\frac{\sqrt5 - 1}{2}$. The map goes up one floor in each step, and from the top floor back to $A$. All floors together have the area $1$. The two scales differ.
:::

::: proof
Take $C = A$ in @eq:prc-entry, and add the equations for $n = m, m + 1, \dots$. Since $\mu(E_N) \to 0$ and almost every point of $A$ returns,
$$ \mu(E_m) = \sum_{n \ge m} \mu( A \cap \{r_A = n + 1\} ) = \mu( A \cap \{r_A > m\} ) , \qquad m \ge 0 . $$ {#eq:prc-kac-tail}
The sum of the left sides over $m \ge 0$ is the measure of $\bigcup_m E_m = \bigcup_m T^{-m}A$. On $A$ we have $r_A = \sum_{m \ge 0} 1_{\{r_A > m\}}$, so the sum of the right sides is $\int_A r_A \, d\mu$ (@prop:mct-series). For an ergodic system the union has the measure $1$ by @thm:mps-ergodic-forms.
:::

## Two examples

::: example ex:prc-golden (The golden rotation)
Let $\alpha = \frac{\sqrt5 - 1}{2} = 0.6180\dots$, $Tx = x + \alpha \bmod 1$ and $A = [0, 0.1)$. Of the numbers $\alpha, 2\alpha, \dots, 13\alpha$ only $5\alpha = 3 + 0.0902$, $8\alpha = 5 - 0.0557$ and $13\alpha = 8 + 0.0344$ are within $0.1$ of an integer.
So $r_A = 5$ for $x < 0.0098$, $r_A = 8$ for $x \ge 0.0557$, and $r_A = 13$ in between, where $x + 0.0344 < 0.1$. The shares of these parts in $A$ are $0.0983$, $0.4427$ and $0.4590$. The mean is $5 \cdot 0.0983 + 8 \cdot 0.4427 + 13 \cdot 0.4590 = 10 = 1 / m(A)$ up to rounding. This is Kac's theorem, since the rotation is ergodic (@thm:mps-rotation). The map $T_A$ moves the three intervals by the three numbers above and puts them in the opposite order (@fig:prc-golden). It is an exchange of three intervals.
:::

::: figure fig:prc-golden {fig=n16-prc-golden width=0.9}
The induced transformation of the golden rotation on $A = [0, 0.1)$. Upper bar: the parts of $A$ with the return times $5$, $13$ and $8$. Lower bar: their images under $T_A$.
:::

::: example ex:prc-coin (Two words in coin tosses)
Let $T$ be the shift on the sequences of fair coin tosses, and let $A$ be the cylinder of a word of three letters. The system is ergodic (@prop:mps-bernoulli-ergodic) and $\mu(A) = \frac18$. So after the word $000$ we wait $8$ tosses on average for the next $000$, and after $001$ also $8$ for the next $001$.

How many tosses pass on average until the word is complete, if we start with none? For $000$ let $e_j$ be the mean number of tosses still to come if the last $j$ tosses were $0$. Then $e_0 = 1 + \frac12 e_1 + \frac12 e_0$, $e_1 = 1 + \frac12 e_2 + \frac12 e_0$ and $e_2 = 1 + \frac12 e_0$, so $e_0 = 14$. For $001$ a third zero in a row loses nothing, so the last equation becomes $e_2 = 1 + \frac12 e_2$, and $e_0 = 8$.
:::

Why do $14$ and $8$ differ, if the mean return times are equal? The words $000$ come in groups. After $000$ the next toss completes another $000$ with the probability $\frac12$, and to make up for this the other waits are long. A start at a random time is likely to be in a long gap. @exr:prc-waiting makes this exact: the mean of $r_A$ over $X$ is $\frac12 \int_A r_A (r_A + 1) \, d\mu$.

Kac's theorem gives the mean of the return time, not its law. For $000$ the return times $1, 2, \dots, 8$ have the probabilities
$$ \tfrac12, \; 0, \; 0, \; \tfrac{1}{16}, \; \tfrac{1}{32}, \; \tfrac{1}{32}, \; \tfrac{1}{32}, \; \tfrac{7}{256} , $$ {#eq:prc-law}
as @alg:prc-returns computes. @fig:prc-geometric compares them with the exponential law of the same mean.

::: figure fig:prc-geometric {fig=n16-prc-geometric width=1.0}
The law of the return time $r$ to the word $000$. (a) The probabilities, with the density $\frac18 e^{-t/8}$ of the exponential law with mean $8$ (dashed). (b) The tail $P(r > n)$, and $e^{-t/8}$ (dashed).
:::

::: pitfall pit:prc-kac (Which mean?)
The mean $1/\mu(A)$ is taken over the points of $A$ with the measure $\mu_A$. It is not the mean waiting time from a random point of $X$. It also needs that almost every point enters $A$. For the identity map $r_A = 1$ on $A$, and the integral is $\mu(A)$.
:::

Now to the gas. Suppose that each of $100$ molecules is in the left half with probability $\frac12$, independently of the others. The set $A$ in which all are on the left has the measure $2^{-100}$. If the system is ergodic, the mean return time is $2^{100} = 1.27 \cdot 10^{30}$ steps. With one step each second this is $4 \cdot 10^{22}$ years.

::: check chk:prc-return
1. Let $T$ be the rotation by $\frac14$ and $A = [0, \frac18)$. Find $r_A$ on $A$, the integral in @eq:prc-kac, and the set of the points that ever enter $A$.
2. Which of the words $00$ and $01$ has the larger mean waiting time from a start with no toss? Which has the larger mean return time?
3. In the proof of @prop:prc-induced, where would the argument fail if $\mu(X) = \infty$?
4. The system is ergodic and $r_A \le 1/\mu(A)$ on $A$. Show that $r_A$ is constant almost everywhere on $A$.
:::
