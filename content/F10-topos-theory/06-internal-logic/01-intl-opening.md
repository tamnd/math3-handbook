---
title: Zero, or has an inverse
---

Each real number is zero or has an inverse. This chapter asks what the same sentence says about a number that varies. Let $C_{\mathbb{R}}$ be the sheaf of continuous functions on the line, with $C_{\mathbb{R}}(U) = C(U, \mathbb{R})$ for each open set $U \subseteq \mathbb{R}$. The operations $f + g$ and $f g$ are taken pointwise, and restriction keeps them. So each $C_{\mathbb{R}}(U)$ is a ring, and $C_{\mathbb{R}}$ is a ring in $\mathsf{Sh}(\mathbb{R})$.

We read a formula about $C_{\mathbb{R}}$ at a stage $U$, with an element $f \in C_{\mathbb{R}}(U)$ in place of the variable. Section 6.3 proves the rules that we use here. For now, take them as a guess that the open cover topology of @ex:gtop-open-cover suggests.

1. "$x = 0$" holds at $U$ for $f$ when $f = 0$ on $U$.
2. "$x$ is invertible", that is, "there is $y$ with $x y = 1$", holds at $U$ for $f$ when $f$ has no zero in $U$. Then $1 / f$ is continuous on $U$.
3. "$\phi$ or $\psi$" holds at $U$ when $U$ is a union of open sets on each of which $\phi$ holds or $\psi$ holds.
4. "not $\phi$" holds at $U$ when $\phi$ holds at no nonempty open subset of $U$.
5. "$\phi$ implies $\psi$" holds at $U$ when $\psi$ holds at each open $V \subseteq U$ at which $\phi$ holds. "For all $x$" holds at $U$ when the formula holds at each open $V \subseteq U$ for each $f \in C_{\mathbb{R}}(V)$.

## Three sentences that agree for numbers

Write $\mathrm{inv}(x)$ for "$x$ is invertible". For a real number, these three sentences say the same thing:
$$ x = 0 \vee \mathrm{inv}(x) , \qquad \neg (x = 0) \Rightarrow \mathrm{inv}(x) , \qquad \neg \mathrm{inv}(x) \Rightarrow x = 0 . $$
For the functions in $C_{\mathbb{R}}$ they differ.

*The first sentence.* Let $f \in C_{\mathbb{R}}(U)$. By rule 3, the formula $x = 0 \vee \mathrm{inv}(x)$ holds at $U$ for $f$ when each point $t \in U$ has an open neighborhood on which $f$ is zero or has no zero. The points with such a neighborhood form the open set
$$ \operatorname{int} Z(f) \cup \{ t \in U : f(t) \neq 0 \} , $$
where $Z(f)$ is the set of zeros of $f$. For $f(t) = t$ on an open interval $U$ around $0$, the point $0$ lies in neither part. Each open set around $0$ holds a point where $f$ is not zero, and $f$ is zero at $0$. So the formula fails at $U$, for each $U$ that contains $0$, as @fig:intl-opening shows. Then "for all $x$, $x = 0$ or $\mathrm{inv}(x)$" holds at no nonempty $U$. Indeed, for $t_0 \in U$, the function $t - t_0$ is an element of $C_{\mathbb{R}}(U)$ at which the formula fails.

*The third sentence.* By rule 4, $\neg \mathrm{inv}(x)$ holds at $V$ for $f$ when $f$ has a zero in each nonempty open $W \subseteq V$. The set $\{ f \neq 0 \}$ is open, so it must be empty, and $f = 0$ on $V$. So $\neg \mathrm{inv}(x) \Rightarrow x = 0$ holds at each $U$ for each $f$, by rule 5.

*The second sentence.* $\neg (x = 0)$ holds at $V$ for $f$ when $f$ is zero on no nonempty open subset of $V$. The function $f(t) = t$ on $\mathbb{R}$ has this property and has a zero. So $\neg(x = 0) \Rightarrow \mathrm{inv}(x)$ fails at $\mathbb{R}$, and at each open set that contains $0$.

## Where excluded middle enters

The proofs that the three sentences agree for numbers use excluded middle. For example, from $\neg \mathrm{inv}(x) \Rightarrow x = 0$ and $\mathrm{inv}(x) \vee \neg \mathrm{inv}(x)$ we get $x = 0 \vee \mathrm{inv}(x)$. For $f(t) = t$ the disjunction $\mathrm{inv}(x) \vee \neg \mathrm{inv}(x)$ fails at each $U$ that contains $0$, by the same argument as for the first sentence. So $C_{\mathbb{R}}$ satisfies the third sentence and not the other two. Section 6.5 proves that each step of an intuitionistic proof stays valid. So the third sentence is the right form of the field axiom for varying numbers, and Section 6.8 comes back to it.

::: pitfall
The function $f(t) = t$ is zero at $0$ and invertible at each other point. It is tempting to say that "$x = 0$ or $\mathrm{inv}(x)$" holds at each point, so it holds on $\mathbb{R}$. But truth here is truth on open sets. A point is not an open set, so there is no stage at $0$ at which "$x = 0$" holds.
:::

::: check chk:intl-opening
1. Find the largest open set on which $x = 0 \vee \mathrm{inv}(x)$ holds for $f(t) = \max(t, 0)$.
2. Show that $\neg \neg (x = 0)$ holds at $U$ for $f$ exactly when $f = 0$ on $U$.
3. For which $f \in C_{\mathbb{R}}(\mathbb{R})$ does $\neg(x = 0)$ hold at $\mathbb{R}$?
:::
