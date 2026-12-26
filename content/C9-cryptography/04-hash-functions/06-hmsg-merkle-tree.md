---
title: Merkle trees
---

A server keeps a long list of records, and a client keeps one short value. Later the client asks for a record and wants to check that the server did not change it. If the short value is the hash of the whole list, the check needs the whole list. A tree of hashes does much better: the client checks one record with about $\log_2 n$ hash values. Merkle introduced such trees to sign many messages with one public value [@merkle1989b]. Today public logs of certificates use them so that anybody can check the entries of a log [@rfc6962].

Let $H^s$ be a collision-resistant hash function with outputs of $\ell$ bits, as in @def:hmsg-collision-resistant. We write $\mathtt{00}$ and $\mathtt{01}$ for the two bytes with these values in hexadecimal.

::: definition def:hmsg-merkle-tree (Merkle tree)
Let $d_0, \ldots, d_{n-1}$ be strings, with $n = 2^D$. The leaf values are $v_{0,k} = H^s(\mathtt{00} \,\|\, d_k)$ for $k < n$. For $j = 1, \ldots, D$ and $k < 2^{D-j}$, the node values are
$$ v_{j,k} = H^s(\mathtt{01} \,\|\, v_{j-1,2k} \,\|\, v_{j-1,2k+1}) . $$ {#eq:hmsg-node}
These values form a **Merkle tree** with the root $v_{D,0}$. The proof for the leaf $i$ is the list of the sibling values $\pi_j = v_{j,\, \lfloor i/2^j \rfloor \oplus 1}$ for $j = 0, \ldots, D - 1$, where $\oplus 1$ changes the last bit of a number.
:::

The node $v_{j, \lfloor i/2^j \rfloor}$ is the node on level $j$ above the leaf $i$, and $\pi_j$ is its sibling, the other child of the same parent. Bit $j$ of $i$ says whether the node on the path is the left child (bit 0) or the right child (bit 1). So the proof and the index give the verifier all it needs to compute the path from the leaf to the root.

::: algorithm alg:hmsg-merkle-tree (Checking a proof of a Merkle tree)
1. given a root $r$, an index $i < 2^D$, a string $d$ and a proof $\pi_0, \ldots, \pi_{D-1}$, let $v = H^s(\mathtt{00} \| d)$
2. for $j = 0, \ldots, D - 1$: if bit $j$ of $i$ is 0, replace $v$ with $H^s(\mathtt{01} \| v \| \pi_j)$, else with $H^s(\mathtt{01} \| \pi_j \| v)$
3. accept if $v = r$, otherwise reject
:::

For a correct proof, induction on $j$ shows that after round $j$ of step 2 the value $v$ is $v_{j+1, \lfloor i/2^{j+1} \rfloor}$, by @eq:hmsg-node. After the last round it is the root, so the check accepts. The check costs $D + 1$ calls of $H^s$, and the proof has $D$ values. For $n = 2^{20}$ records and SHA-256 the proof has $20 \cdot 32 = 640$ bytes, while the list itself may hold gigabytes. The tree costs $2n - 1$ calls to build, and a change of one record changes only the $D + 1$ values on its path.

```go file=examples/C9/hashing/merkle.go region=merkle-verify
// MerkleVerify checks that d is the leaf i of a tree with the given root and
// with 2^len(proof) leaves. At level j, bit j of i says whether the value so
// far is the right child (bit 1) or the left child (bit 0).
func MerkleVerify(root [32]byte, i int, d []byte, proof [][32]byte) bool {
    if i < 0 || i>>len(proof) != 0 {
        return false
    }
    v := LeafHash(d)
    for j, p := range proof {
        if (i>>j)&1 == 1 {
            v = NodeHash(p, v)
        } else {
            v = NodeHash(v, p)
        }
    }
    return v == root
}
```

The package also builds the tree and its proofs. Its tests check 1000 random trees with up to 64 leaves: every correct proof passes, a proof fails at the wrong index, and a change of one byte in a leaf changes the root.

::: example ex:hmsg-merkle-tree (A tree of eight leaves)
Take SHA-256 and the eight one-letter texts $\mathtt{a}, \ldots, \mathtt{h}$ as data, so $D = 3$. @fig:hmsg-tree shows the first four hexadecimal digits of every value. The root begins with `a5dac6b1ff1dca13`. The leaf $\mathtt{f}$ has the index $5$, which is $101$ in binary. Its proof is
$$ \pi_0 = \mathtt{2824a7cc}\ldots, \qquad \pi_1 = \mathtt{49dac0ee}\ldots, \qquad \pi_2 = \mathtt{33376a3b}\ldots , $$
the values of the leaf $\mathtt{e}$, of the node over $\mathtt{g}$ and $\mathtt{h}$, and of the node over $\mathtt{a}, \ldots, \mathtt{d}$. The check starts with $v = H(\mathtt{00} \| \mathtt{f})$, which begins with `f5a06d3c`. Bit 0 of the index is 1, so $v$ becomes $H(\mathtt{01} \| \pi_0 \| v)$, which begins with `91856618`. Bit 1 is 0, so $v$ becomes $H(\mathtt{01} \| v \| \pi_1)$, which begins with `942c3c76`. Bit 2 is 1, so $v$ becomes $H(\mathtt{01} \| \pi_2 \| v)$, and this is the root. With the text $\mathtt{F}$ in place of $\mathtt{f}$ the same proof ends at a value that begins with `0b63bd8c`, and the check rejects.
:::

::: figure fig:hmsg-tree {fig=c9-hmsg-tree width=0.9}
The Merkle tree of @ex:hmsg-merkle-tree over the eight texts $\mathtt{a}, \ldots, \mathtt{h}$, with the first four hexadecimal digits of each value. The path from the leaf $\mathtt{f}$ to the root is coloured. The three shaded nodes are the proof for $\mathtt{f}$: with them and $\mathtt{f}$, the verifier computes the coloured nodes and compares the last one with the root.
:::

A false proof is useless unless the adversary finds a collision. The theorem says this for a root that the adversary chooses itself, which is the case of a dishonest server.

::: theorem thm:hmsg-merkle-tree (Merkle trees bind)
Let $H$ be collision-resistant, and let $D$ be fixed. An efficient adversary gets $s$ and outputs a root $r$, an index $i < 2^D$ and two pairs $(d, \pi)$ and $(d', \pi')$ with $d \ne d'$. The probability that @alg:hmsg-merkle-tree accepts both pairs for $r$ and $i$ is negligible. From two such pairs, one finds a collision of $H^s$ with $2D + 2$ more calls of $H^s$.
:::

::: proof
Run the check on both pairs. Let $u_0 = \mathtt{00} \| d$ and $u'_0 = \mathtt{00} \| d'$ be the inputs of step 1, and let $u_{j+1}$ and $u'_{j+1}$ be the inputs of $H^s$ in round $j$ of step 2. Let $w_j = H^s(u_j)$ and $w'_j = H^s(u'_j)$ be the values after them. Both checks accept, so $w_D = r = w'_D$.

The inputs $u_0$ and $u'_0$ differ, since $d \ne d'$. Let $j$ be the largest index in $0, \ldots, D$ with $u_j \ne u'_j$. If $j = D$, then $H^s(u_D) = r = H^s(u'_D)$ is a collision. If $j < D$, then $u_{j+1} = u'_{j+1}$. Both inputs are $\mathtt{01}$ followed by two values of $\ell$ bits, with the value so far on the side given by bit $j$ of $i$, the same side for both checks. So $w_j = w'_j$, and $H^s(u_j) = H^s(u'_j)$ is a collision. In both cases the adversary that runs the checks finds a collision of $H^s$ whenever both pairs are accepted, so this happens with negligible probability.
:::

The proof does not use the two bytes $\mathtt{00}$ and $\mathtt{01}$, because $D$ is fixed and both checks have the same number of rounds. They matter when the verifier does not fix the depth.

::: pitfall pit:hmsg-leaf-node (Leaves and nodes must differ)
Without the bytes $\mathtt{00}$ and $\mathtt{01}$, a leaf value is $H(d)$ and a node value is $H(L \| R)$. Then the string $d = L \| R$ of the two child values of an inner node is accepted as a leaf one level higher, with the shorter proof that the node has, although it was never a record. RFC 6962 adds the two bytes for this reason [@rfc6962, Section 2.1]. @exr:hmsg-tree-domains shows that with the bytes, a proof of the wrong length also gives a collision.
:::

::: check chk:hmsg-merkle-tree
1. How many values does a proof have in a tree of $2^{30}$ leaves, and how many bytes with SHA-256?
2. In @ex:hmsg-merkle-tree, which values form the proof for the leaf $\mathtt{c}$?
3. A server changes one record and publishes the new root. Which values of the tree change?
:::
