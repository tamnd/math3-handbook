---
title: Labels on the covers
---

A shelling of an order complex can often be read off from labels on the covers of the poset. In this section $P$ is a bounded graded poset of rank $n \ge 1$ (@def:mob-graded). Then all maximal chains of $P$ have length $n$, and the facets of $\Delta(\overline{P})$ are the maximal chains of $P$ with $\hat{0}$ and $\hat{1}$ removed. So $\Delta(\overline{P})$ is pure of dimension $n - 2$.

An *edge labelling* of $P$ is a map $\lambda$ that gives an integer $\lambda(x, y)$ to each cover $x \lessdot y$ of $P$. A maximal chain $x = x_0 \lessdot x_1 \lessdot \dots \lessdot x_k = y$ of an interval $[x, y]$ has the *word*
$$ \lambda(c) = \bigl( \lambda(x_0, x_1), \lambda(x_1, x_2), \dots, \lambda(x_{k-1}, x_k) \bigr) . $$
Words of the same length are compared *lexicographically*: $u$ comes before $v$ if $u_i < v_i$ at the first position $i$ where they differ. The chain is *increasing* if its word is strictly increasing, $\lambda_1 < \lambda_2 < \dots < \lambda_k$.

::: definition def:ocx-el-labelling (EL-labelling) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
An edge labelling $\lambda$ of a bounded poset $P$ is an **EL-labelling** if each interval $[x, y]$ with $x < y$ has these two properties. First, $[x, y]$ has exactly one increasing maximal chain. Second, the word of this chain comes strictly before the words of all other maximal chains of $[x, y]$.
:::

Two different maximal chains can have the same word. The increasing chain cannot share its word with another chain, because its word comes strictly first.

::: definition def:ocx-falling-chain (Falling chain) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
A maximal chain of $P$ is a **falling chain** if its word is weakly decreasing, $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n$.
:::

The pair "strictly increasing" and "weakly decreasing" follows [@wachs2007, Definition 3.2.1]. Björner's first definition, as [@wachs2007, Remark 3.2.5] reports, and Stanley [@stanley2012, Section 3.14] use the other pair, weakly increasing and strictly decreasing. With the other pair, the theorem below and its proof hold with the roles of strict and weak changed. A *weak descent* of a word is a position $r$ with $\lambda_r \ge \lambda_{r+1}$.

::: example ex:ocx-boolean-labels (The Boolean lattice)
In the lattice $B_n$ of subsets of $[n]$, give the cover $S \lessdot S \cup \{a\}$ the label $a$. The word of a maximal chain of $[S, T]$ lists the elements of $T \setminus S$ in the order in which they are added. Different chains have different words. The only increasing word lists $T \setminus S$ in increasing order, and this word comes first among all arrangements. So the labelling is an EL-labelling. The only falling chain of $B_n$ adds $n, n-1, \dots, 1$. In the hexagon of $B_3$, the six chains have the six arrangements of $123$ as words, and only $321$ is falling.
:::

::: theorem thm:ocx-labelling (EL-labellings give shellings) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Let $P$ be a bounded graded poset of rank $n \ge 1$ with an EL-labelling $\lambda$. List the maximal chains of $P$ so that a chain with a lexicographically smaller word comes earlier; chains with the same word may come in any order. Then the list, with $\hat{0}$ and $\hat{1}$ removed from each chain, is a shelling of $\Delta(\overline{P})$. The restriction of the chain $x_0 \lessdot x_1 \lessdot \dots \lessdot x_n$ is the set of the $x_r$ with $1 \le r \le n - 1$ and $\lambda(x_{r-1}, x_r) \ge \lambda(x_r, x_{r+1})$. Thus
$$ \mu_P(\hat{0}, \hat{1}) = (-1)^n \cdot \#\{\text{falling chains of } P\} . $$
:::

The proof has four steps.

1. At a weak descent of a chain, a swap gives an earlier chain that differs from it in one element.
2. If a chain $c'$ comes before $c$, then $c$ has a weak descent at an element that is not in $c'$.
3. Steps 1 and 2 give the condition of @def:ocx-shellable, and they give the restrictions.
4. @prop:ocx-shelling-euler and @thm:ocx-hall give the formula for $\mu$.

::: proof
Let $c$ be the maximal chain $\hat{0} = x_0 \lessdot x_1 \lessdot \dots \lessdot x_n = \hat{1}$, and write $\lambda_r = \lambda(x_{r-1}, x_r)$.

Step 1. Let $1 \le r \le n - 1$ with $\lambda_r \ge \lambda_{r+1}$. The interval $[x_{r-1}, x_{r+1}]$ has length $2$, and its increasing chain is $x_{r-1} \lessdot z \lessdot x_{r+1}$ for one element $z$. The chain $x_{r-1} \lessdot x_r \lessdot x_{r+1}$ is not increasing, so $z \ne x_r$, and its word $(\lambda_r, \lambda_{r+1})$ comes strictly after the word of the increasing chain. Let $c''$ be $c$ with $x_r$ replaced by $z$. The words of $c''$ and $c$ agree outside the positions $r$ and $r+1$, so the word of $c''$ comes strictly before the word of $c$. Thus $c''$ comes before $c$ in the list, and $c'' \cap c = c \setminus \{x_r\}$.

Step 2. Let $c' = (y_0, \dots, y_n)$ come before $c$ in the list, with $c' \ne c$. Since $P$ is graded, an element that lies on both chains has the same index in both. Let $k$ be the least index with $x_k \ne y_k$, and let $m$ be the least index with $m > k$ and $x_m \in c'$. It exists because $x_n = \hat{1}$, and then $x_m = y_m$. So $1 \le k < m \le n$, and none of $x_k, \dots, x_{m-1}$ lies in $c'$. The two chains run from $x_{k-1}$ to $x_m$ in different ways. Suppose that $x_{k-1} \lessdot x_k \lessdot \dots \lessdot x_m$ is increasing. Then it is the increasing chain of $[x_{k-1}, x_m]$, and its word comes strictly before the word of $y_{k-1} \lessdot \dots \lessdot y_m$. The two full words agree before the position $k$, so the word of $c$ comes strictly before the word of $c'$. This is false, because $c'$ comes before $c$. So the part from $x_{k-1}$ to $x_m$ is not increasing, and there is an $r$ with $k \le r \le m - 1$ and $\lambda_r \ge \lambda_{r+1}$. Then $1 \le r \le n - 1$, and $x_r \notin c'$.

Step 3. Take $c'$ and $r$ as in Step 2, and $c''$ as in Step 1 for this $r$. Then $c''$ comes before $c$, the chain $c'' \cap c = c \setminus \{x_r\}$ has one element less than $c$, and $c' \cap c \subseteq c \setminus \{x_r\}$. This remains true after $\hat{0}$ and $\hat{1}$ are removed, since $x_r$ is neither of them. So the list is a shelling. For the restriction of $c$, Step 1 shows that each $x_r$ at a weak descent is in it. Conversely, let $\lambda_r < \lambda_{r+1}$. A maximal chain that contains $c \setminus \{x_r\}$ is $c$ with $x_r$ replaced by some $w$ in the open interval $(x_{r-1}, x_{r+1})$. Now $x_{r-1} \lessdot x_r \lessdot x_{r+1}$ is the increasing chain of its interval, so each $w \ne x_r$ gives a word that comes strictly after the word of $c$. So no earlier chain contains $c \setminus \{x_r\}$, and $x_r$ is not in the restriction.

Step 4. The facet of $c$ has $n - 1$ elements. It is closing exactly when each $r$ from $1$ to $n - 1$ is a weak descent, that is, when $c$ is falling. @prop:ocx-shelling-euler with $d = n - 2$ gives $\tilde{\chi}(\Delta(\overline{P})) = (-1)^{n-2} \cdot \#\{\text{falling chains}\}$. @thm:ocx-hall turns this into the formula for $\mu_P(\hat{0}, \hat{1})$.
:::

The theorem is due to Björner [@bjorner1980]; [@wachs2007, Theorem 3.2.2] states it in the form above. Each interval $[x, y]$ of $P$ is again bounded and graded, and the labelling restricts to an EL-labelling of it. So the formula holds for $\mu(x, y)$ with the falling chains of $[x, y]$.

The small ranks give the special cases.

- For $n = 1$, the one chain $\hat{0} \lessdot \hat{1}$ has a word of length $1$, which is falling. The complex is $\{\varnothing\}$, and $\mu = -1$.
- For $n = 2$, let $P$ have $k$ atoms. Exactly one of the $k$ chains is increasing, and the other $k - 1$ chains have $\lambda_1 \ge \lambda_2$, so they are falling. Then $\mu = k - 1$, as in @thm:ocx-hall for $k$ points.
- For $B_n$, @ex:ocx-boolean-labels gives one falling chain, so $\mu(\varnothing, [n]) = (-1)^n$, as in @thm:mob-boolean.

The program tests the words with these two functions, and it checks @thm:ocx-labelling on all the labellings of Section 7.8.

```go file=examples/D13/ordercomplex/labels.go region=falling
// Increasing reports whether the word is strictly increasing, and Falling whether it is weakly decreasing.
func Increasing(w []int) bool {
    for i := 1; i < len(w); i++ {
        if w[i-1] >= w[i] {
            return false
        }
    }
    return true
}

func Falling(w []int) bool {
    for i := 1; i < len(w); i++ {
        if w[i-1] < w[i] {
            return false
        }
    }
    return true
}
```

::: check chk:ocx-labels

1. In $B_3$ with the labels of @ex:ocx-boolean-labels, which chains have a weak descent at the position $1$?
2. A chain $\hat{0} \lessdot a \lessdot \hat{1}$ has the word $(2, 2)$. Is it increasing, falling, or both?
3. Label the covers of a chain $0 < 1 < 2 < 3$ by $\lambda(i-1, i) = 1$ for all $i$. Is this an EL-labelling, and what is $\mu(0, 3)$?
:::
