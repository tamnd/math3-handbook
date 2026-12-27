---
title: Cantor's theorem
---

The diagonal argument used nothing special about $\mathbb{N}$. In the form with sets, it took a list $S_0, S_1, \dots$ of subsets of $\mathbb{N}$ and built the set $D$ of the $k$ with $k \notin S_k$. Replace the list by a function from any set $A$ to its power set, and the same set $D$ appears. The result is that each set is smaller than its power set.

## The theorem

::: theorem thm:cantor-power-set (Cantor's theorem)
Let $A$ be a set. No function $f \colon A \to \mathcal{P}(A)$ is surjective.
:::

::: proof
Let $f \colon A \to \mathcal{P}(A)$ be any function, and let
$$ D = \{x \in A \mid x \notin f(x)\} . $$
Then $D$ is a subset of $A$, so $D \in \mathcal{P}(A)$. Suppose that $D = f(a)$ for some $a \in A$. If $a \in D$, then by the definition of $D$, $a \notin f(a) = D$. If $a \notin D$, then $a \notin f(a)$, so $a \in D$ by the definition of $D$. Both cases give a contradiction. So $D$ is not a value of $f$, and $f$ is not surjective.
:::

::: lean thm:cantor-power-set
:::

@fig:cantor-set-d shows the proof for a set with four elements. Each element $x$ is sent to a subset $f(x)$, and $x$ belongs to $D$ when it is not in its own subset. The set $D$ differs from $f(x)$ at the element $x$, for each $x$.

::: figure fig:cantor-set-d {fig=f1-cantor-set-d width=0.8}
A function $f$ from $A = \{a, b, c, d\}$ to $\mathcal{P}(A)$. The elements in colour are those not in their own image: $b \notin \{c\}$ and $c \notin \varnothing$. They form $D = \{b, c\}$, and no arrow ends at $D$.
:::

::: example ex:card-cantor-small (The set D for a small function)
Let $A = \{1, 2, 3\}$ and $f(1) = \{1, 2\}$, $f(2) = \{1, 3\}$, $f(3) = \{2\}$. Then $1 \in f(1)$, $2 \notin f(2)$ and $3 \notin f(3)$, so $D = \{2, 3\}$. Indeed $D$ is none of the three values. For a finite set the theorem is no surprise, since $A$ has $n$ elements and $\mathcal{P}(A)$ has $2^n > n$ elements (@prop:sets-power-set-size). The point is that the proof does not count, so it works for every set.
:::

Compare the proof with Russell's paradox (@thm:russell). Russell's set $R$ is the set of the sets $x$ with $x \notin x$, and the question "is $R \in R$?" has no consistent answer. Cantor's set $D$ is the set of the $x$ with $x \notin f(x)$, and the question "is $D = f(a)$?" has no consistent answer. Russell found his paradox in 1901 when he read Cantor's proof and applied it to the set of all sets. The same argument proves that there is no set of all sets (@exr:card-no-universal-set).

## Comparing sizes

Equinumerous sets have the same size. To say that one set is at most as large as another, use injections.

::: definition def:card-at-most (At most as large)
We write $A \preceq B$ if there is an injective function $A \to B$, and we say that $A$ is at most as large as $B$. We write $A \prec B$ if $A \preceq B$ and $A \not\approx B$, and say that $A$ is smaller than $B$.
:::

::: lean def:card-at-most
:::

The relation $\preceq$ is reflexive by the identity, and transitive by @prop:comp-injective. If $A \subseteq B$, then $A \preceq B$ by the inclusion map $a \mapsto a$. If $A \approx B$, then $A \preceq B$. A set $A$ is countable exactly when $A \preceq \mathbb{N}$, by @prop:countable-iff-injection. For finite sets, $A \preceq B$ means $\lvert A \rvert \leq \lvert B \rvert$, by @cor:card-pigeonhole.

::: corollary cor:card-power-larger (Each set is smaller than its power set)
For each set $A$, $A \prec \mathcal{P}(A)$.
:::

::: proof
The function $a \mapsto \{a\}$ from $A$ to $\mathcal{P}(A)$ is injective, since $\{a\} = \{a'\}$ gives $a = a'$. So $A \preceq \mathcal{P}(A)$. A bijection from $A$ to $\mathcal{P}(A)$ would be surjective, which @thm:cantor-power-set excludes. So $A \not\approx \mathcal{P}(A)$.
:::

::: lean cor:card-power-larger
:::

Apply the corollary again and again:
$$ \mathbb{N} \prec \mathcal{P}(\mathbb{N}) \prec \mathcal{P}(\mathcal{P}(\mathbb{N})) \prec \mathcal{P}(\mathcal{P}(\mathcal{P}(\mathbb{N}))) \prec \cdots $$
By transitivity of $\preceq$, each set of this chain is at most as large as each later one. Is it also smaller? From $A \prec B$ and $B \prec C$, we get $A \preceq C$, but $A \approx C$ would give $C \preceq B$, through $C \approx A \preceq B$. The Schröder-Bernstein theorem of the next section then gives $B \approx C$, which is false. So each set of the chain is smaller than each later one, and there are infinitely many different sizes of infinite sets. @fig:cardinal-ladder draws the first steps.

::: figure fig:cardinal-ladder {fig=f1-cardinal-ladder width=0.62}
The ladder of sizes. Below are the finite sizes $0, 1, 2, \dots$. Above them the countable sets $\mathbb{N}$, $\mathbb{Z}$ and $\mathbb{Q}$ share one size, and $\mathcal{P}(\mathbb{N})$ and $\mathbb{R}$ share a larger one (@ex:card-reals-power-set). Each power set is a step up, and the ladder has no top.
:::

::: pitfall pit:card-power-set-map
Cantor's theorem says that no function from $A$ to $\mathcal{P}(A)$ is surjective. It does not say that no function from $\mathcal{P}(A)$ to $A$ is surjective. For a nonempty $A$, there are many surjections from $\mathcal{P}(A)$ to $A$: fix $a_0 \in A$, send each $\{a\}$ to $a$, and send each other subset to $a_0$.
:::

::: pitfall pit:card-prec-strict
$A \prec B$ means more than "there is an injection from $A$ to $B$ that is not surjective". The injection $n \mapsto n + 1$ of $\mathbb{N}$ into $\mathbb{N}$ is not surjective, but $\mathbb{N} \not\prec \mathbb{N}$. To prove $A \prec B$, you must show that no bijection exists at all.
:::

::: check chk:card-cantor
1. For $A = \{1, 2\}$ and $f(1) = \varnothing$, $f(2) = \{1, 2\}$, find $D$.
2. Let $f \colon \mathbb{N} \to \mathcal{P}(\mathbb{N})$, $f(n) = \{0, 1, \dots, n\}$. Find $D$, and check that it is no value of $f$.
3. Why is $\mathbb{N} \preceq \mathbb{Q}$?
:::
