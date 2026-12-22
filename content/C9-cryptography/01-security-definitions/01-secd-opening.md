---
title: Ciphers that failed
---

## Ciphers that failed {#sec:secd-opening}

A message reads TLLA TL HA AOL NHAL. You know that it is English and that each letter was moved forward in the alphabet by the same number of places. Try the 26 possible moves by hand, and one of them gives MEET ME AT THE GATE. This is the shift cipher. Its key is the number of places, here 7, and an adversary who tries all keys wins.

::: definition def:secd-cipher (Symmetric cipher)
Let $\mathcal{K}$, $\mathcal{M}$ and $\mathcal{Y}$ be finite sets, of keys, messages and ciphertexts. A **symmetric cipher** $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ consists of three algorithms.

- $\mathrm{Gen}$ draws a key $k \in \mathcal{K}$ by a fixed law that gives each key a positive probability.
- $\mathrm{Enc}$ takes a key $k$ and a message $m$ and returns a ciphertext $\mathrm{Enc}(k, m) \in \mathcal{Y}$. It may use random choices of its own.
- $\mathrm{Dec}$ takes a key and a ciphertext and returns a message, with no random choice.

It is correct: $\mathrm{Dec}(k, \mathrm{Enc}(k, m)) = m$ for each $k$, each $m$ and each outcome of the choices of $\mathrm{Enc}$.
:::

The word symmetric says that both sides hold the same key. Until Chapter 5 every cipher is symmetric, and we say cipher for short. We write $k \leftarrow \mathrm{Gen}$ for a key drawn by $\mathrm{Gen}$, and $x \leftarrow S$ for a uniform choice from a finite set $S$.

Write the letters A to Z as the numbers 0 to 25. The shift cipher has $\mathcal{K} = \mathbb{Z}/26$ and adds $k$ to each letter. The substitution cipher takes as key a permutation $\pi$ of the 26 letters and replaces each letter $x$ by $\pi(x)$. It has $26! = 403291461126605635584000000$ keys, and $\log_2 26! = 88.38$. Trying them all takes 12.8 years at $10^{18}$ keys each second.

::: example ex:secd-substitution (A substitution cipher broken by letter counts)
The text of panel (a) in @fig:secd-letters tells of a merchant in Lisbon, and has 541 letters. Its ciphertext begins with `QDTKEIQFZOFSOLWGFVKGZTZGIOLWKG`. The adversary sees only the ciphertext. The letter T comes 60 times, Q 54 times, G 45 times, I 44 times. In English the letter e is the most frequent one, so T probably stands for e. Next count the groups of three letters. The group ZIT comes 12 times, and no other group comes more than 7 times. The most frequent word of English is the, it ends in e, and ZIT ends in T. So Z stands for t and I for h.

The rest is a crossword. The start now reads `??e??h??t`, and soon after it `tet?h?????the?` suggests the words to his brother. Whole words give more letters, and so the key. The attack never tries a key.
:::

One number measures how uneven the letter counts are. Let a text $s$ have $n \ge 2$ letters, with $n_j$ copies of the letter $j$. Its **index of coincidence** is the probability that two different places of $s$, chosen at random, hold the same letter:
$$ I(s) = \sum_{j=0}^{25} \frac{n_j (n_j - 1)}{n(n - 1)} . $$ {#eq:secd-coincidence}
A substitution permutes the $n_j$, so it does not change $I$. For $n$ independent letters with the law $(p_j)$, each pair of places agrees with probability $\sum_j p_j^2$, so this sum is the mean of $I$. The letter frequencies of English [@lewand2000] give $\sum_j p_j^2 = 0.0655$. Uniform letters give $1/26 = 0.0385$. The text of the example has $I = 0.0644$, and so has its ciphertext.

The Vigenère cipher tries to hide the counts. Its key is a word of $t$ letters. It adds the letters of the key to the letters of the message modulo 26, and starts the key again when it ends. With the key PRIME the index of our text falls to $0.0441$. But the letters at the places $i, i + 5, i + 10, \ldots$ all moved by the same key letter, so each such column is a shift cipher and keeps the index of English.

::: algorithm alg:secd-coincidence (The period of a Vigenère text)
1. input: a ciphertext $s$, a largest period $D$, at most half the length of $s$, and a bound $\beta$ between $0.0385$ and $0.0655$
2. for $d = 1, 2, \ldots, D$:
3. $\quad$ cut $s$ into $d$ columns, where column $i$ holds the letters at the places $i, i + d, i + 2d, \ldots$
4. $\quad$ compute the index of coincidence @eq:secd-coincidence of each column, and the mean $\mu_d$ of the $d$ numbers
5. $\quad$ if $\mu_d \ge \beta$, return $d$
6. return no period
:::

In @fig:secd-vigenere the periods 5, 10 and 15 stand out, with $\mu_5 = 0.0664$. All other means are below $0.048$. With $\beta = 0.055$ the algorithm returns 5. Then each column is a shift cipher with only 26 keys, and the shift whose letter counts fit English best gives a letter of the key. For our text the five columns spell PRIME. The method is a heuristic: it needs columns that are long enough for the counts to settle.

::: figure fig:secd-vigenere {fig=c9-secd-vigenere width=0.86}
The mean index of coincidence of the columns against the guessed period $d$, for the text of 541 letters under the Vigenère cipher with the key PRIME. The dashed lines are the values of English and of uniform letters. The multiples of the true period 5 reach the upper line.
:::

The package `games` computes the index as follows. The functions `MeanCoincidence` and `Period` carry out the algorithm.

```go file=examples/C9/games/games.go region=coincidence
// Coincidence returns the index of coincidence of s: the probability
// that two different places of s hold the same letter.
func Coincidence(s string) float64 {
    pairs := 0
    for _, n := range Counts(s) {
        pairs += n * (n - 1)
    }
    return float64(pairs) / float64(len(s)*(len(s)-1))
}
```

Each of these attacks used the way the cipher works, and only the key was unknown. Could the merchant keep the method secret too? A method is built into machines and taught to clerks. It leaks, and nobody can change it as fast as a key. In 1883 Kerckhoffs asked that a system stay safe when it falls into the hands of the enemy [@kerckhoffs1883].

::: definition def:secd-kerckhoffs (Kerckhoffs's principle)
A claim of security follows **Kerckhoffs's principle** when it holds against each adversary of the claimed class who knows the three algorithms and the law of the key. The adversary does not know the key that was drawn, nor the random choices of $\mathrm{Gen}$ and $\mathrm{Enc}$.
:::

Every definition of this book follows the principle. It also helps the defender: a public method can be tested by everybody. The programs of this book are for study only. Real programs call a tested library, such as the `crypto` packages of Go.

::: pitfall pit:secd-key-count (Many keys, no security)
A small set of keys makes a cipher weak, but a large set does not make it strong. The number of keys bounds one attack only, and the adversary chooses the attack.
:::

::: check chk:secd-opening
1. How many keys has the Vigenère cipher with a key of 5 letters, and how many shift ciphers does the adversary of @alg:secd-coincidence solve in place of them?
2. The text BANANA is enciphered by a substitution cipher. What is the index of coincidence of the ciphertext?
3. A company sells a secret method that has no key. Is it a cipher in the sense of @def:secd-cipher, and what happens when one customer reads the program?
:::
