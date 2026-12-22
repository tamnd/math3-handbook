---
title: Pseudorandom functions
---

## Pseudorandom functions {#sec:owfn-functions}

A long pad has an order: to reach bit number $2^{40}$ of @fig:owfn-stretch you must compute all bits before it. Two people who share a key would like a table that both can open at any page. A table with a random word of 128 bits for each $x \in \{0, 1\}^{128}$ has $2^{135}$ bits, so nobody can store it. Can a key of 128 bits stand for such a table?

A first try is $F_k(x) = k \oplus x$. Each single value is uniform. But an adversary who asks for two values computes $F_k(x) \oplus F_k(x') = x \oplus x'$, and the key is gone. So the definition must let the adversary ask.

::: definition def:owfn-prf (Pseudorandom function)
Let $n$ and $m$ be polynomials with positive integer values. A keyed function is a polynomial-time algorithm that computes $F_k(x) \in \{0, 1\}^{m(\lambda)}$ from a key $k \in \{0, 1\}^\lambda$ and $x \in \{0, 1\}^{n(\lambda)}$. The adversary $\mathcal{D}$ knows the algorithm $F$ and gets $1^\lambda$. It sends queries $x$ of its choice, one after the other, and each query may depend on the answers before it. The challenger answers in one of two worlds.

- It draws $k \leftarrow \{0, 1\}^\lambda$ one time at the start and answers each $x$ with $F_k(x)$.
- It draws $R$ uniformly from the set of all functions $\{0, 1\}^{n(\lambda)} \to \{0, 1\}^{m(\lambda)}$ and answers each $x$ with $R(x)$.

$\mathcal{D}$ sees only the answers. At the end it returns a bit, and
$$ \mathrm{Adv}(\mathcal{D}) = \bigl\lvert \Pr[\mathcal{D}^{F_k}(1^\lambda) = 1] - \Pr[\mathcal{D}^{R}(1^\lambda) = 1] \bigr\rvert . $$ {#eq:owfn-prf}
$F$ is a **pseudorandom function** if this advantage is negligible for each efficient $\mathcal{D}$.
:::

The notation $\mathcal{D}^{O}$ means that the queries of $\mathcal{D}$ are answered by $O$. A random function $R$ is too long to draw at once, but there is no need to. Draw a new uniform word for each new query, and repeat the old answer for an old query. The answers have the same law. A distinguisher that repeats a query learns nothing from it, so we assume from now on that all queries are different.

How does a generator give such a function? Let $G$ double its input: $G(s) = G_0(s) \,\|\, G_1(s)$ with two halves of $\lambda$ bits each. By @prop:owfn-stretch such a generator exists if any secure generator with one extra bit does. One use of $G$ makes two keys from one. Repeat this on the new keys, and after $n$ rounds there are $2^n$ of them. They are the leaves of a binary tree with the key at the root, the **GGM tree**, named after Goldreich, Goldwasser and Micali. To find one leaf you need only the path to it.

::: algorithm alg:owfn-ggm (One leaf of the tree)
Input: a key $k \in \{0, 1\}^\lambda$ and $x = x_1 \cdots x_n \in \{0, 1\}^n$.

1. $s \gets k$
2. for $i = 1, \ldots, n$: $s \gets G_{x_i}(s)$
3. return $F_k(x) = s$
:::

::: figure fig:owfn-ggm {fig=c9-owfn-ggm width=0.92}
The tree of a function on three bits. The toy generator sends one byte to two bytes, written in hexadecimal digits. The key is $\mathtt{2a}$, and the path of $x = 101$ goes right, left, right and ends at $F_k(101) = \mathtt{39}$.
:::

::: example ex:owfn-ggm (Three bits)
In @fig:owfn-ggm the key $\mathtt{2a}$ has the children $\mathtt{68}$ and $\mathtt{48}$. The input $101$ takes $\mathtt{48}$, then its left child $\mathtt{44}$, then the right child $\mathtt{39}$ of that. This needs 3 calls of the generator. The whole table has 8 values and needs 7 calls. For $n = 128$ one value costs 128 calls, and the table is never written.
:::

```go file=examples/C9/prng/prng.go region=ggm
// Double is a model of a generator: 32 bytes in, 64 bytes out.
func Double(s [32]byte) (left, right [32]byte) {
    left = sha256.Sum256(append([]byte{0}, s[:]...))
    right = sha256.Sum256(append([]byte{1}, s[:]...))
    return left, right
}

// GGM walks down the tree from the root k: left for a bit 0 of x and
// right for a bit 1. All words x of one key must have the same length.
func GGM(k [32]byte, x []int) [32]byte {
    for _, b := range x {
        left, right := Double(k)
        if k = left; b == 1 {
            k = right
        }
    }
    return k
}
```

The program uses SHA-256 as a model of a generator. Nobody has proved that it is one.

::: theorem thm:owfn-ggm (Goldreich, Goldwasser and Micali)
Let $G$ be a secure pseudorandom generator with the stretch $2\lambda$, and let $n$ be a polynomial with positive integer values. Then the function $F$ of @alg:owfn-ggm, with keys and values of $\lambda$ bits and inputs of $n(\lambda)$ bits, is a pseudorandom function.

In exact form: let $\mathcal{D}$ be an adversary in the game of @def:owfn-prf that asks at most $q \ge 1$ queries. Then there is a distinguisher $\mathcal{B}$ against $G$ with
$$ \mathrm{Adv}(\mathcal{B}) = \frac{\mathrm{Adv}(\mathcal{D})}{q\,n} . $$ {#eq:owfn-ggm}
It runs $\mathcal{D}$ one time and $G$ at most $qn$ times, and it draws at most $2q + 1$ words of $\lambda$ bits and two random indices.
:::

::: proof
The plan:

1. replace the labels of the tree by random words, level by level from the root, which gives $n$ steps;
2. split each step into $q$ smaller steps, one for each node that the queries reach;
3. let $\mathcal{B}$ choose one of the $qn$ small steps at random.

*Step 1.* For $0 \le j \le n$ let $K_j$ be the world in which all nodes at depth $j$ have independent uniform labels. The labels below follow by $G$, and a query $x$ is answered by the label of the leaf $x$. In $K_0$ the root has a uniform label, the key, so $K_0$ is the world of $F_k$. In $K_n$ all leaves have independent uniform labels, so $K_n$ is the world of a random function.

*Step 2.* Fix $j$ with $1 \le j \le n$. A query $x$ passes through the node $x_1 \cdots x_{j-1}$ at depth $j - 1$. Number the different nodes at this depth in the order in which the queries reach them. There are at most $q$. For $0 \le t \le q$ let $K_{j,t}$ be this world. The children of the first $t$ nodes get independent uniform labels. The children of each later node get the two halves of $G(s)$ for a new uniform $s$. The labels at depth $j$ are drawn when they are needed, and below depth $j$ all labels follow by $G$.

In $K_{j,0}$ all nodes at depth $j - 1$ that occur have independent uniform labels $s$. So $K_{j,0}$ gives the answers of $K_{j-1}$. In $K_{j,q}$ all labels at depth $j$ are uniform and independent, so it gives the answers of $K_j$.

*Step 3.* $\mathcal{B}$ gets a word $w$ of $2\lambda$ bits. It draws $J \in \{1, \ldots, n\}$ and $T \in \{1, \ldots, q\}$ uniformly and independently, and runs $\mathcal{D}$. It answers the queries as in the world $K_{J,T}$, with one change: the children of node number $T$ get the two halves of $w$. At the end it returns the bit of $\mathcal{D}$.

If $w$ is uniform, $\mathcal{D}$ plays in $K_{J,T}$. If $w = G(s)$ for a uniform $s$, then node number $T$ is treated like the later nodes, and $\mathcal{D}$ plays in $K_{J,T-1}$. If the queries reach fewer than $T$ nodes, $w$ is not used and both worlds give the same answers. Let $\pi(K)$ be the probability that $\mathcal{D}$ returns 1 in the world $K$. The mean over the $qn$ choices of $(J, T)$ is
$$ \frac{1}{qn} \sum_{j=1}^{n} \sum_{t=1}^{q} \bigl( \pi(K_{j,t-1}) - \pi(K_{j,t}) \bigr) = \frac{1}{qn} \sum_{j=1}^{n} \bigl( \pi(K_{j-1}) - \pi(K_j) \bigr) = \frac{\pi(K_0) - \pi(K_n)}{qn} . $$ {#eq:owfn-ggm-sum}
Its absolute value is @eq:owfn-ggm.

*Cost.* For each query $\mathcal{B}$ computes one node at depth $J - 1$ and the path below it, at most $n$ calls of $G$. It draws two uniform words for each of at most $q$ nodes, or one $s$. If $\mathcal{D}$ is efficient, then $q$ is at most a polynomial, $\mathcal{B}$ is efficient, and $\mathrm{Adv}(\mathcal{D}) = qn\, \mathrm{Adv}(\mathcal{B})$ is negligible.
:::

The proof never writes the whole tree: only the nodes on the paths of the $q$ queries exist. For $n = 128$ and $q = 2^{32}$ the loss is $2^{39}$. A generator with advantage at most $2^{-80}$ in the given time leaves the bound $2^{-41}$.

::: pitfall pit:owfn-prefix (All inputs need the same length)
If the words $x$ may have different lengths, the function is broken. The value $F_k(x)$ is the label of a node, and with it anybody computes $F_k(x0) = G_0(F_k(x))$ and the whole tree below. The proof uses a fixed $n$ when it says that queries are answered by leaves only (@exr:owfn-prefix).
:::

::: check chk:owfn-functions
1. $F_k(x) = k \oplus x$ with $n = m = \lambda$. What advantage has the adversary with the two queries $0^\lambda$ and $1^\lambda$?
2. Compute $F_k(011)$ and $F_k(110)$ from @fig:owfn-ggm.
3. How many calls of $G$ give all $2^n$ values, if you walk through the whole tree?
:::
