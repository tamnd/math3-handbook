---
title: Inductive constructions
---

An inductive construction builds the object for $n + 1$ from the object for $n$. The proof that the object is right follows the same induction. This section builds two lists of binary words in this way. A binary word of length $d$ is a string of $d$ bits, each 0 or 1, and there are $2^d$ of them.

## The Gray code

Can we list all binary words of length $d$ so that each word differs from the next one in exactly one place? In D1 this is a Hamiltonian cycle of the hypercube $Q_d$, and @exr:conn-gray-code asks for one. Here is the construction by reflection.

::: definition def:cons-gray (The reflected Gray code)
The reflected Gray code $G_d$ is a list of the binary words of length $d$. The list $G_1$ is $0, 1$. For $d \ge 1$, the list $G_{d+1}$ is the list $G_d$ with a 0 put in front of each word, followed by the list $G_d$ in reverse order with a 1 put in front of each word.
:::

So $G_2$ is $00, 01, 11, 10$, and $G_3$ is $000, 001, 011, 010, 110, 111, 101, 100$. @fig:cons-gray shows the lists and the cycle that $G_3$ makes on the cube.

::: figure fig:cons-gray {fig=d11-cons-gray}
Left: the codes $G_1$, $G_2$ and $G_3$. Each code is the one before it, followed by its mirror image with a 1 in front; the dashed lines mark the mirror. Right: the cube $Q_3$ with a word of 3 bits at each corner. The code $G_3$ is a cycle through all eight corners, drawn with heavy edges.
:::

::: proposition prop:cons-gray (The Gray code works)
For every $d \ge 1$, the list $G_d$ contains each binary word of length $d$ exactly once. Each word of $G_d$ differs from the next one in exactly one place, and the last word differs from the first one in exactly one place.
:::

::: proof
We use [[proof-by-induction|induction]] on $d$. For $d = 1$ the list is $0, 1$, and the claims hold. Assume them for $G_d$. The first half of $G_{d+1}$ holds each word that starts with 0 once, and the second half holds each word that starts with 1 once. Inside each half, two neighbours have the same first bit, and the rest of the words are neighbours in $G_d$, so they differ in one place. Where the halves meet, the words are $0w$ and $1w$, where $w$ is the last word of $G_d$. They differ only in the first place. The last word of $G_{d+1}$ is $1u$ and the first is $0u$, where $u$ is the first word of $G_d$, and again they differ only in the first place.
:::

::: lean prop:cons-gray
:::

The program in examples/D11/debruijn builds the code with the bits stored as an integer. The new bit is the bit of value $2^i$, and the mirror image is the list read backwards.

```go file=examples/D11/debruijn/debruijn.go region=reflect
code := []uint64{0}
for i := 0; i < d; i++ {
    top := uint64(1) << i
    for j := len(code) - 1; j >= 0; j-- {
        code = append(code, code[j]|top)
    }
}
```

The code has a short formula, which @exr:cons-gray-formula proves. Take the binary form of $t$ and the same form shifted by one place, and combine them bit by bit: two equal bits give 0, and two different bits give 1. The result is the word in place $t$ of $G_d$, counting from 0. F. Gray of the Bell Telephone Laboratories asked for a patent on this code in 1947 for pulse code communication, and got it in 1953. The idea is older.

## Words in a circle

A second list asks for more. Write $2^k$ bits around a circle. Starting at each of the $2^k$ places and reading $k$ bits clockwise gives $2^k$ words of length $k$. Can we choose the bits so that these words are all different, so that each word of length $k$ appears exactly once? For $k = 2$ the circle $0011$ gives the words $00, 01, 11, 10$. For $k = 3$ the circle $00010111$ works, as the right side of @fig:cons-de-bruijn shows.

::: definition def:cons-de-bruijn (De Bruijn sequence)
Let $k \ge 1$. A de Bruijn sequence of order $k$ is a sequence $b_1, b_2, \dots, b_{2^k}$ of bits such that the $2^k$ words $b_i b_{i+1} \dots b_{i+k-1}$, for $i = 1, \dots, 2^k$, are all different. The indices are taken modulo $2^k$, so the sequence is read around a circle.
:::

Trying bits one at a time is slow, and an early choice can block the end. The method is to turn the question into a question about graphs. The graph has an arrow for each word of length $k$, and an Eulerian circuit uses each arrow once.

We need graphs with arrows. A directed multigraph has vertices and arrows. Each arrow goes from a vertex to a vertex, possibly the same one, and two arrows may join the same pair. The out-degree of a vertex is the number of arrows that leave it, and its in-degree is the number of arrows that enter it. A loop adds one to each. An Eulerian circuit is a closed walk along the arrows, in their direction, that uses each arrow exactly once. We call the multigraph connected when it is connected after we forget the directions.

::: lemma lem:cons-directed-euler (Euler's theorem with arrows)
Let a directed multigraph be connected and have at least one arrow. If each vertex has equal in-degree and out-degree, the multigraph has an Eulerian circuit.
:::

::: proof
The proof of @thm:euler-trail works with one change. We use strong induction on the number of arrows. Start at a vertex $v$ with an arrow, and walk along unused arrows, in their direction, until no unused arrow leaves the current vertex. Suppose the walk stops at a vertex $w \ne v$. Each earlier visit of $w$ used one arrow into $w$ and one arrow out of it, and the last arrival used one more arrow into $w$. So the walk used one more arrow into $w$ than out of it. As the in-degree equals the out-degree, an unused arrow leaves $w$. This is a contradiction, so the walk stops at $v$ and is a closed walk $C$.

Remove the arrows of $C$. At each vertex, $C$ used as many arrows in as out, so the in-degree still equals the out-degree. Each component with an arrow has an Eulerian circuit by induction, and it shares a vertex with $C$, as in the proof of @thm:euler-trail. Put each of these circuits into $C$ at a shared vertex.
:::

Now the graph for the words. For $k \ge 2$ the de Bruijn graph $D_k$ has the $2^{k-1}$ words of length $k - 1$ as vertices. Each word $x = x_1 x_2 \dots x_k$ of length $k$ is an arrow from $x_1 \dots x_{k-1}$ to $x_2 \dots x_k$. In words: an arrow drops the first bit of a vertex and adds a bit at the end. The left side of @fig:cons-de-bruijn shows $D_3$.

::: figure fig:cons-de-bruijn {fig=d11-cons-de-bruijn}
Left: the de Bruijn graph $D_3$. Its vertices are the four words of 2 bits, and each word of 3 bits is an arrow from its first two bits to its last two bits. Every vertex has two arrows out and two arrows in. Right: the circle $00010111$. The words of 3 bits that start at the eight places, read clockwise, are written outside, and they are the eight words of 3 bits.
:::

::: theorem thm:cons-de-bruijn (De Bruijn sequences exist)
For every $k \ge 1$ there is a de Bruijn sequence of order $k$.
:::

::: proof
For $k = 1$ the sequence $0, 1$ works. Let $k \ge 2$. In $D_k$ the arrows out of a vertex $w$ are $w0$ and $w1$, and the arrows into $w$ are $0w$ and $1w$. So each vertex has out-degree 2 and in-degree 2. The graph is connected: from a vertex $u$ to a vertex $v$, add the $k - 1$ bits of $v$ one at a time, and after $k - 1$ arrows the walk is at $v$. By @lem:cons-directed-euler, $D_k$ has an Eulerian circuit $e_1, e_2, \dots, e_N$ with $N = 2^k$. Let $b_i$ be the last bit of the word $e_i$.

We claim that the word $e_i$ is $b_{i-k+1} \dots b_{i-1} b_i$, with indices modulo $N$. The arrow $e_{i+1}$ starts where $e_i$ ends, at the last $k - 1$ bits of $e_i$. So the first $k - 1$ bits of $e_{i+1}$ are the last $k - 1$ bits of $e_i$. In other words, the bit in place $j$ from the end of $e_{i+1}$ is the bit in place $j - 1$ from the end of $e_i$. Going back $j$ steps, the bit in place $j$ from the end of $e_i$ is the last bit of $e_{i-j}$, which is $b_{i-j}$. This proves the claim.

Each word of length $k$ is exactly one arrow, and the circuit uses each arrow once. So the words $b_{i-k+1} \dots b_i$ for $i = 1, \dots, N$ are the $2^k$ words of length $k$, each once, and $b_1, \dots, b_N$ is a de Bruijn sequence.
:::

The proof is an algorithm. Hierholzer's algorithm (@alg:hierholzer) finds the Eulerian circuit with a stack, and the last bits of the arrows give the sequence.

::: algorithm alg:cons-de-bruijn (A de Bruijn sequence)
1. if $k = 1$, return $0, 1$
2. build $D_k$: the vertices are the words of length $k - 1$, and the word $w$ has the arrows $w0$ and $w1$
3. find an Eulerian circuit $e_1, \dots, e_{2^k}$ of $D_k$ by @alg:hierholzer, with the arrows followed in their direction
4. return the last bits of $e_1, \dots, e_{2^k}$
:::

In the program a vertex is an integer below $2^{k-1}$, and its arrow with the bit $b$ goes to the vertex $2w + b$ with the top bit dropped. The array used counts the arrows that the walk has taken from each vertex, and an arrow is taken with the bit 0 first. A vertex with both arrows used leaves the stack, and the bit of the arrow that led to it goes to the output.

```go file=examples/D11/debruijn/debruijn.go region=circuit
used := make([]int, mask+1) // used[v] is the number of arrows out of v already walked: 0, 1 or 2
type step struct {
    v   uint64
    bit byte
}
stack := []step{{0, 0}}
var out []byte
for len(stack) > 0 {
    top := stack[len(stack)-1]
    if b := used[top.v]; b < 2 {
        used[top.v]++
        w := (top.v<<1 | uint64(b)) & mask
        stack = append(stack, step{w, byte(b)})
    } else {
        stack = stack[:len(stack)-1]
        if len(stack) > 0 {
            out = append(out, top.bit)
        }
    }
}
```

The output comes out backwards, as in D1, and the program reverses it. For $k = 3$ it returns $01011100$. The circle in @fig:cons-de-bruijn reads $00010111$, which is the same circle from another starting place. The tests check that the $2^k$ windows are all different for each $k$ up to 16.

The graph $D_k$ has many Eulerian circuits, so there are many de Bruijn sequences. For $k = 3$ there are two that start with $000$, namely $00010111$ and $00011101$. N. G. de Bruijn counted them in 1946 [@debruijn1946], and @exr:cons-de-bruijn-count asks for his count.

::: check chk:cons-induction
1. Write down $G_4$, and check that its first word and its last word differ in one place.
2. Find the place of the word $110$ in $G_3$, counting from 0.
3. Draw $D_2$. How many vertices and arrows does it have, and which arrows are loops?
4. Check that $0011$ is a de Bruijn sequence of order 2 and that $0101$ is not.
5. In the proof of @lem:cons-directed-euler, why can the first walk not stop at a vertex $w \ne v$?
:::
