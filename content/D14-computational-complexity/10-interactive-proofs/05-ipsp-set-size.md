---
title: How large is this set?
---

## A prover that wants a large set

You cannot count the grains of sand in a box, but you can test a claim about them. Paint a random part of the box and ask the owner for a grain in this part. If there are many grains, he finds one. If there are few, he often fails.

The random part is given by random equations. Let $S \subseteq \{0, 1\}^m$ be a set for which membership has certificates. The prover claims $|S| \geq K$. We want to reject if in fact $|S| \leq \frac K2$. Between these numbers nothing is promised. Arthur chooses $k$ random equations $a \cdot y = b$ modulo $2$ (@sec:shrp-unique), and Merlin has to send a word $y \in S$ that solves all of them, with its certificate. In other words, the random affine map $h$ from $\{0, 1\}^m$ to $\{0, 1\}^k$ must take $y$ to $0$. The bits $b$ make the target random too. In @fig:ipsp-hash the map throws the words of $S$ into $2^k$ cells, and one fixed cell is asked.

::: figure fig:ipsp-hash {fig=d14-ipsp-hash width=0.95}
The sets of @ex:ipsp-four-words under the same three random equations. The words fall into $2^3 = 8$ cells. The large set hits the heavy cell and the small set does not.
:::

::: lemma lem:ipsp-one-run (One run) {lean="none: a sum over pairs of words; Mathlib has no such statement"}
Let $K \geq 1$, let $k \geq 1$ with $2^{k-2} < K \leq 2^{k-1}$, and put $p = K / 2^k$, so $\frac14 < p \leq \frac12$. Let $S \subseteq \{0, 1\}^m$, and let $k$ independent random equations be given.

1. If $|S| \geq K$, then some word of $S$ solves all equations with probability at least $\frac34 p$.
2. If $|S| \leq \frac K2$, then this probability is at most $\frac12 p$.
:::

::: proof
By @lem:shrp-survivor a word solves all equations with probability $2^{-k}$, and two different words both do so with probability $2^{-2k}$.

*Part 2.* The union bound gives at most $|S| \, 2^{-k} \leq \frac p2$.

*Part 1.* Take $K$ elements of $S$. The probability that at least one of them is a solution is at least the sum of the $K$ probabilities minus the sum over all pairs. This is
$$ \frac{K}{2^k} - \frac{K(K-1)}{2} \cdot \frac{1}{2^{2k}} \geq p - \frac{p^2}{2} = p \Bigl( 1 - \frac p2 \Bigr) \geq \frac34 p . $$
:::

::: example ex:ipsp-four-words (Four words against two)
Let $m = 3$ and $K = 4$. Then $k = 3$ and $p = \frac12$. So a set with at least four words gives a solution with probability at least $\frac38$, and a set with at most two words with probability at most $\frac14$.

There are $2^{12} = 4096$ lists of three equations for words with three bits. The set $\{000, 001, 010, 100\}$ has a solution for $1695$ of them, a share of $0.413\ldots$. The set $\{000, 001\}$ has one for $960$, a share of $\frac{15}{64} = 0.234\ldots$.
:::

## The protocol

::: theorem thm:ipsp-set-lower-bound (Goldwasser, Sipser) {lean="none: a statement about games with coins"}
Let $m$ be a polynomial, and let $D \in \mathrm{P}$. For an input $x$ of length $n$ let $S_x$ be the set of all $y \in \{0, 1\}^{m(n)}$ for which some $c \in \{0, 1\}^{m(n)}$ has $\langle x, yc \rangle \in D$. Let $K_x \geq 1$ be an integer that is computed from $x$ in polynomial time. There is a protocol in the order AM that is right with probability at least $\frac23$ in both cases:

1. if $|S_x| \geq K_x$, the best Merlin makes Arthur accept;
2. if $|S_x| \leq \frac12 K_x$, Arthur rejects each Merlin.
:::

This is the [[set-lower-bound-protocol|**set lower bound protocol**]] of S. Goldwasser and M. Sipser [@goldwassersipser1986].

::: proof
Arthur computes $k$ from $K_x$ and sends the coins for $t = 600$ independent lists of $k$ equations. Merlin sends for each list a pair $(y, c)$. Arthur counts the *hits*: those lists for which $\langle x, yc \rangle \in D$ and $y$ solves all equations. He accepts if the share of the hits is at least $\frac58 p$.

For the best Merlin the hits are independent events, one for each list. By @lem:ipsp-one-run each has probability at least $\frac34 p$ in case 1 and at most $\frac12 p$ in case 2. The distance to $\frac58 p$ is $\frac18 p > \frac{1}{32}$. By @thm:hoeffding the error is at most
$$ e^{-2t / 1024} = e^{-1200/1024} = 0.309\ldots < \frac13 . $$
The numbers $k$ and $t$ and all words have polynomial length.
:::

The program below plays one protocol with a set that is given as a list. A word $y$ is a number whose bits are its letters. An `Equation` has the mask `A` for $a$ and the bit `B` for $b$, and `bits.OnesCount64(e.A&y)%2` is $a \cdot y$. The argument `rng` is the source of the coins. `Hits` is one run, and it takes the place of the best Merlin. `AtLeast` finds $k$ and compares the share of the hits with $\frac58 \cdot K / 2^k$, written with integers.

```go file=examples/D14/interactive/setsize.go region=setsize
// Equation says that the bits of A.y have the sum B modulo 2.
type Equation struct{ A, B uint64 }

// Hits draws k random equations for words of m bits, and tells if some word of the set solves all of
// them. Then the prover can send this word.
func Hits(set []uint64, m, k int, rng *rand.Rand) bool {
    eq := make([]Equation, k)
    for i := range eq {
        eq[i] = Equation{rng.Uint64N(1 << m), rng.Uint64N(2)}
    }
    for _, y := range set {
        good := true
        for _, e := range eq {
            good = good && uint64(bits.OnesCount64(e.A&y)%2) == e.B
        }
        if good {
            return true
        }
    }
    return false
}

// AtLeast is the set lower bound protocol with t runs. It accepts most of the time if the set has at
// least K >= 1 elements, and it rejects most of the time if the set has at most K/2 elements.
func AtLeast(set []uint64, m, K, t int, rng *rand.Rand) bool {
    k := 1
    for 1<<(k-1) < K { // now 2^(k-2) < K <= 2^(k-1)
        k++
    }
    hits := 0
    for range t {
        if Hits(set, m, k, rng) {
            hits++
        }
    }
    return 8*hits<<k >= 5*K*t // the fraction of the hits is at least 5/8 of K / 2^k
}
```

If the gap between the two sizes is smaller than a factor $2$, use the set $S^s$ of all lists of $s$ elements of $S$. From $|S| \geq K$ against $|S| \leq \frac{K}{1 + \varepsilon}$ we get $K^s$ against at most $K^s / (1 + \varepsilon)^s$, and $(1 + \varepsilon)^s \geq 2$ for $s \geq 1 / \varepsilon$. This stays polynomial as long as $\frac1\varepsilon$ is bounded by a polynomial in $n$.

## Counting copies with their symmetries

For two graphs $G_0, G_1$ with $n$ vertices, consider all graphs $H$ on $\{1, \dots, n\}$ that are isomorphic to $G_0$ or to $G_1$. If $G_0 \not\cong G_1$, there are two families of such copies, and otherwise one. So the set should be twice as large in the first case. But the number of copies depends on the symmetries: the path has $12$ copies and the star has $4$. A second count repairs this.

::: corollary cor:ipsp-gni-am (GNI with public coins) {lean="none: Mathlib has no such classes"}
$\mathrm{GNI} \in \mathrm{AM}$.
:::

::: proof
If the numbers of vertices differ, Arthur accepts. Otherwise let $S$ be the set of all pairs $(H, \sigma)$ in which $H$ is a graph on $\{1, \dots, n\}$ with $H \cong G_0$ or $H \cong G_1$, and $\sigma$ is a symmetry of $H$, so $\sigma(H) = H$.

Fix a graph $G$ with $s$ symmetries. Two permutations $\pi$ and $\rho$ give the same copy $\pi(G) = \rho(G)$ exactly if $\rho^{-1} \circ \pi$ is a symmetry of $G$. So $G$ has $\frac{n!}{s}$ copies. Each copy $\pi(G)$ has $s$ symmetries too, namely $\pi \circ \sigma \circ \pi^{-1}$ for the symmetries $\sigma$ of $G$. So the pairs with $H \cong G$ are exactly $n!$, whatever $s$ is.

This gives $|S| = 2 \cdot n!$ if $G_0 \not\cong G_1$, and $|S| = n!$ if $G_0 \cong G_1$. Write the pairs as words of a fixed length. A certificate for $(H, \sigma) \in S$ is an index $i$ and a permutation $\pi$ with $\pi(G_i) = H$, and Arthur checks $\sigma(H) = H$ himself. Use @thm:ipsp-set-lower-bound with $K = 2 \cdot n!$, a number with $O(n \log n)$ bits.
:::

::: example ex:ipsp-pairs (Path and star again)
For the path and the star there are $12 \cdot 2 = 24$ pairs with a path and $4 \cdot 6 = 24$ pairs with a star, together $48$. For two paths there are $24$ pairs. Without the symmetries the numbers would be $12 + 4 = 16$ against $12$. With $K = 48$ we have $k = 7$, since $2^5 < 48 \leq 2^6$, and $p = \frac{48}{128} = \frac38$. One run gives a hit with probability at least $\frac{9}{32}$ against at most $\frac{3}{16}$.
:::

Goldwasser and Sipser use the lower bound for much more: each interactive proof can be turned into one with public coins and nearly the same number of rounds [@goldwassersipser1986]. We do not prove this. The protocols of the next two sections have public coins from the start.

## Is graph isomorphism NP-complete?

::: theorem thm:ipsp-gi-not-complete (Boppana, Håstad, Zachos) {lean="none: Mathlib has no such classes and no polynomial hierarchy"}
If $\mathrm{GI}$ is $\mathrm{NP}$-complete, then $\mathrm{PH} = \Sigma_2^p$.
:::

::: proof
*First, coNP is in AM.* Let $\mathrm{GI}$ be $\mathrm{NP}$-complete, and let $B \in \mathrm{coNP}$. Then there is a function $f$, computed in polynomial time, with $w \in B$ if and only if $f(w) \notin \mathrm{GI}$. Arthur computes $f(w)$. If it is not a pair of graphs, he accepts. Otherwise the protocol of @cor:ipsp-gni-am runs for the pair $f(w)$. So $B \in \mathrm{AM}$.

*Then, $\Sigma_2^p$ is in AM.* Let $A \in \Sigma_2^p$. By @def:phie-hierarchy there are a polynomial $q$ and a set $B \in \mathrm{coNP}$ with $x \in A$ if and only if some $y \in \{0, 1\}^{q(|x|)}$ has $\langle x, y \rangle \in B$. Merlin sends $y$, and then Arthur and Merlin play the protocol for $\langle x, y \rangle \in B$. For $x \in A$ the right $y$ leads to acceptance with probability at least $\frac23$. For $x \notin A$ each $y$ has probability at most $\frac13$. The order is MAM, with three messages. By @thm:ipsp-babai-moran, $A \in \mathrm{AM}$.

*The collapse.* By @thm:ipsp-am-pi-two, $\Sigma_2^p \subseteq \mathrm{AM} \subseteq \Pi_2^p$. By @thm:phie-collapse with $k = 2$, $\mathrm{PH} = \Sigma_2^p$.
:::

The second and the third step use only $\mathrm{coNP} \subseteq \mathrm{AM}$, and in this form R. B. Boppana, J. Håstad and S. Zachos proved the theorem [@boppanahastadzachos1987]. So if the hierarchy does not stop at its second level, then $\mathrm{GI}$ is a problem in $\mathrm{NP}$ that is not complete. This book proves neither $\mathrm{GI} \in \mathrm{P}$ nor the opposite. In 2016 Babai published an algorithm for $\mathrm{GI}$ that takes $2^{(\log n)^{c}}$ steps for a constant $c$ [@babai2016].

The proofs of the lemma, the theorem and the last two steps relativize. The protocol for graphs itself asks no oracle.

::: check chk:ipsp-set-size
1. The set $S$ in the proof of @cor:ipsp-gni-am has pairs $(H, \sigma)$. Why does Merlin have to prove $H \cong G_0$ or $H \cong G_1$, but not that $\sigma$ is a symmetry?
2. Let $K = 5$. What are $k$ and $p$, and what are the two bounds of @lem:ipsp-one-run?
3. Where does the proof of @thm:ipsp-gi-not-complete use a protocol with public coins?
:::
