---
title: Phrases and pointers
---

An estimator with contexts needs an order $k$ that somebody has chosen. Now we start again without any model. The idea of Ziv and Lempel is that a text with a small entropy repeats itself. So we keep all pieces that we have seen, and we describe the next piece by a pointer to an old one [@zivlempel1978].

::: definition def:lziv-parsing (Lempel-Ziv parsing) {lean="none: not in Mathlib"}
Let $x^n$ be a word over the alphabet $\mathcal{X}$. The **Lempel-Ziv parsing** cuts it from the left into phrases. Each phrase is the shortest word that starts at the present place and is not an earlier phrase. If the rest of the text is itself an earlier phrase, it is the last phrase. The number of phrases is $c(x^n)$.
:::

Take away the last letter of a new phrase. The word that remains is shorter, so it is an earlier phrase or the empty word. So each new phrase is an old phrase and one new letter. We give the empty word the number 0, and the phrases get the numbers $1, 2, \ldots$ in their order.

::: example ex:lziv-parse (Thirteen bits)
The text 1011010100010 has the phrases
$$ 1 \mid 0 \mid 11 \mid 01 \mid 010 \mid 00 \mid 10 . $$
The third phrase cannot be 1, since 1 is phrase number 1, so it is 11. The fifth starts with 01, which is phrase number 4, and takes one more letter. As pairs of an old number and a new letter the phrases are
$$ (0, 1), (0, 0), (1, 1), (2, 1), (4, 0), (2, 0), (1, 0) . $$
@fig:lziv-tree shows them as a tree. A phrase is a path from the root, and each new phrase adds one node.
:::

::: figure fig:lziv-tree {fig=p5-lziv-tree panels=3 width=1.0}
The tree of the phrases of 1011010100010, after two, four and seven phrases. A step to the left reads a 0, a step to the right reads a 1. The number in a node is the number of its phrase. To find the next phrase, walk down from the root with the letters of the text until a step is missing, and add this step.
:::

```go file=examples/P5/universal/universal.go region=parse
// Phrase is an old phrase, given by its number, and one new letter. The empty
// phrase has the number 0. The last phrase of a text can be an old phrase
// without a new letter, and then Letter is -1.
type Phrase struct{ Old, Letter int }

// Parse cuts the text x into phrases.
func Parse(x []int) []Phrase {
    type edge struct{ node, letter int }
    tree := map[edge]int{}
    var phrases []Phrase
    at := 0 // the number of the old phrase that we have read so far
    for _, a := range x {
        if next, ok := tree[edge{at, a}]; ok {
            at = next
            continue
        }
        phrases = append(phrases, Phrase{at, a})
        tree[edge{at, a}] = len(phrases)
        at = 0
    }
    if at > 0 {
        phrases = append(phrases, Phrase{at, -1})
    }
    return phrases
}
```

The program makes one step in the tree for each letter, so its time grows like $n$.

## The code word

Phrase number $j$ points to one of the numbers $0, 1, \ldots, j - 1$. We write the pointer with $\lceil \log j \rceil$ bits and the new letter with $\lceil \log m \rceil$ bits, where $m \ge 2$ is the number of letters in $\mathcal{X}$. The reader knows $j$, since he has counted the phrases. So he knows how many bits come next. The first phrase has no pointer bits.

The last phrase can be an old phrase without a new letter. Let the reader know $n$. He copies the old phrase, sees that the text has $n$ letters, and stops. So we need no mark for this case. If the reader does not know $n$, we send $n$ first. @sec:lziv-recurrence gives a code word for $n$ with about $\log n + 2 \log \log n$ bits.

Let $L(x^n)$ be the number of bits of the code word. With $c = c(x^n)$ we have $\lceil \log j \rceil < \log c + 1$ for each $j \le c$, so
$$ L(x^n) \le c \, \big( \log c + 1 + \lceil \log m \rceil \big) . $$ {#eq:lziv-length}

In @ex:lziv-parse the pointers need $0 + 1 + 2 + 2 + 3 + 3 + 3 = 14$ bits, and the letters need 7. So 13 bits become 21 bits. A short text often costs more than it saves. The code wins when most of the letters are in phrases that are longer than their cost. @fig:lziv-parsing shows this for a longer text.

::: figure fig:lziv-parsing {fig=p5-lziv-parsing width=1.0}
The parsing of 300 flips of a coin with the chance 0.1 for a 1. Each block is a phrase, and its height is the number of its letters. The line is the number of bits that the phrase costs. The last phrase is an old one, 0000. The long blocks, most of them zeros, pay for the short ones: the 300 letters need 265 bits.
:::

The reader builds the same list of phrases. Phrase $j$ is a piece of the text that he has already written, so he keeps only its two ends.

```go file=examples/P5/universal/universal.go region=decode
// Decode reads the code word of a text with n letters over an alphabet of m
// letters. It returns the text and the number of the bits that it has read.
func Decode(in []byte, n, m int) ([]int, int) {
    read, x := 0, []int{}
    next := func(size int) (v int) {
        for ; size > 0; size-- {
            v = 2*v + int(in[read])
            read++
        }
        return v
    }
    starts, ends := []int{0}, []int{0} // phrase j is x[starts[j]:ends[j]]
    for len(x) < n {
        old := next(CeilLog(len(starts)))
        starts = append(starts, len(x))
        x = append(x, x[starts[old]:ends[old]]...)
        if len(x) < n {
            x = append(x, next(CeilLog(m)))
        }
        ends = append(ends, len(x))
    }
    return x, read
}
```

The code word says at each place how many bits come next. So for a fixed $n$ no code word is the start of another one, and the code is prefix-free. It is uniquely decodable by @def:srcd-uniquely-decodable.

## How many phrases

By @eq:lziv-length the cost is about $c \log c$. How large can $c$ be? All phrases but the last one are different words. There are only $m$ words of one letter and $m^2$ words of two letters. So many phrases must be long, and long phrases use up the text.

::: lemma lem:lziv-phrase-count (The number of phrases) {lean="none: not in Mathlib"}
Let $m \ge 2$, let $n > m^4$, and put $u = \log_m n$. For each word $x^n$
$$ c(x^n) \le (1 + \delta_n) \frac nu , \qquad 1 + \delta_n = \frac u{u - 2 \log_m u} + \frac 2u + \frac un , $$ {#eq:lziv-phrase-count}
and $\delta_n \to 0$ as $n \to \infty$.
:::

::: proof
Let $k \ge 0$ be a whole number. There are $m + m^2 + \cdots + m^k < 2 m^k$ words with 1 to $k$ letters. So fewer than $2 m^k$ phrases, without the last one, have at most $k$ letters. All other phrases have more than $k$ letters. Together they have at most $n$ letters, so there are at most $\frac n{k + 1}$ of them. With 1 for the last phrase,
$$ c(x^n) \le \frac n{k + 1} + 2 m^k + 1 . $$ {#eq:lziv-count-k}

Let $v = u - 2 \log_m u$ and take $k = \lfloor v \rfloor$. We need $v > 0$. The number $u - 2 \log u$ is 0 at $u = 4$ and rises after it, since its derivative $1 - \frac{2 \log e}u$ is positive for $u \ge 4$. For $m \ge 2$ we have $\log_m u \le \log u$, and $u > 4$. So $v > 0$. Now $k + 1 > v$, and $m^k \le m^v = \frac n{u^2}$. So
$$ c(x^n) \le \frac nv + \frac{2n}{u^2} + 1 = \frac nu \Big( \frac uv + \frac2u + \frac un \Big) . $$
As $n \to \infty$, $u \to \infty$, $\frac{\log_m u}u \to 0$ and $\frac un \to 0$. So $\delta_n \to 0$.
:::

For bits the lemma gives $c \le 12488$ for $n = 10^5$. The true maximum is 8951. It belongs to a text that lists all words of one letter, then all words of two letters, and so on. The numbers $\delta_n$ go to 0 slowly: $1 + \delta_n$ is 2.07 for $n = 10^5$ and 1.86 for $n = 10^6$.

Since each phrase has a letter, $c \le n$, and $\log c \le \log n = u \log m$. So by the lemma, for $n > m^4$,
$$ \frac{c(x^n) \log c(x^n)}n \le (1 + \delta_n) \log m . $$ {#eq:lziv-worst}
In the limit no text costs more than $\log m$ bits for each letter, and this is what we pay without a code. Three texts show the range.

- The binary numbers $1, 10, 11, 100, \ldots$ up to 65535, written one after the other, have 983,041 bits. Each number is a phrase of its own. The code word has 1,048,560 bits, so the text gets 6.7 % longer.
- A million zeros have the phrases $0, 00, 000, \ldots$, in all 1414 phrases, and the last one is old. The code word has 14,920 bits.
- A million flips of a coin with the chance 0.1 have 36,679 phrases, and the code word has 0.558 bits for each letter. The entropy is 0.469. Each random text of this chapter is one run of the generator SplitMix64 with the seed 1. Another seed gives other numbers, and for short texts the difference is not small.

::: pitfall pit:lziv-family (Many programs, one name)
"Lempel-Ziv" is the name of a family. The parsing of this section is the method of 1978. The method of 1977 has no list of phrases. It points to any earlier place in a window of the text [@zivlempel1977], and @sec:lziv-recurrence studies this idea. Welch changed the method of 1978 so that no new letter is sent [@welch1984]. The theorems below are about the exact form of @def:lziv-parsing.
:::

::: check chk:lziv-parsing
1. Cut 0010111010 into phrases and write the pairs.
2. A text over 26 letters has 200 phrases. How many bits does the pair of phrase 200 cost?
3. Why is $c(x^n) \ge \sqrt{2n} - 1$ for each text?
:::
