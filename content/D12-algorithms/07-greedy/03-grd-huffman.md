---
title: Huffman codes
---

## Prefix codes and trees

A computer stores text as strings of bits. A code of fixed length gives each of $n$ letters a word of $\lceil \log_2 n \rceil$ bits. The word "abracadabra" has the five letters $a, b, c, d, r$, so a fixed code needs 3 bits per letter and 33 bits in all. But $a$ occurs five times and $c$ once. A code with short words for frequent letters and long words for rare letters can do better. The words must still be read back without separators, and prefix codes make this possible.

::: definition def:grd-prefix-code (Prefix code)
A binary code gives each letter of an alphabet a nonempty word over $\{0, 1\}$, its code word. It is a **prefix code** if no code word is a prefix of another code word. For frequencies $f_1, \dots, f_n > 0$ of the letters and code words of lengths $\ell_1, \dots, \ell_n$, the cost of the code is $\sum_i f_i \ell_i$.
:::

::: lean def:grd-prefix-code
:::

A prefix code is a binary tree. Start at the root, and go to the left child for 0 and to the right child for 1. Each code word leads to a node, and the prefix condition says that no code word leads to an ancestor of another. So we may take the code words to be the leaves, and the length $\ell_i$ is the depth of the leaf $i$. To read a string, walk down from the root, output a letter at each leaf, and jump back to the root. The cost is the number of bits of a text in which the letter $i$ occurs $f_i$ times.

An optimal tree is full: each inner node has two children. Indeed, if a node has one child, then that child and its subtree can move up one level. This shortens each code word below it and keeps the code a prefix code.

## The Kraft inequality

Short code words are scarce. The words of length 1 are $0$ and $1$, and if both are code words, there is no room for more. The **Kraft inequality** makes this exact.

::: proposition prop:grd-kraft (Kraft inequality)
A prefix code with the lengths $\ell_1, \dots, \ell_n$ satisfies $\sum_i 2^{-\ell_i} \le 1$. Conversely, for any positive integers $\ell_1, \dots, \ell_n$ with $\sum_i 2^{-\ell_i} \le 1$ there is a prefix code with these lengths.
:::

::: proof
Let $\ell = \max_i \ell_i$. A code word of length $\ell_i$ is a prefix of exactly $2^{\ell - \ell_i}$ words of length $\ell$. For a prefix code these sets of words are disjoint, since a word of length $\ell$ with two code words as prefixes would make the shorter one a prefix of the longer one. So $\sum_i 2^{\ell - \ell_i} \le 2^\ell$, and the inequality follows.

For the converse, sort the lengths so that $\ell_1 \le \dots \le \ell_n$, and set $c_i = \sum_{k < i} 2^{-\ell_k}$. Then $c_i < 1$ and $c_i$ is a multiple of $2^{-\ell_i}$, since $\ell_k \le \ell_i$ for $k < i$. Let the code word $i$ be the $\ell_i$ binary digits of $c_i$ after the point. The binary fractions whose digits start with this word form the interval $[c_i, c_i + 2^{-\ell_i})$. These intervals are disjoint, as $c_{i+1} = c_i + 2^{-\ell_i}$. If the code word $i$ were a prefix of the code word $j$, then $c_j$ would lie in the interval of $i$. So the code is a prefix code.
:::

::: lean prop:grd-kraft
:::

For "abracadabra", the code $a = 0$, $b = 110$, $c = 100$, $d = 101$, $r = 111$ has the Kraft sum $\frac12 + 4 \cdot \frac18 = 1$, and its cost is $5 \cdot 1 + 6 \cdot 3 = 23$ bits. The sum is 1 for every full tree, since each inner node passes its weight on to its two children.

## Huffman's algorithm

Which tree has the least cost? Huffman's algorithm builds it from the bottom. It merges the two letters of least frequency into one new letter, whose frequency is their sum, and repeats. A **Huffman code** is a code that the algorithm gives. A min-heap holds the trees of the forest, keyed by their total frequency.

::: algorithm alg:grd-huffman (Huffman's algorithm)
Input: letters $1, \dots, n$ with frequencies $f_1, \dots, f_n > 0$, with $n \ge 2$.

1. put each letter into a min-heap $Q$ as a tree with one node, keyed by its frequency
2. while $Q$ holds more than one tree:
3. $\quad$ remove the two trees $x$ and $y$ of least key from $Q$
4. $\quad$ make a new tree $z$ with the subtrees $x$ and $y$, and insert it with the key $f_x + f_y$
5. return the tree in $Q$; the left edges carry 0 and the right edges 1
:::

```go file=examples/D12/greedy/huffman.go region=huffman
h := &forest{}
for i, fi := range f {
    heap.Push(h, &node{freq: fi, letter: i})
}
for h.Len() > 1 { // merge the two trees of least frequency
    x := heap.Pop(h).(*node)
    y := heap.Pop(h).(*node)
    heap.Push(h, &node{freq: x.freq + y.freq, letter: -1, left: x, right: y})
}
```

The loop runs $n - 1$ times, and each pass makes three heap operations. So the algorithm takes $O(n \log n)$ steps (@prop:dst-heap-ops). @fig:grd-huffman shows the tree for "abracadabra". The algorithm merges $c$ and $d$ into a tree of weight 2, then $b$ and $r$ into a tree of weight 4. Then it merges these two into a tree of weight 6, and last $a$ with that tree.

::: figure fig:grd-huffman {fig=d12-grd-huffman width=0.8}
The Huffman tree of "abracadabra", with the frequencies $a = 5$, $b = 2$, $r = 2$, $c = 1$ and $d = 1$. Each node shows its weight, the inner nodes show the order of the merges, and the leaves show their code words. The tree costs 23 bits, against 33 bits for a code of fixed length.
:::

Ties may be broken in any way. Different ties give different trees, but all of them have the same, least cost. In the example, the second merge may join $b$ with the tree of $c$ and $d$. That gives $a = 0$, $r = 10$, $b = 110$, $c = 1110$ and $d = 1111$, with the cost $5 + 4 + 6 + 4 + 4 = 23$ again.

## Huffman codes are optimal

The proof has the two parts of @sec:grd-greedy. An exchange argument shows that the first merge is safe. The rest is a smaller problem of the same kind.

::: lemma lem:grd-siblings (Two rare letters are siblings) {lean="none: the statement uses optimal prefix codes as binary trees, which this library has not stated yet"}
Let $x$ and $y$ be two letters of least frequency. Some optimal prefix code has the code words of $x$ and $y$ as two leaves with the same parent, at the largest depth of the tree.
:::

::: proof
Take an optimal tree $T$. It is full, as we showed above. Let $a$ be a leaf of largest depth. Its parent has a second child $b$, and $b$ is a leaf, since a child of $b$ would be deeper than $a$. After a change of the names $a$ and $b$ we may assume that $y \ne a$. Swap $x$ with $a$. The cost changes by $(f_a - f_x)(\ell_x - \ell_a)$, where $\ell$ is the depth in $T$. The first factor is at least 0, as $f_x$ is least, and the second factor is at most 0, as $a$ is deepest. So the cost does not grow. Swap $y$ with $b$ in the same way. The new tree is optimal, and $x$ and $y$ are siblings at the largest depth.
:::

::: theorem thm:grd-huffman (Huffman codes are optimal) {lean="none: the proof needs the two rare letters of an optimal code, which this library has not stated yet"}
For $n \ge 2$ letters, @alg:grd-huffman gives a prefix code of least cost.
:::

::: proof
We use induction on $n$. For $n = 2$ the algorithm gives the code words 0 and 1, of cost $f_1 + f_2$, and every code costs at least this. Let $n \ge 3$, and let $x$ and $y$ be the two letters that the algorithm merges first. Replace them by one new letter $z$ with $f_z = f_x + f_y$. The rest of the algorithm is the algorithm on this alphabet of $n - 1$ letters, so by induction it gives an optimal tree $H'$ for it. The tree $H$ of the algorithm is $H'$ with the leaf $z$ replaced by an inner node with the children $x$ and $y$.

For any tree $T$ in which $x$ and $y$ are siblings, let $T'$ be $T$ with their parent made a leaf $z$. Then $\mathrm{cost}(T) = \mathrm{cost}(T') + f_x + f_y$, since $x$ and $y$ are one level below $z$. By @lem:grd-siblings some optimal tree $T$ has $x$ and $y$ as siblings. So
$$\mathrm{cost}(H) = \mathrm{cost}(H') + f_x + f_y \le \mathrm{cost}(T') + f_x + f_y = \mathrm{cost}(T),$$
and $H$ is optimal.
:::

How far can compression go? Let $p_i = f_i / N$, where $N = \sum_i f_i$, and let $L = \sum_i p_i \ell_i$ be the mean length of a code word. Shannon's entropy is $H = -\sum_i p_i \log_2 p_i$. Every prefix code has $L \ge H$, and the lengths $\ell_i = \lceil -\log_2 p_i \rceil$ satisfy the Kraft inequality and give $L < H + 1$. A Huffman code is at least as good as this, so it has $H \le L < H + 1$. We state these bounds without proof [@shannon1948]. For "abracadabra", $H \approx 2.040$ and $L = 23/11 \approx 2.091$ bits per letter.

::: check chk:grd-huffman
1. Is $\{0, 10, 110, 111\}$ a prefix code? Is $\{0, 01, 11\}$? Give the Kraft sum of each.
2. Build a Huffman code for the frequencies $1, 1, 1, 1$. What is its cost?
3. Lengths $1, 2, 2, 3$: is there a prefix code with them?
:::
