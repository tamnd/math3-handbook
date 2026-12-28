---
title: A computable order
---

The function $\psi$ needs the set of all countable ordinals, and no program can hold an uncountable ordinal. But a program can hold the *recipes*: finite expressions with the signs $0$, $\Omega$, $+$, $\omega^{\cdot}$ and $\psi$. We need a normal form for them and a way to compare two of them, as in @sec:pdic-codes.

## Which expressions are normal

There are three kinds of terms now: $\Omega$, $\omega^a$ and $\psi(a)$. An ordinal can have many recipes, for two reasons. First, $\Omega$ and all values of $\psi$ are epsilon numbers, so $\omega^{\Omega} = \Omega$ and $\omega^{\psi(a)} = \psi(a)$. Second, $\psi$ is constant on long intervals: $\psi(\varphi_2(0)) = \psi(\Omega)$. We take $\psi(a)$ only if $a \in C(a)$, since then $a$ is the last place before $\psi$ rises. This condition speaks about ordinals. For expressions it becomes a condition on the values of $\psi$ inside $a$.

::: definition def:impd-notation (Notations) {lean="none: planned in math3-lean with an own type of codes"}
*Terms*, *notations* and their order $<$ are defined together, by recursion on the *size*, the number of signs $\Omega$, $\omega^{\cdot}$ and $\psi$.

1. A notation is a finite sum of terms that do not go up. The empty sum is $0$. For a notation $a$ let $K(a)$ be the set of all $\psi(b)$ that occur in $a$ outside of any other $\psi$.
2. $\Omega$ is a term. If $a$ is a notation, then $\omega^a$ is a term, unless $a$ is one single term $\Omega$ or $\psi(b)$. And $\psi(a)$ is a term if $b < a$ for each $\psi(b)$ in $K(a)$.
3. Sums are compared from the left, term by term. If all terms of the shorter sum agree, then it is the smaller one. For terms, $\omega^a < \omega^b$ if $a < b$, $\psi(a) < \psi(b)$ if $a < b$, and always $\psi(a) < \Omega$. If $e$ is $\Omega$ or $\psi(c)$, then $\omega^a < e$ if $a < e$, and $e < \omega^a$ if $e < a$.
:::

The last rule compares $\omega^a$ with $e = \omega^e$. Here $a$ and $e$ are never equal, since $\omega^e$ is not a term. Each rule leads to two expressions with fewer signs together, so the comparison ends. We write $1$ for $\omega^0$, and $\Omega \cdot 2$ and $\Omega^2$ for the notations of these ordinals, as in @eq:impd-base-omega.

::: example ex:impd-notation-compare (Two notations and an expression that is none)
*Compare $\psi(\Omega + \psi(\Omega))$ with $\psi(\Omega \cdot 2)$.* Both are notations. For the first one $K(a) = \{ \psi(\Omega) \}$, and $\Omega < \Omega + \psi(\Omega)$. We compare the arguments $\Omega + \psi(\Omega)$ and $\Omega + \Omega$. The first terms agree, and then $\psi(\Omega) < \Omega$. So the first notation is smaller. The values are $\varepsilon_{\kappa + \kappa}$ with $\kappa = \varphi_2(0)$, by @exr:impd-psi-omega-plus, and $\varphi_2(1)$.

*The expression $\psi(\psi(\Omega))$ is no notation*, since $\Omega < \psi(\Omega)$ is false. As an ordinal it is $\psi(\kappa) = \kappa$, and its notation is $\psi(\Omega)$ (@fig:impd-notation).
:::

::: figure fig:impd-notation {fig=f13-impd-notation width=0.95}
Three expressions as trees: $\psi(\Omega + \psi(\Omega))$, $\psi(\Omega \cdot 2)$ and $\psi(\psi(\Omega))$. Each node is a sign, and the terms of a sum stand side by side below it. The third tree is no notation: the inner $\psi$ has an argument that is not smaller than the outer one.
:::

## The theorem

Each notation has a *value*: read its signs as ordinals and operations.

::: theorem thm:impd-notation (Notations for the ordinals that are built) {lean="none: planned in math3-lean with an own type of codes"}

1. For notations $a$ and $b$, $a < b$ holds exactly if the value of $a$ is less than the value of $b$. So different notations have different values.
2. The values of the notations are exactly the members of $C(\varepsilon_{\Omega + 1})$.
3. The values of the notations below $\Omega$ are exactly the ordinals below $\psi(\varepsilon_{\Omega + 1})$.
4. For numbers as codes of expressions, "$x$ is a notation" and "$x < y$" are primitive recursive.
:::

::: proof
The proof is in set theory. We write $a$ also for the value of $a$. All values are below $\varepsilon_{\Omega + 1}$, since the values of $\psi$ are countable.

*Step 1: the condition of normal form.* We write $|a|$ for the size of $a$. Let $a$ be a notation such that part 1 holds for all pairs of notations of size at most $|a|$. We show by induction on $|a|$ that
$$ a \in C(a) \quad \Longleftrightarrow \quad b < a \text{ for all } \psi(b) \text{ in } K(a) . $$ {#eq:impd-normal-psi}
Let the right side hold, and let $\psi(b) \in K(a)$. Since $\psi(b)$ is a notation and $|b| < |a|$, we have $b \in C(b)$ by induction. From $b < a$ we get $b \in C(a)$ and then $\psi(b) \in C(a)$. And $a$ is made from $K(a)$, $0$ and $\Omega$ by sums and powers of $\omega$, so $a \in C(a)$. Now let $a \in C(a) = D_{\psi(a)}$. By part 1 of @lem:impd-closed this set contains with $a$ the terms of its normal form and their exponents. In this way we reach each $\psi(b)$ in $K(a)$. So $\psi(b) < \psi(a)$, and hence $b < a$.

*Step 2: part 1.* We use induction on the larger one of the two sizes, and for the same larger size on their sum. We show that the rules in part 3 of @def:impd-notation are true for the values. This is enough, since exactly one of $a < b$, $a = b$ and $b < a$ holds for expressions and for ordinals.

- *Two sums, not both a single term.* Two terms of different sums have a smaller sum of sizes, and two terms of the same sum have smaller sizes. So the order of the terms is that of their values, and @prop:oar-normal-compare applies.
- *$\omega^a$ and $\omega^b$.* Both sizes are smaller for $a$ and $b$.
- *$\omega^a$ and $e = \omega^e$.* For $a$ and $e$ the larger size does not go up, and the sum goes down.
- *$\psi(a)$ and $\psi(b)$ with $a < b$.* For $a$ and $b$, and for all pairs in step 1 for $a$, the larger size is smaller. So $a \in C(a) \subseteq C(b)$, and $\psi(a) < \psi(b)$. And always $\psi(a) < \Omega$.

*Step 3: part 2.* Let $N$ be the set of all values. If $\psi(a)$ is a notation, then $a < \varepsilon_{\Omega + 1}$. So by induction on the size $N \subseteq C(\varepsilon_{\Omega + 1})$. For the other direction we show $C(\alpha) \subseteq N$ by induction on $\alpha \le \varepsilon_{\Omega + 1}$. It is enough that $N \cap C(\alpha)$ has the three properties of $C(\alpha)$ in @def:impd-psi. The first two are clear: in a sum the terms before a larger one vanish, and $\omega^e = e$. For the third let $\xi < \alpha$ be in $N \cap C(\alpha)$. The set $C(\xi)$ has members above $\xi$, since $\Omega$, $\omega^{\Omega + 1}$, $\omega^{\omega^{\Omega + 1}}, \dots$ have no bound below $\varepsilon_{\Omega + 1}$. Let $\xi'$ be the least member of $C(\xi)$ with $\xi' \ge \xi$. No member of $C(\xi) = D_{\psi(\xi)}$ is between $\xi$ and $\xi'$. So $\psi(\xi)$ has @eq:impd-psi-least for $\xi'$ too, and $\psi(\xi') = \psi(\xi)$. Then $C(\xi') = C(\xi)$ contains $\xi'$. By the hypothesis for $\xi$, the ordinal $\xi'$ has a notation $a$. By step 1 $\psi(a)$ is a notation, and its value is $\psi(\xi)$.

*Step 4: parts 3 and 4.* By @lem:impd-closed the members of $C(\varepsilon_{\Omega + 1})$ below $\Omega$ are the ordinals below $\psi(\varepsilon_{\Omega + 1})$. The definition is a recursion on the size, and all expressions that it looks at are parts of the given ones.
:::

So the ordinals below the [[bachmann-howard-ordinal]] are the same thing as certain finite strings with a computable order. In the definition of $\psi$, $\Omega$ is an uncountable ordinal. In the notations it is only a sign that is larger than all $\psi(a)$. A theory such as $\mathsf{ID}_1$ can speak about the strings, and it does not have to know anything uncountable. In place of a proof that $\Omega$ is a well-order, it needs a proof that the part *below* $\Omega$ is one. That is the task of @sec:impd-lower.

::: check chk:impd-notation

1. Which of these are notations: $\omega^{\Omega + 1}$, $\omega^{\psi(0)}$, $\psi(\psi(0))$, $\psi(\psi(\Omega) + 1)$?
2. Which is larger, $\psi(\omega^{\Omega + 1})$ or $\omega^{\psi(\Omega \cdot 2) + 1}$?
3. Where does the proof use that $\varepsilon_{\Omega + 1}$ is a limit of members of $C(0)$?
:::
