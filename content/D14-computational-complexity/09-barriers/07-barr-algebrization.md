---
title: Algebrization
---

Shamir's theorem in Chapter 10 says that $\mathrm{PSPACE}$ has interactive proofs. Its proof does not relativize. It replaces a formula by a polynomial and asks for values at points that are not words of $0$ and $1$. S. Aaronson and A. Wigderson asked in 2009 if this new tool is enough for $\mathrm{P} \neq \mathrm{NP}$ [@aaronsonwigderson2009]. For the test we give a machine more than an oracle: it may also ask a polynomial that extends the oracle.

## Polynomials that extend an oracle

We need all finite fields. Let $p$ be a prime and $\mu$ a monic irreducible polynomial over $\mathbb{F}_p$. The pair $(p, \mu)$ stands for the field $K = \mathbb{F}_p[t]/(\mu)$. Its elements are the lists of $\deg \mu$ residues modulo $p$. For $\mu = t$ this is $\mathbb{F}_p$ itself. Each finite field is isomorphic to such a $K$. The letters $0$ and $1$ of a word are the elements $0$ and $1$ of $K$.

::: definition def:barr-extension (Low-degree extension) {lean="none: Mathlib has no oracle machines; polynomials are MvPolynomial"}
Let $A \subseteq \{0, 1\}^*$. A [[low-degree-extension|**low-degree extension**]] $\tilde A$ of $A$ gives for each $n \geq 0$ and each field $K$ as above a polynomial $\tilde A_{n, K}$ in $n$ variables over $K$, such that

1. the degree in each variable is at most $2$;
2. for each word $w \in \{0, 1\}^n$ the value $\tilde A_{n,K}(w)$ is $1$ if $w \in A$ and $0$ if $w \notin A$.

A *question* to $\tilde A$ is a word $\langle p, \mu, x_1, \dots, x_n \rangle$ with $x_i \in K$, where all residues are written in binary. If a machine asks, the answer $\tilde A_{n,K}(x_1, \dots, x_n)$ replaces the question on the query tape in one step. A word that is not a question gets the empty word as the answer.
:::

Aaronson and Wigderson allow any constant in place of $2$.

There are many such extensions. The polynomials for different $n$ and $K$ have nothing to do with each other away from the words. The classes $\mathrm{P}^{\tilde A}$, $\mathrm{NP}^{\tilde A}$ and so on are defined as for an oracle. In polynomial time a machine can use fields with up to $2^{q(n)}$ elements, for a polynomial $q$. A question at a word gives the oracle $A$ back, so $\mathrm{P}^A \subseteq \mathrm{P}^{\tilde A}$ and $\mathrm{NP}^A \subseteq \mathrm{NP}^{\tilde A}$.

One extension is the simplest. For $w \in \{0, 1\}^n$ let
$$ \delta_w(x) = \prod_{w_i = 1} x_i \prod_{w_i = 0} (1 - x_i) , \qquad \tilde A_{n,K}(x) = \sum_{w \in A, \, |w| = n} \delta_w(x) . $$ {#eq:barr-multilinear}
The polynomial $\delta_w$ is $1$ at $w$ and $0$ at all other words. All these polynomials are *multilinear*: the degree in each variable is at most $1$. A multilinear polynomial is fixed by its values at the $2^n$ words. In fact each choice of values comes from a sum of the $\delta_w$, and the space of multilinear polynomials has the dimension $2^n$, one for each product of different variables. So the map to the values is onto and between spaces of equal dimension, and it is a bijection.

::: example ex:barr-five (Two bits over the field with five elements)
Let $f$ have the values $f_{00}, f_{01}, f_{10}, f_{11} \in \mathbb{F}_5$ at the four words. The multilinear extension $q$ is
$$ q(x) = (1 - x_1)(1 - x_2) f_{00} + (1 - x_1) x_2 f_{01} + x_1 (1 - x_2) f_{10} + x_1 x_2 f_{11} . $$
At $(3, 3)$ we have $1 - 3 = 3$, and each of the four weights is $3 \cdot 3 = 4$. So $q(3, 3) = 4 \, (f_{00} + f_{01} + f_{10} + f_{11})$. One question gives the sum of all four values modulo $5$.
:::

The program computes such a value for a prime `p`. The slice `f` has the $2^n$ values in the order of the binary numbers, and `x` is the point. In each round one variable gets its value, and the list becomes half as long.

```go file=examples/D14/barriers/extension.go region=extend
// Extend returns the value at x of the multilinear polynomial over F_p with the values f on the
// words. The entry f[i] belongs to the word that writes i in binary with len(x) letters.
func Extend(p int, f, x []int) int {
    v := slices.Clone(f)
    for _, a := range x {
        h := len(v) / 2
        for i := range h {
            v[i] = (v[i] + a*(v[h+i]-v[i]+p)) % p
        }
        v = v[:h]
    }
    return v[0]
}
```

## Statements that algebrize

::: definition def:barr-algebrize (Algebrization) {lean="none: Mathlib has no classes defined by time"}
Let $\mathcal{C}$ and $\mathcal{D}$ be two classes that are defined by machines or circuits.

1. The statement $\mathcal{C} \subseteq \mathcal{D}$ *algebrizes* if $\mathcal{C}^A \subseteq \mathcal{D}^{\tilde A}$ for each set $A$ and each low-degree extension $\tilde A$ of $A$.
2. The statement $\mathcal{C} \not\subseteq \mathcal{D}$ *algebrizes* if $\mathcal{C}^{\tilde A} \not\subseteq \mathcal{D}^A$ for each set $A$ and each low-degree extension $\tilde A$ of $A$.
:::

Only one side may ask the polynomial. It is the side that makes the statement easier to satisfy. This test is called [[algebrization|**algebrization**]]. Suppose that $\mathcal{C} \subseteq \mathcal{D}$ holds with every oracle and that $\mathcal{D}^A \subseteq \mathcal{D}^{\tilde A}$. Then $\mathcal{C}^A \subseteq \mathcal{D}^A \subseteq \mathcal{D}^{\tilde A}$, so the statement algebrizes. In the same way a separation $\mathcal{C} \not\subseteq \mathcal{D}$ that holds with every oracle algebrizes, if $\mathcal{C}^A \subseteq \mathcal{C}^{\tilde A}$. The new test is therefore weaker, and more proofs pass it.

## Neither answer algebrizes

The proof of Baker, Gill and Solovay hides a word that the machine did not ask. Now the machine asks points anywhere in $K^n$, and each value depends on the whole polynomial. The next lemma still hides a word. It is a count of dimensions.

::: lemma lem:barr-hide (A word hidden from all fields) {lean="none: linear algebra over many fields at once; the parts are in Mathlib"}
Let $n \geq 1$. For each field $K$ let $Q_K \subseteq K^n$ be a finite set, and let all these sets together have fewer than $2^n$ elements. Then there is one word $w \in \{0, 1\}^n$ with the following property for all $K$ at the same time. Some polynomial $r_K$ over $K$ of degree at most $2$ in each variable is $1$ at $w$, is $0$ at all other words, and is $0$ on $Q_K$.
:::

::: proof
Fix $K$. The multilinear polynomials form a space of dimension $2^n$, and they correspond to their values at the words, as we saw above. Let $U_K$ be the subspace of those that are $0$ on $Q_K$. Each point gives one linear equation, so $\dim U_K \geq 2^n - |Q_K|$.

Let $Z_K$ be the set of words at which *all* polynomials of $U_K$ are $0$. An element of $U_K$ is fixed by its values at the other words, so $\dim U_K \leq 2^n - |Z_K|$. Together $|Z_K| \leq |Q_K|$.

So the sets $Z_K$ together have fewer than $2^n$ words. Take a word $w$ that is in no $Z_K$. For each $K$ there is a $q \in U_K$ with $q(w) \neq 0$. Let $r_K = q(w)^{-1} \, q \, \delta_w$. This product of two multilinear polynomials has degree at most $2$ in each variable. It is $0$ on $Q_K$ because of $q$. At the words it has the values of $\delta_w$ because of the factor $q(w)^{-1}$.
:::

::: example ex:barr-three (Three questions over the field with five elements)
Let $n = 2$, and let a machine ask the points $(3, 3)$, $(2, 4)$ and $(0, 3)$ over $\mathbb{F}_5$. The polynomial
$$ q = 1 + 2 x_1 + 3 x_2 + x_1 x_2 $$
is zero at all three points, since the values are $25$, $25$ and $10$. At the words $00, 01, 10, 11$ it has the values $1, 4, 3, 2$. So each word can be hidden. For $w = 01$ we have $q(w)^{-1} = 4$, and
$$ r = 4 \, q \, (1 - x_1) \, x_2 $$
is $1$ at $01$, and $0$ at the other three words and at the three questions (@fig:barr-extension). For the machine the set $\{01\}$ looks like the empty set.
:::

::: figure fig:barr-extension {fig=d14-barr-extension width=0.95}
The plane $\mathbb{F}_5^2$ with the values of two polynomials. Both are $1$ at $01$ and $0$ at the other three words, which are the framed cells at the lower left. Left, the multilinear extension $\delta_{01}$. Right, the polynomial $r$ of @ex:barr-three with degree $2$ in each variable. Circles mark the three questions, and there $r$ is $0$.
:::

::: theorem thm:barr-algebrization (Aaronson and Wigderson) {lean="none: Mathlib has no classes defined by time"}
1. There are a set $A$ and a low-degree extension $\tilde A$ of $A$ with $\mathrm{NP}^A \not\subseteq \mathrm{P}^{\tilde A}$.
2. There are a set $A$ and a low-degree extension $\tilde A$ of $A$ with $\mathrm{NP}^{\tilde A} \subseteq \mathrm{P}^A$.

So neither $\mathrm{NP} \subseteq \mathrm{P}$ nor $\mathrm{NP} \not\subseteq \mathrm{P}$ algebrizes.
:::

::: proof (of Part 1)
As in @sec:phie-two-oracles let $P_1, P_2, \dots$ be a list of all deterministic machines that ask a low-degree extension, with clocks $p_1, p_2, \dots$. We build $A$ and $\tilde A$ in stages, so that no $P_i$ decides $L_A = \{ 1^n : A \text{ has a word of length } n \}$. This set is in $\mathrm{NP}^A$.

At the start $A = \emptyset$, and all polynomials are $0$. In stage $i$ choose $n_i$ with the conditions of @eq:phie-stage: it is larger than $n_{i-1}$ and all $p_j(n_j)$ with $j < i$, and $p_i(n_i) < 2^{n_i}$. Run $P_i$ on $1^{n_i}$ with the present polynomials.

- If $P_i$ accepts, change nothing.
- If $P_i$ rejects, let $Q_K$ be the set of points in $K^{n_i}$ that it asked over the field $K$. All these sets together have at most $p_i(n_i) < 2^{n_i}$ elements. Take $w$ and the polynomials $r_K$ of @lem:barr-hide. Put $w$ into $A$, and let $\tilde A_{n_i, K} = r_K$ for all $K$.

After the change, all polynomials still extend $A$. The run of $P_i$ on $1^{n_i}$ stays the same. Its questions in $n_i$ variables had the answer $0$ and still have it, and by induction over the steps it asks the same questions as before. Later stages change only polynomials in more than $p_i(n_i)$ variables. A question about them has more than $p_i(n_i)$ letters, so this run does not ask one.

With the final $A$ and $\tilde A$ the machine $P_i$ is wrong on $1^{n_i}$: it accepts if $A$ has no word of length $n_i$, and it rejects if $A$ has one. So $L_A \notin \mathrm{P}^{\tilde A}$.
:::

::: proof (of Part 2)
Let $A = \mathrm{TQBF}$, and let $\tilde A$ be the multilinear extension of @eq:barr-multilinear over each $K$. We show that $\tilde A$ can be computed in polynomial space. Given a word, first check that it is a question. For this, test all possible divisors of $p$ and of $\mu$. Then go through all words $w \in \{0, 1\}^n$ one after the other. For each $w$ decide if $w \in \mathrm{TQBF}$ (@thm:spcx-tqbf). If yes, compute $\delta_w(x)$ with $n$ multiplications in $K$ and add it to the sum. Only one element for the sum and one for the product stay on the tape, and the length of an element is polynomial in the length of the question.

A machine for a set in $\mathrm{NP}^{\tilde A}$ runs in polynomial time, so its questions have polynomial length. A deterministic machine goes through all paths and computes all answers itself, in polynomial space. So $\mathrm{NP}^{\tilde A} \subseteq \mathrm{PSPACE}$. By @thm:phie-baker-gill-solovay $\mathrm{PSPACE} = \mathrm{P}^{\mathrm{TQBF}} = \mathrm{P}^A$.
:::

## Why the proof uses degree 2

With multilinear polynomials only, this proof of the first part fails, because the set $L_A$ becomes easy. Aaronson and Wigderson prove the first part for multilinear extensions too, with another set and another method [@aaronsonwigderson2009]. In @ex:barr-five the point $(3, 3)$ is $(\frac12, \frac12)$, since $2 \cdot 3 = 1$ in $\mathbb{F}_5$.

::: proposition prop:barr-point (One point gives the sum) {lean="none: a finite sum of products; Mathlib has no oracle machines"}
Let $q$ be a multilinear polynomial in $n \geq 1$ variables over $\mathbb{F}_p$ with an odd prime $p$. Then
$$ q \big( \tfrac12, \dots, \tfrac12 \big) = 2^{-n} \sum_{w \in \{0, 1\}^n} q(w) . $$
So if $\tilde A$ is the multilinear extension of $A$, then $L_A = \{ 1^n : A \text{ has a word of length } n \}$ is in $\mathrm{P}^{\tilde A}$, for each set $A$.
:::

::: proof
We have $q = \sum_w q(w) \, \delta_w$, and each $\delta_w$ has the value $2^{-n}$ at this point, since $1 - \frac12 = \frac12$.

Let $a \leq 2^n$ be the number of words of length $n$ in $A$. For an odd prime $p$ one question gives $2^{-n} a$ modulo $p$, so it tells if $p$ divides $a$. Ask this for the first $n$ odd primes. Their product is at least $3^n > 2^n$. So all of them divide $a$ only if $a = 0$. By @lem:spcx-primes these primes are bounded by a polynomial in $n$, and trial division finds them. For $n = 0$ one question to $\tilde A_{0,K}$ is enough.
:::

A field of characteristic $2$ has no point $\frac12$. For such a field the proposition says nothing. The lemma has no exception for these fields, since it never divides by $2$.

::: pitfall pit:barr-algebrize (A class has no polynomial)
In $\mathrm{P}^{\tilde A}$ the polynomial extends the oracle $A$. It does not extend the set that the machine decides. The tilde belongs to $A$ and to nothing else.
:::

::: check chk:barr-algebrization
1. Compute the multilinear extension of $f(x_1, x_2) = x_1 \vee x_2$ at the point $(3, 3)$ over $\mathbb{F}_5$, in two ways.
2. In the proof of Part 1 of @thm:barr-algebrization, why must one word $w$ work for all fields?
3. Why does the proof of Part 1 not work with the multilinear polynomial $\delta_w$ in place of $r_K$?
:::
