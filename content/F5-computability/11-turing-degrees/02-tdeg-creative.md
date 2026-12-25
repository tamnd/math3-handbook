---
title: Creative and productive sets
---

$\overline{K}$ is not c.e., and the proof shows more. For each c.e. set $W_e$ inside $\overline{K}$, the number $e$ is a member of $\overline{K}$ that $W_e$ misses. Post called a c.e. set whose complement has this property creative [@post1944].

::: definition def:tdeg-creative (Productive and creative sets)
A set $Y \subseteq \mathbb{N}$ is **productive** if there is a total computable $p$ such that for every $e$:
$$ W_e \subseteq Y \implies p(e) \in Y \setminus W_e . $$
Such a $p$ is a *productive function* for $Y$. A c.e. set $C$ is **creative** if $\overline{C}$ is productive.
:::

::: lean def:tdeg-creative
:::

A productive set $Y$ is not c.e.: if $Y = W_e$, then $p(e) \in Y \setminus W_e = \emptyset$. So a creative set is not decidable (@thm:cenum-complement). @fig:tdeg-productive draws the definition.

::: figure fig:tdeg-productive {fig=f5-tdeg-productive width=0.8}
A productive set $Y$ inside $\mathbb{N}$. For each c.e. set $W_e \subseteq Y$, the productive function gives a number $p(e)$ in $Y$ outside $W_e$. For $Y = \overline{K}$ one can take $p(e) = e$.
:::

::: proposition prop:tdeg-k-creative ($K$ is creative)
1. $K$ is creative, with the productive function $p(e) = e$ for $\overline{K}$.
2. If $Y$ is productive and $Y \le_m Z$, then $Z$ is productive. So if $C$ is creative, $D$ is c.e. and $C \le_m D$, then $D$ is creative.
:::

::: proof
1. $K$ is c.e. by @prop:cenum-k-ce. Let $W_e \subseteq \overline{K}$. If $e \in W_e$, then $\varphi_e(e)$ is defined, so $e \in K$, which contradicts $W_e \subseteq \overline{K}$. So $e \notin W_e$, and $e \notin K$ by the same equivalence $e \in W_e \iff e \in K$.
2. Let $f$ reduce $Y$ to $Z$, and let $p$ be productive for $Y$. By the s-m-n theorem (@thm:halt-smn) there is a total computable $g$ such that $P_{g(e)}$ on $x$ runs $P_e$ on $f(x)$. Then $W_{g(e)} = f^{-1}(W_e)$. Let $W_e \subseteq Z$. Then $W_{g(e)} \subseteq f^{-1}(Z) = Y$, so $z = p(g(e))$ lies in $Y \setminus W_{g(e)}$. Hence $f(z) \in Z$, and $f(z) \notin W_e$, since $z \notin f^{-1}(W_e)$. So $f \circ p \circ g$ is productive for $Z$. For the second claim, $\overline{C} \le_m \overline{D}$ by @prop:rice-transitive.
:::

::: lean prop:tdeg-k-creative
:::

So every c.e. set $D$ with $K \le_m D$ is creative, for example $K_0$. The next result finds creative sets in logic.

::: proposition prop:tdeg-theory-creative (Theorems form a creative set) {lean="none: Mathlib has no proof system for first order logic"}
Let $T \supseteq \mathsf{Q}$ be a consistent theory in $\mathcal{L}_A$ with a c.e. set of axioms. Then the set $\mathrm{Thm}_T$ of codes of the theorems of $T$ is creative.
:::

::: proof
$\mathrm{Thm}_T$ is c.e. by @thm:cenum-theories. Let $A = \{ d : \varphi_d(d) = 0 \}$ and $B = \{ d : \varphi_d(d) = 1 \}$. They are c.e. and disjoint, so @prop:ginc-rosser gives a formula $\alpha(x)$ with $\mathsf{Q} \vdash \alpha(\bar{d})$ for $d \in A$ and $\mathsf{Q} \vdash \neg \alpha(\bar{d})$ for $d \in B$. Let the program $P_{f(z, e)}$, on any input, list $W_e$ and $\mathrm{Thm}_T$ in turns and wait for the code of $\alpha(\bar{z})$. If the code appears in $W_e$ first, it outputs $0$; if it appears in $\mathrm{Thm}_T$ first, it outputs $1$. By the s-m-n theorem $f$ is total and computable. @prop:cenum-parameters gives a total computable $n$ with $\varphi_{n(e)} = \varphi_{f(n(e), e)}$. Let $d = n(e)$, and let $p(e)$ be the code of $\alpha(\bar{d})$.

Let $W_e \subseteq \overline{\mathrm{Thm}_T}$. If $p(e) \in W_e$, then the code does not appear in $\mathrm{Thm}_T$, so $\varphi_d(d) = 0$. Then $d \in A$, and $T \vdash \alpha(\bar{d})$, so $p(e) \in \mathrm{Thm}_T$, a contradiction. If $p(e) \in \mathrm{Thm}_T$, then the code does not appear in $W_e$, so $\varphi_d(d) = 1$. Then $d \in B$, and $T$ proves both $\alpha(\bar{d})$ and $\neg \alpha(\bar{d})$, against consistency. So $p(e) \in \overline{\mathrm{Thm}_T} \setminus W_e$.
:::

This sharpens @thm:ginc-undecidable: by the next theorem, $\mathrm{Thm}_T$ is as hard as $K$.

::: theorem thm:tdeg-myhill-creative (Myhill) {lean="none: the proof is long and is left to a later pass"}
A creative set $C$ is $1$-complete: $A \le_1 C$ for every c.e. set $A$. So for a c.e. set $C$ the following are equivalent: $C$ is creative, $K \le_m C$, and $K \le_1 C$.
:::

We first make the productive function injective. By the s-m-n theorem there is a total computable $g$ with $W_{g(e)} = W_e \cup \{ p(e) \}$. If $W_e \subseteq Y$, then by induction on $k$, $W_{g^k(e)} = W_e \cup \{ p(g^j(e)) : j < k \} \subseteq Y$ for every $k$. Each $p(g^k(e))$ lies in $Y \setminus W_{g^k(e)}$, so these values are pairwise distinct and lie in $Y \setminus W_e$.

::: lemma lem:tdeg-injective (An injective productive function) {lean="none: the proof is long and is left to a later pass"}
Every productive set $Y$ has an injective productive function.
:::

::: proof
Let $p$ be productive for $Y$, and $g$ as above. Define $q(e)$ by recursion on $e$: $q(e)$ is the first of $p(e), p(g(e)), \dots, p(g^e(e))$ that is not among $q(0), \dots, q(e - 1)$. If there is no such value, $q(e)$ is the least number not among $q(0), \dots, q(e - 1)$. Then $q$ is total, computable and injective. If $W_e \subseteq Y$, the $e + 1$ values are distinct, so one of them is not among the $e$ earlier values of $q$, and $q(e)$ is a value $p(g^k(e)) \in Y \setminus W_e$.
:::

::: proof (Proof of @thm:tdeg-myhill-creative)
Let $p$ be an injective productive function for $\overline{C}$, and let $A$ be c.e. By the s-m-n theorem there is a total computable $f$ such that $P_{f(z, y)}$ on $x$ waits until $y$ appears in $A$, and then halts if $x = p(z)$ and loops otherwise. So $W_{f(z, y)} = \{ p(z) \}$ if $y \in A$, and $W_{f(z, y)} = \emptyset$ if $y \notin A$. Take $n$ from @prop:cenum-parameters, so that $W_{n(y)} = W_{f(n(y), y)}$. Its proof gives $n(y) = d(v(y))$, where $d$ and $y \mapsto v(y) = s^1_1(b, y)$ are injective (@exr:halt-smn-length). So $h = p \circ n$ is total, computable and injective.

If $y \notin A$, then $W_{n(y)} = \emptyset \subseteq \overline{C}$, so $h(y) \in \overline{C}$. If $y \in A$, then $W_{n(y)} = \{ h(y) \}$. If $h(y) \in \overline{C}$, then $W_{n(y)} \subseteq \overline{C}$, so $h(y) \notin W_{n(y)}$, a contradiction. So $h(y) \in C$. Thus $h$ is a one-one reduction of $A$ to $C$.

For the equivalence: a creative set is $1$-complete, so $K \le_1 C$; $K \le_1 C$ gives $K \le_m C$; and $K \le_m C$ with $C$ c.e. makes $C$ creative by @prop:tdeg-k-creative.
:::

::: check chk:tdeg-creative
1. Is $\mathbb{N}$ productive? Is $\emptyset$?
2. Where does the proof of @prop:tdeg-theory-creative use the consistency of $T$?
3. In @lem:tdeg-injective, why are the values $p(g^k(e))$ distinct when $W_e \subseteq Y$?
:::
