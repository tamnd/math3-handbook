---
title: The Knuth-Morris-Pratt algorithm
---

## The shift after a mismatch

Let the pattern stand at the shift $s$, and let its first $q$ letters match, so that $t[s:s+q] = p[0:q]$. Let the next letter differ: $t_{s+q} \ne p_q$. The naive matcher moves to the shift $s + 1$ and starts again at $p_0$. A shift $s + d$ with $0 < d < q$ can be an occurrence only if $p[0:q-d] = t[s+d:s+q] = p[d:q]$, that is, only if $p[0:q]$ has a border of length $q - d$. The smallest such $d$ is $q - \pi(q)$. So the pattern can move by $q - \pi(q)$ at once. At the new shift its first $\pi(q)$ letters are already known to match, and the comparison goes on with $p_{\pi(q)}$ against the same text letter $t_{s+q}$. @fig:str-kmp-shift shows one such step.

::: figure fig:str-kmp-shift {fig=d12-str-kmp-shift width=0.85}
The pattern ababaca at the shift 0 of the text ababababacaba. Five letters match, and the text letter b at position 5 differs from c. Since $\pi(5) = 3$, the pattern moves by $5 - 3 = 2$, and its border aba lies under the last three matched letters. The next comparison is again at position 5.
:::

The text pointer never moves back. The matcher keeps one number $q$, the length of the part of $p$ that matches the text read so far, and it reads each letter of $t$ once, from left to right.

## The matcher

The **Knuth-Morris-Pratt algorithm** combines this rule with the prefix function of @alg:str-prefix-function. It reads $t_0, t_1, \dots$ in turn. A match of the next letter raises $q$ by 1, and a mismatch replaces $q$ by $\pi(q)$ and tries again. When $q$ reaches $m$, it reports an occurrence and continues from $\pi(m)$, so that overlapping occurrences are found.

::: algorithm alg:str-kmp (Knuth-Morris-Pratt matching)
Input: a text $t$ of length $n$ and a pattern $p$ of length $m \ge 1$.

1. compute $\pi$ by @alg:str-prefix-function, and set $q = 0$
2. for $i = 0, 1, \dots, n - 1$:
3. $\quad$ while $q > 0$ and $p_q \ne t_i$: set $q = \pi(q)$
4. $\quad$ if $p_q = t_i$: set $q = q + 1$
5. $\quad$ if $q = m$: report the occurrence $i - m + 1$, and set $q = \pi(m)$
:::

```go file=examples/D12/strings/kmp.go region=kmp
q := 0 // the number of letters of p matched so far
for i := 0; i < len(t); i++ {
    for {
        cmp++
        if p[q] == t[i] {
            q++
            break
        }
        if q == 0 {
            break
        }
        q = pi[q] // shift p by q - pi[q]
    }
    if q == m {
        occ = append(occ, i-m+1)
        q = pi[q]
    }
}
```

The Go loop counts each comparison of a pattern letter with a text letter, and the test checks the bound of the next theorem on random texts. The two algorithms of this section and the last have the same form. @alg:str-prefix-function is the matcher run on the pattern against itself, from the second letter on.

For a word $x$, let $\sigma(x)$ be the length of the longest prefix of $p$ that is a suffix of $x$ and is shorter than $p$. The matcher keeps $q = \sigma(t[0:i])$.

::: theorem thm:str-kmp (Correctness and cost of the matcher) {lean="none: this library has not stated the matcher of Knuth, Morris and Pratt as a program yet"}
At the start of each turn $i$ of the loop of @alg:str-kmp, $q = \sigma(t[0:i])$. The algorithm reports exactly the occurrences of $p$ in $t$, and it makes at most $2n$ comparisons of letters. With the prefix function, it runs in $O(n + m)$ steps.
:::

::: proof
For $i = 0$ the text read is empty and $q = 0$. Assume that $q = \sigma(t[0:i])$ at the start of turn $i$, and let $a = t_i$. A nonempty prefix of $p$ that is a suffix of $t[0:i+1]$ has the form $p[0:k+1]$, where $p[0:k]$ is a suffix of $t[0:i]$ with $k < m$ and $p_k = a$. The prefixes of $p$ that are suffixes of $t[0:i]$ and shorter than $p$ are $p[0:q]$ and its borders. Both are suffixes of $t[0:i]$, and any shorter one is a suffix of $p[0:q]$ and a prefix of it, so a border. By @prop:str-border-chain their lengths are $q$ and the set $\pi^*(q)$.

Line 3 runs through these lengths, longest first, and stops at the first $k$ with $p_k = a$, or at 0. Line 4 then sets $q$ to the length of the longest prefix of $p$, of length at most $m$, that is a suffix of $t[0:i+1]$. This length is $m$ exactly when $p$ ends at position $i$, and then line 5 reports it. In that case the longest shorter prefix that is a suffix is the longest border of $p$, of length $\pi(m)$. In all cases $q = \sigma(t[0:i+1])$ after line 5.

For the cost, count the comparisons as the Go function does, where the test that ends line 3 also serves for line 4. In each turn one comparison ends the work on $t_i$: a match, or a mismatch at $q = 0$. So there are $n$ of them. Every other comparison is a mismatch at $q > 0$, and it lowers $q$ by at least 1. The value $q$ starts at 0, is never negative, and rises by at most 1 for each $i$. So it falls at most $n$ times, and there are at most $n$ comparisons of the second kind. The prefix function adds $O(m)$ steps by @prop:str-prefix-function-linear.
:::

The bound is the potential argument of @prop:str-prefix-function-linear once more, with the potential $q$. One letter of the text can still cost many comparisons. For $p = a^{m-1}b$ and $t = a^{m-1}c$, the letter c walks down from $q = m - 1$ to 0 and costs $m$ comparisons. The $m - 1$ letters a before it raised $q$ and paid for that walk.

## The matcher as an automaton

The values of $q$ are the states of a machine that reads the text. From the state $q < m$, the letter $p_q$ leads to $q + 1$. Any other letter follows the link from $q$ to $\pi(q)$ and tries again, until a letter matches or the state is 0. @fig:str-automaton draws the states and links for ababaca.

::: figure fig:str-automaton {fig=d12-str-automaton width=0.9}
The states $0, \dots, 7$ of the matcher for $p = \text{ababaca}$. A solid arrow from $q$ to $q + 1$ carries the letter $p_q$. A dashed arc leads from $q$ back to $\pi(q)$, with the values $\pi(1), \dots, \pi(7) = 0, 0, 1, 2, 3, 0, 1$. The state 7, in the accent colour, means that the whole pattern has matched.
:::

The links can be followed in advance. For each state $q$ and each letter $a$, let $\delta(q, a)$ be the state after reading $a$ in the state $q$. Then $\delta(q, p_q) = q + 1$ and $\delta(q, a) = \delta(\pi(q), a)$ for the other letters, with $\delta(0, a) = 0$ for $a \ne p_0$. The table has $(m + 1)\sigma$ entries and takes $O(m\sigma)$ steps to fill. The matcher then makes exactly one step per letter of the text. This is a deterministic finite automaton for the words that end with $p$, of the kind studied in combinatorics and in computability. The prefix function stores the same machine in $O(m)$ space, whatever the size of the alphabet, at the price of a few extra steps per letter on average.

::: check chk:str-kmp
1. Run @alg:str-kmp for $p = \text{aba}$ on $t = \text{ababa}$. Give $q$ after each letter, and the occurrences.
2. In @fig:str-kmp-shift, which shifts between 0 and 2 does the matcher skip, and why can they not be occurrences?
3. Give $\delta(5, a)$, $\delta(5, b)$ and $\delta(5, c)$ for the pattern ababaca.
:::
