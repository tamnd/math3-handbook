---
title: Codes that can be read back
---

The digits are $0, 1, \ldots, D - 1$, with $D \ge 2$. A word is a finite list of digits. We write two words side by side for the longer word that they form, so $01$ and $1$ give $011$.

::: definition def:srcd-uniquely-decodable (Uniquely decodable code) {lean="none: Mathlib has it as InformationTheory.IsUniquelyDecodable, for a set of words"}
A code for a finite or countable alphabet $\mathcal{X}$ gives each letter $x$ a nonempty word $c(x)$ of digits, its code word. The length of $c(x)$ is $\ell_x \ge 1$. The code word of a text $x_1 x_2 \ldots x_n$ is $c(x_1) c(x_2) \ldots c(x_n)$. The code is a **uniquely decodable code** if two different texts always have different code words. The texts can have any lengths $m, n \ge 1$, also with $m \ne n$.
:::

Texts of one letter are included. So different letters have different code words, and we may also say "the code $\{0, 10, 11\}$" for a set of words. The definition speaks about texts of different lengths, since the reader sees only digits and does not know how many letters there are. In code C of @sec:srcd-opening the letters have different words, but $aa$ and $c$ have the same one.

A word $u$ is a start of the word $v$ if $v = ur$ for some word $r$, which can be empty. A code is prefix-free if no code word is a start of another code word. D12 studies such codes for two digits under the name prefix codes (@def:grd-prefix-code). A prefix-free code is uniquely decodable. Of two starts of one text the shorter one starts the longer one, so only one code word starts the text. Take it away and go on. There is no delay either, because we know a code word at its last digit.

The converse is false. The code $\{0, 01, 11\}$ is not prefix-free, but the reversed words $0$, $10$, $11$ are. So we can read each text from its end. If we read from the front, we have to wait. After 0 come many digits 1, and only the number of these digits tells us whether the text starts with $0$ or with $01$.

## The test of Sardinas and Patterson

For a finite code there is a test. Compare two readings of one text. At the start one code word is longer than the other, and a rest of it hangs over. The next code word of the other reading has to match this rest.

Here is the exact rule. The first rests are the nonempty words $r$ with $c \, r = c'$ for two code words $c$ and $c'$. From a rest $s$ and a code word $c$ we get a new rest $r$ in two cases, always with $r$ nonempty: if $s \, r = c$, or if $c \, r = s$. The rests of the code are all words that we reach from the first rests in finitely many steps.

::: example ex:srcd-rests (Two small codes)
Take $\{0, 01, 11\}$. The only first rest is 1, from $0 \cdot 1 = 01$. The rest 1 starts the code word 11, and this gives the rest 1 again. There are no other rests. No rest is a code word.

Take $\{0, 01, 10\}$. Again the first rest is 1. It starts the code word 10, and this gives the rest 0. Now 0 is a code word. Follow the steps back: the text 010 has the two readings $0 \cdot 10$ and $01 \cdot 0$. @fig:srcd-rests shows both cases.
:::

::: figure fig:srcd-rests {fig=p5-srcd-rests panels=2 width=1.0}
The rests of the codes $\{0, 01, 11\}$ and $\{0, 01, 10\}$. An arrow from a rest to a rest has the code word that makes the step. From the rest 0 in the right panel the code word 01 leads back to 1. In the left panel the rest 1 comes back for ever. In the right panel the rest 0, with the double border, is a code word, so the text 010 has two readings.
:::

::: theorem thm:srcd-sardinas-patterson (Test of Sardinas and Patterson) {lean="none: not in Mathlib"}
Let $C$ be a finite set of nonempty words. The code $C$ is uniquely decodable exactly if none of its rests is a code word. The number of its rests is at most the sum of the lengths of the code words.
:::

::: proof
Each rest is the end of a code word: this holds for the first rests, and both steps keep it. A word of length $\ell$ has $\ell$ nonempty ends. This gives the bound on the number of rests.

*A rest that is a code word gives two readings.* We claim that for each rest $s$ there are code words $u_1, \ldots, u_i$ and $v_1, \ldots, v_j$ with $i, j \ge 1$, $u_1 \ne v_1$ and
$$ u_1 \ldots u_i \, s = v_1 \ldots v_j . $$ {#eq:srcd-rest}
For a first rest $c \, r = c'$ take $u_1 = c$ and $v_1 = c'$, which differ because $r$ is not empty. Now let @eq:srcd-rest hold for $s$. If $s \, r = c$, put $r$ after both sides: $u_1 \ldots u_i \, c = v_1 \ldots v_j \, r$. If $c \, r = s$, then $u_1 \ldots u_i \, c \, r = v_1 \ldots v_j$. In both cases the new rest $r$ has an equation of the same form, and $u_1$ and $v_1$ are still the first words. This proves the claim. If $s$ itself is a code word, @eq:srcd-rest gives one text two readings that differ in the first word. So $C$ is not uniquely decodable.

*Two readings give such a rest.* Let some text have two different readings. Take away equal code words at the start. One reading cannot end before the other, because the words are not empty. So we get a text with two readings whose first words differ. Among all these texts let $t$ be a shortest one. Mark in $t$ the places where a code word of one of the readings ends. Both readings end at the end of $t$. At no earlier place do both have a mark, since the part of $t$ up to this place would be a shorter text of the same kind.

Let $m_1 < m_2 < \cdots < m_N$ be the marked places, where $m_N$ is the end of $t$. For $k < N$ the mark $m_k$ belongs to one reading. In the other reading a code word goes over the place $m_k$. Let $f_k > m_k$ be its end, and let $s_k$ be the part of $t$ from $m_k$ to $f_k$. We show that each $s_k$ is a rest, and that $s_{N-1}$ is a code word.

For $k = 1$ the two code words both start at the start of $t$. The shorter one ends at $m_1$ and the longer one ends at $f_1$, so $s_1$ is a first rest. For the step let $c$ be the code word that starts at $m_k$, in the reading of this mark, and let $g$ be its end. Then $m_{k+1}$ is the smaller one of $g$ and $f_k$.

- If $g < f_k$, then $s_k = c \, r$, where $r$ is the part from $g$ to $f_k$. So $r = s_{k+1}$ is a rest.
- If $g > f_k$, then $c = s_k \, r$, where $r$ is the part from $f_k$ to $g$. Again $r = s_{k+1}$ is a rest.
- If $g = f_k$, both readings have a mark there, so this is the end of $t$. Then $k = N - 1$ and $s_k = c$.

The third case comes at the end, and there the rest $s_{N-1}$ is a code word.
:::

This is the **Sardinas-Patterson test**. It ends, since there are finitely many rests. The program follows the rule line by line. The first loops look at $\lvert C \rvert^2$ pairs of code words, and the main loop looks at each pair of a rest and a code word once.

```go file=examples/P5/coding/coding.go region=rests
// Rests returns the rests of the code in the order in which they are found,
// and true if no rest is a code word, so if the code is uniquely decodable.
func Rests(code []string) (rests []string, ok bool) {
    add := func(long, short string) { // the rest of long after short
        r, found := strings.CutPrefix(long, short)
        if found && r != "" && !slices.Contains(rests, r) {
            rests = append(rests, r)
        }
    }
    for _, c := range code {
        for _, d := range code {
            add(d, c)
        }
    }
    for i := 0; i < len(rests); i++ { // the list grows inside the loop
        for _, c := range code {
            add(c, rests[i])
            add(rests[i], c)
        }
    }
    for _, r := range rests {
        if slices.Contains(code, r) {
            return rests, false
        }
    }
    return rests, true
}
```

For infinite codes the proof still holds, but the list of rests can be infinite, and then the program does not end.

::: check chk:srcd-codes
1. A prefix-free code has no rests at all. Why?
2. Apply the test to $\{1, 011, 01110\}$ and, if it fails, find a text with two readings.
3. Is $\{0, 1, 2\}$ with one added word $w$ over the digits 0, 1, 2 ever uniquely decodable?
:::
