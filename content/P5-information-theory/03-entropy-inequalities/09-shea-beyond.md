---
title: Beyond Shannon's inequalities
---

All results of this chapter come from @thm:shea-submodular. Is there more to know about entropy? We ask it precisely. Let $f$ be a function that gives each subset of $[n]$ a number, with $f(\emptyset) = 0$. Suppose that $f$ does not decrease and is submodular, as in @thm:shea-submodular. Are there variables $X_1, \ldots, X_n$ with $H(X_S) = f(S)$ for all $S$?

*One variable.* Here $f$ is one number $a \ge 0$. The entropy of a law on $k$ letters takes all values from 0 to $\log k$, by @thm:intermediate-value on the segment between a sure law and the uniform law. So each $a \ge 0$ is an entropy.

*Two variables.* Here $f$ has three numbers $a = f(\{1\})$, $b = f(\{2\})$ and $c = f(\{1, 2\})$, with $a \le c$, $b \le c$ and $c \le a + b$. Take independent variables $U$, $V$, $W$ with the entropies $c - b$, $c - a$ and $a + b - c$. The three numbers are at least 0. Then $X_1 = (U, W)$ and $X_2 = (V, W)$ have the entropies $a$ and $b$, and together they have $c$. So for $n \le 2$ all functions arise.

*Three variables.* Now a new effect appears. It is about the exact values.

::: example ex:shea-three-equal (Two of three determine the third)
Let $a > 0$, let $f$ be $a$ on the three sets with one element, and $2a$ on the pairs and on $\{1, 2, 3\}$. This $f$ satisfies all conditions. For $a = 1$ it belongs to two fair bits and their sum modulo 2. Suppose that $X_1, X_2, X_3$ belong to $f$. Then any two of them are independent, and any two determine the third.

Let $y$ and $z$ be values of $X_2$ and $X_3$ with positive chances. The pair $(y, z)$ has a positive chance, since $X_2$ and $X_3$ are independent, and it determines the value $x$ of $X_1$. So the events $(X_1, X_2) = (x, y)$, $(X_1, X_3) = (x, z)$ and the triple $(x, y, z)$ have the same chance:
$$ \mathbb{P}(X_1 = x) \, \mathbb{P}(X_2 = y) = \mathbb{P}(X_1 = x) \, \mathbb{P}(X_3 = z) . $$
Hence $\mathbb{P}(X_2 = y) = \mathbb{P}(X_3 = z)$ for all values $y$ and $z$. So $X_3$ is uniform, and $a = \log k$ for a whole number $k$. For $a = 0.5$ no variables belong to $f$.
:::

But $f$ for $a = 0.5$ is still a limit of functions $S \mapsto H(X_S)$. We state without proof how far this goes. For each $n$ the limits of such functions form a closed convex cone, and its linear inequalities describe such a cone completely. Three variables have no linear inequalities except those that follow from the conditions above [@dougherty2011]. So for $n = 3$ every function with these conditions is such a limit. Zhang and Yeung showed that this is false for $n \ge 4$ [@zhangyeung1998]. The reason is a new inequality.

## Four variables

An inequality for entropies that holds for all variables, and does not follow from the inequalities of @thm:shea-submodular, is a **non-Shannon inequality**. The first one for all laws of four variables was found in 1998.

::: theorem thm:shea-zhang-yeung (The inequality of Zhang and Yeung, stated) {lean="none: not in Mathlib"}
Let $A, B, C, D$ be variables with values in finite alphabets. Then
$$ 2 I(C; D) \le I(A; B) + I(A; C, D) + 3 I(C; D \mid A) + I(C; D \mid B) . $$ {#eq:shea-zhang-yeung}
:::

The proof of Zhang and Yeung adds copies of two variables, and then uses Shannon's inequalities for all of the variables [@zhangyeung1998]. One copy is enough [@dougherty2011]. We prove here that no proof can use Shannon's inequalities for the four variables only. Each information in @eq:shea-zhang-yeung is a sum of entropies with signs, for example $I(C; D \mid A) = H(A, C) + H(A, D) - H(A, C, D) - H(A)$. So we can write the inequality for each function $f$ on the subsets of $\{A, B, C, D\}$, with $f(S)$ in place of $H(X_S)$.

::: proposition prop:shea-not-entropic (A function that is no entropy) {lean="none: not in Mathlib"}
Let $f(\emptyset) = 0$, let $f$ be 2 on the sets with one element, 4 on $\{A, B\}$, 3 on the five other pairs, and 4 on the sets with three or four elements. Then $f$ does not decrease and is submodular, but it violates @eq:shea-zhang-yeung. So it is not $S \mapsto H(X_S)$ for any four variables, and @eq:shea-zhang-yeung does not follow from Shannon's inequalities.
:::

::: proof
*It does not decrease.* A set with one more element has a value that is not smaller: the values are 0, then 2, then 3 or 4, then 4, then 4.

*A smaller list of conditions.* We claim that it is enough to check
$$ f(K \cup \{i\}) + f(K \cup \{j\}) \ge f(K \cup \{i, j\}) + f(K) $$ {#eq:shea-elemental}
for all sets $K$ and all $i \ne j$ outside $K$. This says that the increase $f(K \cup \{i\}) - f(K)$ does not grow if $K$ gets one more element $j$. So it does not grow if $K$ gets more elements one after another. Now let $S$ and $T$ be any sets, and add the elements of $S \setminus T$ one by one, first to $S \cap T$ and then to $T$. At each step the increase for the smaller set is at least the increase for the larger set. The sums of the increases are $f(S) - f(S \cap T)$ and $f(S \cup T) - f(T)$. So $f(S) - f(S \cap T) \ge f(S \cup T) - f(T)$, which is submodularity.

*The check.* Let $K$ be empty. The left side of @eq:shea-elemental is $2 + 2 = 4$, and the right side is 4 or 3. Let $K$ have one element. The left side is a sum of the values of two different pairs, so it is at least $3 + 3 = 6$. The right side is $4 + 2 = 6$. Let $K$ have two elements. The left side is $4 + 4 = 8$, and the right side is $4 + f(K) \le 8$. Then $i$ and $j$ are the last two elements, so there are no more cases.

*The violation.* With $f$ in place of the entropy, $I(C; D) = 2 + 2 - 3 = 1$, so the left side of @eq:shea-zhang-yeung is 2. On the right side,
$$ \begin{aligned} I(A; B) &= 2 + 2 - 4 = 0 , & I(A; C, D) &= 2 + 3 - 4 = 1 , \\ I(C; D \mid A) &= 3 + 3 - 4 - 2 = 0 , & I(C; D \mid B) &= 3 + 3 - 4 - 2 = 0 . \end{aligned} $$
The right side is 1, and $2 \le 1$ is false. If the inequality followed from Shannon's inequalities, it would hold for $f$. If $f$ belonged to four variables, it would hold by @thm:shea-zhang-yeung.
:::

::: example ex:shea-program-check (The check by a program)
For four elements @eq:shea-elemental has 24 cases: 6 pairs $\{i, j\}$, and 4 sets $K$ for each pair. The program checks these 24 cases and also all $16 \cdot 16$ pairs of sets $S, T$. Both lists hold, and both sides of @eq:shea-zhang-yeung come out as 2 and 1.
:::

So submodularity gives upper bounds for counting problems, but it is not the whole truth about entropy. For the results of @sec:shea-han to @sec:shea-sums it was enough.

::: check chk:shea-beyond
1. Find variables with $H(X_1) = 1$, $H(X_2) = 2$ and $H(X_1, X_2) = 2.5$, by the way of the text. Which entropies do $U$, $V$ and $W$ have?
2. For the function $f$ of @prop:shea-not-entropic with the values divided by 2, does @eq:shea-zhang-yeung still fail?
3. Someone proves an inequality for four variables by adding cases of submodularity. What follows for $f$?
:::
