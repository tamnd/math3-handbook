---
title: Making a law from coin flips
---

You have a fair coin, and you need a random letter: $a$ with the chance $\frac13$ and $b$ with the chance $\frac23$. No fixed number of flips can do this, since $n$ flips give only chances that are multiples of $2^{-n}$. But you may stop at a random time. How many flips do you need in the mean?

## Trees of flips

A method of this kind is a tree. Each node is a leaf, or it has two children, one for each result of a flip. The tree can be infinite. A walk starts at the root and flips the coin at each node, until it comes to a leaf. The depth of a node is the number of steps from the root, so the walk comes to a given node of depth $d$ with the chance $2^{-d}$. We always assume that the walk comes to a leaf with probability 1. The walk comes to at most one leaf, so this means
$$ \sum_{\ell} 2^{-d(\ell)} = 1 , $$
where the sum runs over all leaves $\ell$, and $d(\ell)$ is the depth. There are at most $2^d$ leaves at each depth $d$, so the leaves form a countable set.

::: lemma lem:entr-tree (Entropy of the leaf) {lean="none: planned"}
Let the walk in a tree come to a leaf with probability 1. Let $L$ be this leaf, and let $N$ be the number of flips. Then $H(L) = \mathbb{E}[N]$. This holds also when both are infinite.
:::

::: proof
The leaf $\ell$ has the chance $2^{-d(\ell)}$, and $N = d(\ell)$ there. So
$$ H(L) = \sum_\ell 2^{-d(\ell)} \log 2^{d(\ell)} = \sum_\ell 2^{-d(\ell)} d(\ell) = \mathbb{E}[N] . $$
These are the same series of nonnegative terms.
:::

Now write a letter at each leaf. The tree makes the law $p$ if the leaves with the letter $x$ have the total chance $p(x)$, for each $x$. In @fig:entr-coins the letters $a$ and $b$ alternate along an infinite path. The letter $b$ gets the chance $\frac12 + \frac18 + \frac1{32} + \cdots = \frac23$, and $a$ gets $\frac14 + \frac1{16} + \cdots = \frac13$. There is one leaf at each depth $k \ge 1$, so the mean number of flips is $\sum k \, 2^{-k} = 2$. The entropy of the letter is $h(\frac13) = 0.918$, and the entropy of the leaf is 2. The leaf knows more than the letter.

::: figure fig:entr-coins {fig=p5-entr-coins width=0.85}
A tree that makes $a$ with the chance $\frac13$ and $b$ with the chance $\frac23$. The tree goes on without end, with a leaf at each depth. The binary digits of $\frac13 = 0.010101\ldots$ and $\frac23 = 0.101010\ldots$ say which letter stands at which depth.
:::

## The cost of a law

::: theorem thm:entr-coins (Coin flips for a law) {lean="none: planned"}
Let $p$ be a law on a finite or countable alphabet.

1. For each tree that makes $p$, the mean number of flips is at least $H(p)$.
2. If $H(p) < \infty$, there is a tree that makes $p$ with a mean number of flips less than $H(p) + 2$.
:::

This is the theorem of Donald Knuth and Andrew Yao [@knuthyao1976]. The tree for part 2 comes from the binary digits. Write each chance as $p(x) = \sum_{k \ge 0} b_k(x) 2^{-k}$ with digits 0 and 1. If $p(x)$ is a multiple of some $2^{-k}$, take the finite form, as $\frac12 = 0.1$ and not $0.0111\ldots$ The digit $b_0(x)$ is 1 only for $p(x) = 1$. The tree gets one leaf with the letter $x$ at the depth $k$ for each digit $b_k(x) = 1$.

::: proof
*Part 1.* Let $\ell$ be a leaf with the letter $x$. Its chance is a part of the chance of $x$, so $2^{-d(\ell)} \le p(x)$, and $d(\ell) \ge \log(1/p(x))$. Take the mean over all leaves, first over those with the letter $x$:
$$ \mathbb{E}[N] = \sum_x \sum_{\ell \text{ has } x} 2^{-d(\ell)} d(\ell) \ge \sum_{x : p(x) > 0} p(x) \log \frac1{p(x)} = H(p) . $$

*Part 2: the tree exists.* Let $n_k = \sum_x b_k(x)$ be the number of leaves that we want at the depth $k$. All terms are nonnegative, so
$$ \sum_{k \ge 0} n_k 2^{-k} = \sum_x p(x) = 1 , $$
and each $n_k$ is finite. If $n_0 = 1$, then one letter has the chance 1. The tree is the root, and no flip is needed. Let $n_0 = 0$. We build the tree level by level. Suppose that all depths below $k$ are done, and that $r$ nodes of depth $k - 1$ are not leaves. Then there are $2r$ nodes of depth $k$. The chance to come to depth $k$ is $2r \cdot 2^{-k}$, and it is what the leaves above have left:
$$ 2 r \cdot 2^{-k} = 1 - \sum_{j < k} n_j 2^{-j} = \sum_{j \ge k} n_j 2^{-j} \ge n_k 2^{-k} . $$
So $n_k \le 2r$, and there is room for the $n_k$ leaves. The other nodes of depth $k$ get two children each. If none is left, the tree is complete. The leaves have the total chance 1, so the walk ends with probability 1. The letter $x$ gets the chance $\sum_k b_k(x) 2^{-k} = p(x)$.

*Part 2: the mean depth.* The letter $x$ adds $\nu(p(x))$ to the mean depth, where $\nu(p) = \sum_k k \, b_k 2^{-k}$ for $p = \sum_k b_k 2^{-k}$. We claim that
$$ \nu(p) < p \log \frac1p + 2p \qquad \text{for } 0 < p \le 1 . $$ {#eq:entr-digits}
For $p = 1$ this is $0 < 2$. Let $0 < p < 1$, and let the first digit 1 stand at the place $m \ge 1$. We took the finite form where there is one, so $p < 2^{-(m-1)}$, and $p \log(1/p) > (m - 1) p$. Hence
$$ \nu(p) - p \log \frac1p - 2p < \nu(p) - (m + 1) p = \sum_{k \ge m} (k - m - 1) \, b_k 2^{-k} . $$
The place $k = m$ gives $-2^{-m}$, and the place $k = m + 1$ gives 0. The later places $k = m + i$ with $i \ge 2$ give at most
$$ \sum_{i \ge 2} (i - 1) 2^{-m-i} = 2^{-m} \cdot \frac12 \sum_{j \ge 1} j \, 2^{-j} = 2^{-m} . $$
So the sum is at most 0, and @eq:entr-digits holds.

Now sum @eq:entr-digits over the support of $p$. The right side has the finite total $H(p) + 2$. The differences of the two sides are positive for each letter, so their sum is positive, also for infinitely many letters. Hence $\mathbb{E}[N] = \sum_x \nu(p(x)) < H(p) + 2$.
:::

Let $H(p)$ be finite. Then equality holds in part 1 exactly if each letter of the support has one leaf, since then $2^{-d(\ell)} = p(x)$. Such a tree exists exactly if each positive chance has the form $2^{-d}$ with a whole number $d \ge 0$. The eight horses are such a case. In @exr:entr-optimal-tree you prove that the tree of the digits is the best one for each law. So the least mean number of flips is $\sum_x \nu(p(x))$.

::: example ex:entr-die-coins (A die from a coin)
One way is to flip three times, use six of the eight results, and begin again after the other two. A round succeeds with the chance $\frac34$, so the mean is $3 \cdot \frac43 = 4$ flips.

The tree of the digits is better. We have $\frac16 = 0.0010101\ldots$ with the digit 1 at the places 3, 5, 7, and so on. So there are six leaves at each of these depths, and
$$ \mathbb{E}[N] = 6 \Big( \frac38 + \frac5{32} + \frac7{128} + \cdots \Big) = \frac{11}3 = 3.667 . $$
The entropy is $\log 6 = 2.585$. The saving comes from the two results that the first way throws away: they are still one fair bit.
:::

Can the number 2 in the theorem be smaller? No. For the law $(2^{-n}, 1 - 2^{-n})$ the digits of $1 - 2^{-n}$ are $n$ times 1, and the best tree has the mean $2 - 2^{1-n}$. For $n = 10$ this is 1.998, but the entropy is only $h(2^{-10}) = 0.011$. For one letter the cost can be far from the entropy. For a long word it cannot. Let $H(X)$ be finite. To make $n$ independent copies of $X$ in one tree, we need in the mean less than $n H(X) + 2$ flips (@ex:entr-copies). So the cost of each letter is less than $H(X) + \frac2n$.

## The program

The program does not store the tree. It keeps the number `node` of its place among the nodes of the present depth, and lets the leaves come first. If the number is smaller than $n_k$, the walk has come to a leaf.

```go file=examples/P5/entropy/entropy.go region=walk
// Walk makes a letter x with the chance w[x]/total, where total is the sum
// of the weights, and says how many fair flips it used.
func Walk(w []int, flip func() int) (letter, flips int) {
    total := 0
    rest := make([]int, len(w))
    for x := range w {
        total += w[x]
        rest[x] = w[x]
    }
    node := 0 // our place among the free nodes and leaves of this depth
    for depth := 0; ; depth++ {
        for x := range rest {
            if rest[x] >= total { // the digit of p(x) at this place is 1
                rest[x] -= total
                if node == 0 {
                    return x, depth
                }
                node--
            }
            rest[x] *= 2
        }
        node = 2*node + flip()
    }
}
```

::: check chk:entr-coins
1. Draw the best tree for the law $(\frac12, \frac14, \frac18, \frac18)$. What is its mean depth?
2. The digits of $\frac38$ and $\frac58$ are 0.011 and 0.101. Compute the least mean number of flips for the law $(\frac38, \frac58)$, and compare it with $h(\frac38) = 0.954$.
3. Why does the proof need the finite form of the digits?
:::
