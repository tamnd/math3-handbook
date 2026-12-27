---
title: Natural proofs
---

A lower bound for circuits is a statement on one function $h$, but its proof usually shows more. It names a property that $h$ has and that no function with a small circuit has. In this section we look at such properties. We think of a function $f \colon \{0, 1\}^n \to \{0, 1\}$ as its *truth table*, the word of its $N = 2^n$ values.

## Three conditions

::: definition def:barr-natural (Natural property) {lean="none: Mathlib has no Boolean circuits"}
A *property* $\mathcal{P}$ gives for each $n \geq 1$ a set $\mathcal{P}_n$ of Boolean functions of $n$ variables.

1. $\mathcal{P}$ is *constructive* if a deterministic machine decides from the truth table of $f$ if $f \in \mathcal{P}_n$, in time $2^{O(n)}$. This is polynomial time in the length $2^n$ of its input.
2. $\mathcal{P}$ is *large* if there is a constant $c$ such that for all large $n$ at least $2^{-cn} \cdot 2^{2^n}$ functions are in $\mathcal{P}_n$.
3. $\mathcal{P}$ is *useful against* $\mathrm{P/poly}$ if for each $k$ and for all $n \geq n_k$ each function in $\mathcal{P}_n$ has a size larger than $n^k$.

A property with 1 and 2 is *natural*. A [[natural-proof|**natural proof**]] of a lower bound is a proof that shows that all functions with a certain natural property are hard.
:::

Suppose that $\mathcal{P}$ is useful and that $h_n \in \mathcal{P}_n$ for all large $n$. Then the set with these functions is not in $\mathrm{P/poly}$. With a set in $\mathrm{NP}$ this gives $\mathrm{P} \neq \mathrm{NP}$ (@cor:ckts-lower-bound). For weaker circuits, "useful" has the same meaning with the size in the weaker model. @fig:barr-natural shows the three conditions.

::: figure fig:barr-natural {fig=d14-barr-natural width=0.75}
All Boolean functions of $n$ variables. A useful property $\mathcal{P}_n$ does not meet the set of functions with small circuits. If it is large, a random function has it with probability at least $2^{-cn}$.
:::

Why should a property for one function $h$ be large? Here is a reason for proofs that measure functions.

::: proposition prop:barr-half (One hard function makes half of them hard) {lean="none: a short count; Mathlib has no Boolean circuits"}
Let $\mu$ give each Boolean function of $n$ variables a number with $\mu(f \oplus g) \leq \mu(f) + \mu(g) + 1$ for all $f, g$. If $\mu(h) > 2s + 1$ for some $h \neq 0$, then at least half of all functions $f$ have $\mu(f) > s$.
:::

::: proof
The functions form pairs $\{ f, f \oplus h \}$. The sum of the two functions of a pair is $h$. So they cannot both have $\mu \leq s$.
:::

The size is such a number $\mu$. So a proof that bounds a number of this kind from below for one $h$ bounds it for half of all functions.

## Two properties

::: example ex:barr-small (No small circuit, for three variables)
Let $\mathcal{P}_3$ contain the functions of three variables that need more than two gates. By the table of @sec:ckts-opening these are $80 + 24 = 104$ of $256$ functions. So a random function has the property with probability $\frac{104}{256} = \frac{13}{32}$.
:::

For general $n$ take the *counting property* $\mathcal{H}_n$: the size of $f$ is larger than $\frac{2^n}{2n}$. By @thm:ckts-shannon it is large, since for $n \geq 6$ more than half of all functions have it. It is useful, because $\frac{2^n}{2n}$ grows faster than each power of $n$. Is it constructive? The search through all circuits of this size takes far more than $2^{O(n)}$ steps. Under the assumption of @thm:barr-razborov-rudich no other method works in time $2^{O(n)}$.

So Shannon's proof is not natural in an evident way. The next proof is.

::: example ex:barr-depth-two (A natural property for depth two)
Consider disjunctions of conjunctions of variables and negations. A *subcube* of dimension $d$ is the set of all words in which $n - d$ letters have fixed values. The words that satisfy a conjunction form a subcube, or no word does. For $n \geq 2$ let $d = \lceil n/2 \rceil$, and let $f \in \mathcal{D}_n$ if

- $f$ has the value $1$ on at least $2^{n-2}$ words;
- there is no subcube of dimension $d$ on which $f$ is constant with the value $1$.

*Useful.* Let $f \in \mathcal{D}_n$ be a disjunction of $s$ conjunctions. The subcube of each conjunction has at most $2^{d-1}$ words. So $s \, 2^{d-1} \geq 2^{n-2}$, and $s \geq 2^{n - 1 - d} = 2^{\lfloor n/2 \rfloor - 1}$.

*Large.* A random function has at least $2^{n-1}$ ones with probability at least $\frac12$. There are $3^n$ subcubes, and on one of dimension $d$ the function is constant $1$ with probability $2^{-2^d}$. For $n \geq 8$ the sum $3^n \, 2^{-2^d}$ is less than $\frac18$. So $f \in \mathcal{D}_n$ with probability more than $\frac38$.

*Constructive.* A machine goes through all $3^n$ subcubes and looks at no more than $2^n$ entries for each. This takes time $2^{O(n)}$.
:::

A. A. Razborov and S. Rudich introduced natural proofs in 1994. They showed that the proofs of lower bounds known then, except those for circuits without negations, fall within their definition [@razborovrudich1997]. For the parity and $\mathrm{AC}^0$ (@thm:ckts-parity) this is @exr:barr-parity.

::: check chk:barr-natural
1. Is the property "$f$ is the parity" constructive? Is it large?
2. Which functions of $n = 2$ variables are in $\mathcal{D}_2$ of @ex:barr-depth-two?
3. Is the property "$f$ has the value $1$ on exactly half of all words" large? Is it useful against $\mathrm{P/poly}$?
:::
