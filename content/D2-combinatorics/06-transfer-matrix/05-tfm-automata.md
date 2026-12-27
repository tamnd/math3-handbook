---
title: Finite automata and patterns
---

A graph of states that reads a word one letter at a time is a finite automaton. This section defines automata and the languages they accept, shows that each such language has a rational generating function, and then counts the words that avoid a given pattern. For patterns the answer has a closed form, found by Guibas and Odlyzko, and it settles a game of coin flips.

## Automata and regular languages

Fix a finite alphabet $\Sigma$ of $q$ letters. A language is a set of words over $\Sigma$, and its generating function is $\sum_n \ell_n x^n$, where $\ell_n$ is the number of its words of length $n$.

::: definition def:tfm-automaton (Finite automaton)
A **finite automaton** over $\Sigma$ is a finite set $S$ of states, a start state $s_0 \in S$, a set $F \subseteq S$ of accepting states, and a function $\delta : S \times \Sigma \to S$, the transitions. The automaton reads a word $a_1 a_2 \cdots a_n$ from the state $s_0$ through the states $s_i = \delta(s_{i-1}, a_i)$, and it accepts the word when $s_n \in F$.
:::

::: lean def:tfm-automaton
:::

We draw an automaton as a directed graph with an edge $s \to \delta(s, a)$ labelled $a$ for each state $s$ and letter $a$. Each state has $q$ edges out of it, one for each letter, so a word is the same as a walk from $s_0$ of the same length. Such automata are called deterministic, and they are the only ones we use.

::: definition def:tfm-regular-language (Regular language)
A language is a **regular language** when it is the set of words accepted by some finite automaton.
:::

::: lean def:tfm-regular-language
:::

The words with no two adjacent ones form a regular language. Its automaton has the states 0 and 1 of @fig:tfm-state-graph, the last letter, both accepting, and a third state that is not accepting and that the automaton enters at the first 11 and never leaves. The start state is 0, as if the word came after a 0.

::: theorem thm:tfm-automaton-rational (Regular languages have rational generating functions) {lean="none: needs Cramer's rule over power series for the DFA matrix"}
Let $L$ be the language of a finite automaton with the states $1, \dots, m$, and let $A$ be the $m \times m$ matrix whose entry $a_{st}$ is the number of letters $a$ with $\delta(s, a) = t$. Then
$$ \sum_{n \ge 0} \ell_n x^n = \mathbf{e}^{\mathsf T} (I - xA)^{-1} \mathbf{f} , $$
where $\mathbf{e}$ marks the start state and $\mathbf{f}$ marks the accepting states. So the generating function of $L$ is a quotient of polynomials with the denominator $\det(I - xA)$.
:::

::: proof
Each word of length $n$ gives one walk of length $n$ from $s_0$, and each such walk comes from one word, since the edges out of a state carry different letters. The word is in $L$ when the walk ends in $F$. So $\ell_n = \sum_{t \in F} (A^n)_{s_0 t}$, and @thm:tfm-transfer gives the rest.
:::

The converse fails: a rational generating function need not come from a regular language. Kleene proved in 1956 that the regular languages are those described by regular expressions, built from letters by union, concatenation and repetition. In 1959 Rabin and Scott showed that automata which may choose between several transitions accept no more languages than those of @def:tfm-automaton. This book proves neither theorem; the papers are [@kleene1956] and [@rabinscott1959].

## The automaton of a pattern

Let $w = w_1 w_2 \cdots w_k$ be a word, the pattern. A word $u$ contains $w$ when $w$ is a block of consecutive letters of $u$, and otherwise $u$ avoids $w$. To decide this while reading $u$, an automaton remembers the length of the longest prefix of $w$ that is a suffix of the letters read so far. This gives the states $0, 1, \dots, k$, where $k$ means that $w$ has occurred.

From the state $j < k$ the letter $w_{j+1}$ leads to $j + 1$. Any other letter $a$ leads to a shorter state, and we find it from a smaller case. Let $f(j)$ be the state of the automaton after it reads $w_2 \cdots w_j$, the prefix without its first letter. The longest prefix of $w$ that ends the text $w_1 \cdots w_j a$ is shorter than $j + 1$, so it is a suffix of $w_2 \cdots w_j a$, and $\delta(j, a) = \delta(f(j), a)$. The states $f(j)$ are the failure links of Knuth, Morris and Pratt, and they satisfy $f(j + 1) = \delta(f(j), w_{j+1})$. The automaton of the pattern 0110 is drawn in @fig:tfm-automaton.

::: figure fig:tfm-automaton {fig=d2-tfm-automaton width=0.95}
The automaton of the pattern 0110 over the letters 0 and 1. The state $j$ is the length of the longest prefix of 0110 that ends the text read. The forward edges read the next letter of the pattern, and the coloured edges are the steps back, found from the failure links. The state 4 accepts nothing more and keeps its edges to itself.
:::

::: algorithm alg:tfm-pattern-automaton (The automaton of a pattern)
1. input: a pattern $w_1 \cdots w_k$ over $\Sigma$; output: the transitions $\delta(j, a)$ for $0 \le j \le k$
2. $f \leftarrow 0$
3. for $j = 0, 1, \dots, k$:
4. | for each letter $a$: if $j = k$, $\delta(j, a) \leftarrow k$; else if $a = w_{j+1}$, $\delta(j, a) \leftarrow j + 1$; else if $j = 0$, $\delta(0, a) \leftarrow 0$; else $\delta(j, a) \leftarrow \delta(f, a)$
5. | if $1 \le j < k$: $f \leftarrow \delta(f, w_{j+1})$
6. return $\delta$
:::

The function `Automaton` of `examples/D2/transfer` is the algorithm with the letters indexed from 0:

```go file=examples/D2/transfer/transfer.go region=kmp
fail := 0 // the state of the automaton on w[1:q]
for q := 0; q <= k; q++ {
    delta[q] = make([]int, len(alphabet))
    for a := range alphabet {
        switch {
        case q == k:
            delta[q][a] = k
        case w[q] == alphabet[a]:
            delta[q][a] = q + 1
        case q == 0:
            delta[q][a] = 0
        default:
            delta[q][a] = delta[fail][a]
        }
    }
    if q > 0 && q < k {
        fail = delta[fail][indexOf(alphabet, w[q])]
    }
}
```

The words that avoid $w$ are the walks from 0 that stay in the states $0, \dots, k - 1$, so by @thm:tfm-automaton-rational their generating function is rational. It has a closed form, which depends on how $w$ overlaps itself.

## The correlation polynomial

::: definition def:tfm-correlation-polynomial (Correlation polynomial)
Let $w$ be a word of length $k$. The **correlation polynomial** of $w$ is
$$ c_w(x) = \sum_{i=0}^{k-1} c_i x^i , $$
where $c_i = 1$ when the last $k - i$ letters of $w$ are its first $k - i$ letters, and $c_i = 0$ otherwise.
:::

::: lean def:tfm-correlation-polynomial
:::

So $c_i = 1$ when $w$ agrees with its own copy moved $i$ places to the right, on the part where they overlap. Always $c_0 = 1$. For 0110 the copy moved 3 places overlaps in the letter 0, so $c_{0110}(x) = 1 + x^3$. For 0101 the copy moved 2 places overlaps in 01, so $c_{0101}(x) = 1 + x^2$. For 0000 every shift works and $c(x) = 1 + x + x^2 + x^3$.

::: theorem thm:tfm-pattern-avoid (Guibas and Odlyzko) {lean="none: the Guibas-Odlyzko equations, long"}
Let $w$ be a word of length $k$ over an alphabet of $q$ letters. The generating function of the words that avoid $w$ is
$$ f(x) = \frac{c_w(x)}{x^k + (1 - qx) \, c_w(x)} . $$ {#eq:tfm-pattern-avoid}
:::

::: proof
Let $g(x)$ be the generating function of the words that end with $w$ and contain it nowhere else. A word that avoids $w$ followed by one letter either avoids $w$ again or has $w$ only at its end, and each nonempty word of either kind arises once in this way. So
$$ f(x) + g(x) = 1 + q x f(x) . $$
Now take a word $u$ that avoids $w$ and append $w$. In the word $uw$ the first occurrence of $w$ ends at the position $\lvert u \rvert + k - i$ for some $i$ with $0 \le i < k$, since it cannot end inside $u$. Then the last $k - i$ letters of that occurrence are the first $k - i$ letters of $w$, so $c_i = 1$, and $uw$ is a word counted by $g$ followed by the last $i$ letters of $w$. Each word counted by $g$ and each $i$ with $c_i = 1$ give one $u$ in this way. So
$$ x^k f(x) = g(x) \, c_w(x) . $$
Put $g = x^k f / c_w$ into the first equation and solve for $f$.
:::

For $w = 11$ the correlation polynomial is $1 + x$, and @eq:tfm-pattern-avoid gives $(1 + x)/(1 - x - x^2)$, the Fibonacci numbers $1, 2, 3, 5, \dots$ again. For 0110 and 0101 the denominators are $1 - 2x + x^3 - x^4$ and $1 - 2x + x^2 - 2x^3 + x^4$, so the two patterns are avoided by different numbers of words, though they have the same length. The tests compare @eq:tfm-pattern-avoid with the automaton and with a count of all words, for patterns up to length 5.

## Waiting for a pattern

Flip a fair coin, and write 0 for heads and 1 for tails. Let $T$ be the number of flips until the pattern $w$ first appears. The words of length $n$ are equally likely, so $P(T > n) = a_n / 2^n$, where $a_n$ is the number of words of length $n$ that avoid $w$. The mean of $T$ is $\sum_{n \ge 1} n P(T = n)$, which is $\sum_{n \ge 0} P(T > n)$, by adding the terms $P(T = n)$ in the rows $j = 0, \dots, n - 1$.

::: proposition prop:tfm-waiting-time (The waiting time for a pattern) {lean="none: needs probability on words; rests on thm:tfm-pattern-avoid"}
For a pattern $w$ of length $k$ over an alphabet of $q$ letters, drawn at random, the mean number of letters until $w$ first appears is
$$ q^k c_w(1/q) = \sum_{i \,:\, c_i = 1} q^{k - i} . $$ {#eq:tfm-waiting-time}
:::

::: proof
The mean is $\sum_n a_n q^{-n} = f(1/q)$. The series converges, since in each block of $k$ letters the pattern occurs with the probability $q^{-k}$, so $P(T > jk) \le (1 - q^{-k})^j$. At $x = 1/q$ the factor $1 - qx$ is 0, so @eq:tfm-pattern-avoid gives $f(1/q) = c_w(1/q) / q^{-k}$.
:::

For a fair coin the pattern 0110 needs $16 + 2 = 18$ flips on average, and 0101 needs $16 + 4 = 20$, while 0011 needs only 16. A pattern that overlaps itself is slower to appear. Its occurrences come in clumps, as in 01010, and in a long run of flips every pattern of length 4 occurs once in 16 places on average, so the clumps must be further apart.

## Penney's game

Two players each choose a pattern of length 3, and a coin is flipped until one of the patterns appears. The player whose pattern comes first wins. Penney posed the game in 1969, and the surprise is that the second player can always choose a pattern with better odds. For two words $u$ and $v$ of length $k$, Conway's number is
$$ uv = \sum_{m=1}^{k} 2^{m-1} \, [\text{the last } m \text{ letters of } u \text{ are the first } m \text{ letters of } v] . $$

::: corollary cor:tfm-penney (Conway's rule) {lean="none: rests on the waiting time"}
Let $A$ and $B$ be two different patterns of length $k$. In fair coin flips the odds that $B$ appears before $A$ are $(AA - AB) : (BB - BA)$.
:::

::: proof
Let $f$ count the words that avoid both patterns, and let $g_A$ and $g_B$ count those that end with $A$ or with $B$ and contain neither pattern before. Append $A$ to a word $u$ counted by $f$. As in the proof of @thm:tfm-pattern-avoid, the first occurrence of either pattern in $uA$ is an $A$ or a $B$ whose last $k - i$ letters are the first $k - i$ letters of $A$. So
$$ x^k f = g_A \, c_{AA} + g_B \, c_{BA} , \qquad x^k f = g_A \, c_{AB} + g_B \, c_{BB} , $$
the second by appending $B$, where $c_{UV}(x)$ is the sum of $x^i$ over the $i$ for which the last $k - i$ letters of $U$ are the first $k - i$ letters of $V$. At $x = 1/2$, $2^k c_{UV}(1/2) = 2 \, UV$, and $g_A(1/2)$ and $g_B(1/2)$ are the probabilities $p_A$ and $p_B$ that $A$ or $B$ comes first. So $p_A \, AA + p_B \, BA = p_A \, AB + p_B \, BB$, which gives $p_B (BB - BA) = p_A (AA - AB)$.
:::

Against $A = 111$ the reply $B = 011$ has $AA = 7$, $AB = 0$, $BB = 4$ and $BA = 3$, so $B$ comes first with the odds $7 : 1$. In fact 111 comes first only if the first three flips are 111, since any earlier 0 followed by 11 makes 011 appear first. @fig:tfm-penney lists the best reply to each pattern. The replies go round in a cycle, 001 is beaten by 100, which is beaten by 110, which is beaten by 011, which is beaten by 001, so no pattern is best.

::: figure fig:tfm-penney {fig=d2-tfm-penney width=0.9}
The eight patterns of length 3 and the best reply to each in Penney's game, with the odds in favour of the reply. The reply to $a b c$ is $\bar b a b$, where $\bar b$ is the other letter. The coloured arrows form the cycle $001 \to 100 \to 110 \to 011 \to 001$, in which each pattern is beaten by the next.
:::

::: check chk:tfm-automata
1. Find the correlation polynomial of 0010, and the generating function of the binary words that avoid it.
2. What is the mean number of fair coin flips until 111 appears? Until 101?
3. Use Conway's rule to find the odds that 100 appears before 000.
:::
