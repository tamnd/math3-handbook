---
title: The theorem of Razborov and Rudich
---

A natural property is a test: it accepts many random functions and no easy function. But there may be easy functions that no fast test can tell from random ones. Then no natural property is useful.

## Functions that look random

For functions with a key, one circuit computes all functions of the family.

::: definition def:barr-family (Pseudorandom against circuits) {lean="none: Mathlib has no Boolean circuits"}
For each $k \geq 1$ let $F_k \colon \{0, 1\}^k \times \{0, 1\}^k \to \{0, 1\}$ be a function. For a *key* $y \in \{0, 1\}^k$ let $f_y(x) = F_k(y, x)$. The family $F$ is *in $\mathrm{P/poly}$* if the size of $F_k$ is bounded by a polynomial in $k$.

A *test* is a circuit $C$ without inputs that may have gates for an oracle with $k$ input nodes. Such a gate counts as $k + 1$ gates. We write $C^g$ for its value if each oracle gate applies the function $g$ of $k$ variables. Let $\varepsilon > 0$. The family is a [[pseudorandom-circuit-family|**pseudorandom function family against circuits**]] of size $2^{k^\varepsilon}$ if for all large $k$ and all tests $C$ of size at most $2^{k^\varepsilon}$
$$ \left| \Pr_y [ C^{f_y} = 1 ] - \Pr_g [ C^g = 1 ] \right| < 2^{-k^\varepsilon} . $$ {#eq:barr-gap}
Here $y$ is uniform in $\{0, 1\}^k$, and $g$ is uniform among all functions of $k$ variables.
:::

There are only $2^k$ functions $f_y$ among $2^{2^k}$ functions. A test without a bound for its size recognizes them by a long list. So the bound is necessary.

O. Goldreich, S. Goldwasser and S. Micali build pseudorandom functions from any pseudorandom generator [@goldreichgoldwassermicali1986]. The volume on cryptography (C9) has the construction and its proof. By the same proof a generator that is hard for circuits of size $2^{k^{\varepsilon}}$ gives a family as in @def:barr-family, perhaps with a smaller $\varepsilon$. We use the family only as an assumption. It is a strong one: it implies $\mathrm{NP} \not\subseteq \mathrm{P/poly}$. To see this, fix $2k$ words $x_i$, with $k \geq 3$. The question "does some key $y$ give the values $f_y(x_i) = b_i$ for all $i$?" is in $\mathrm{NP}$, if the circuit of $F_k$ is a part of the input. With small circuits for $\mathrm{NP}$ there is a small test that asks for the values $b_i$ and answers this question. It accepts each $f_y$. It accepts a random function with probability at most $2^k \cdot 2^{-2k} = 2^{-k}$.

::: example ex:barr-toy (A family of eight functions)
For $k = 3$ let $f_y(x) = (x_1 \oplus y_1)(x_2 \oplus y_2) \oplus x_3 \oplus y_3$. These eight functions are different, and two gates are enough for each one. As a test take "the size of $f$ is larger than $2$" of @ex:barr-small. It accepts a random function with probability $\frac{13}{32}$ and no $f_y$, so the gap is $\frac{13}{32}$ (@fig:barr-distinguish).
:::

::: figure fig:barr-distinguish {fig=d14-barr-distinguish width=0.9}
Truth tables of functions of three variables, one in each row. Left, eight random functions. Right, the eight functions $f_y$ of @ex:barr-toy. A mark shows that the test "larger than two gates" accepts.
:::

The program computes the two probabilities. A `Table` holds the eight values of a function of three variables as the bits of a number. The function `keyed` returns the table of $f_y$ for the key with the number `key`.

```go file=examples/D14/barriers/distinguish.go region=gap
// Gap returns how often the test accepts a random function of three variables, and how often it
// accepts the function of a random key with k letters.
func Gap(test func(Table) bool, k int, keyed func(key int) Table) (random, family float64) {
    for f := range 256 {
        if test(Table(f)) {
            random += 1.0 / 256
        }
    }
    for y := range 1 << k {
        if test(keyed(y)) {
            family += 1 / float64(int(1)<<k)
        }
    }
    return random, family
}
```

## The theorem

::: theorem thm:barr-razborov-rudich (Razborov and Rudich) {lean="none: Mathlib has no Boolean circuits"}
Suppose that for some $\varepsilon > 0$ there is a family in $\mathrm{P/poly}$ that is pseudorandom against circuits of size $2^{k^\varepsilon}$. Then no natural property is useful against $\mathrm{P/poly}$.
:::

A natural property reads the whole truth table. For functions of $k$ variables this takes time $2^{O(k)}$, and a test may only have size $2^{k^\varepsilon}$. So we cut the functions to so few variables $m$ that $2^{O(m)}$ is allowed. But $m$ stays a power of $k$, and so a size that is polynomial in $k$ is also polynomial in $m$.

::: proof
A smaller $\varepsilon$ gives a weaker condition, so let $\varepsilon \leq 1$. Suppose that $\mathcal{P}$ is natural and useful against $\mathrm{P/poly}$.

*The cut.* For $k \geq 1$ let $m = \lceil k^{\varepsilon/2} \rceil$, so $m \leq k \leq m^{2/\varepsilon}$. A function $g$ of $k$ variables gives the function $g'(z) = g(z \, 0^{k-m})$ of $m$ variables. If $g$ is uniform, then $g'$ is uniform too, because its values are $2^m$ different values of $g$.

*The test.* Let $C^g$ compute the table of $g'$ with $2^m$ oracle gates and then decide if $g' \in \mathcal{P}_m$. The oracle gates count as $2^m (k + 1)$ gates. Condition 1 and @thm:ckts-from-machines give a circuit of size $2^{O(m)}$ for the decision. Since $k \leq m^{2/\varepsilon}$, there is a constant $a$ such that $C$ has at most $2^{am}$ gates for all large $k$. And $a m \leq a (k^{\varepsilon/2} + 1) \leq k^\varepsilon$ for all large $k$. So $C$ is an allowed test.

*Random functions.* By Condition 2 we have $\Pr_g[C^g = 1] \geq 2^{-cm}$ for all large $k$.

*Functions of the family.* Let $F_k$ have size at most $k^b$ for all large $k$. Put the key $y$ and the letters $0^{k-m}$ into this circuit as constants. This costs no gate. So $f_y'$ has size at most $k^b \leq m^{2b/\varepsilon}$, for every key $y$. By Condition 3 with an exponent of at least $2b/\varepsilon$, no $f_y'$ is in $\mathcal{P}_m$ if $k$ is large. So $\Pr_y[C^{f_y} = 1] = 0$.

The difference in @eq:barr-gap is at least $2^{-cm}$. For large $k$ we have $c m \leq k^\varepsilon$, so the difference is at least $2^{-k^\varepsilon}$. This is a contradiction.
:::

Razborov and Rudich start from a pseudorandom generator, and they build the function family inside their proof [@razborovrudich1997]. We take the family as the assumption.

The proof needs only one large $k$. For each $m$ some $k$ has $\lceil k^{\varepsilon/2} \rceil = m$. So the theorem stays true if a property is useful for infinitely many $n$ only.

::: pitfall pit:barr-natural (What the theorem does not say)
The theorem does not say that lower bounds are false or cannot be proved. Under its assumption even $\mathrm{NP} \not\subseteq \mathrm{P/poly}$ is true, as we saw above. It says that a proof of a bound above each polynomial must avoid one of the conditions: its property is rare, or it is hard to decide from the table.
:::

The assumption is itself a lower bound, for the task to recognize the family. So one strong lower bound, if it is true, closes a way to prove others.

::: check chk:barr-razborov-rudich
1. Why does the proof not take $m = k$? Which step fails?
2. Why must the condition "useful" speak about each exponent, and not only about one?
3. Let $\varepsilon = \frac12$ and $k = 10^8$. Compute $m$, and compare $2^m$ with $2^{k^\varepsilon}$.
:::
