---
title: The Cantor set
---

Remove the open middle third $(\tfrac13, \tfrac23)$ from $[0, 1]$. From each of the two closed intervals that remain, remove the open middle third again, and go on without end. What remains is a compact set with surprising properties. It has no length, it contains no interval, and yet it has as many points as $[0, 1]$. @exr:mtop-cantor-set met it in Chapter 2. This section proves its properties with the tools of this chapter.

Let $C_0 = [0, 1]$, and for $n \ge 0$ let
$$ C_{n+1} = \tfrac13 C_n \cup \big(\tfrac23 + \tfrac13 C_n\big) , $$ {#eq:cpt-cantor-step}
where $\tfrac13 C_n$ is the set of the numbers $x/3$ with $x \in C_n$, and $\tfrac23 + \tfrac13 C_n$ is the set of the numbers $\tfrac23 + x/3$. The first copy lies in $[0, \tfrac13]$ and the second in $[\tfrac23, 1]$. So $C_1 = [0, \tfrac13] \cup [\tfrac23, 1]$, and $C_2$ consists of four intervals of length $\tfrac19$ (@fig:cpt-cantor-steps). The step @eq:cpt-cantor-step removes the open middle third of each interval of $C_n$, so it agrees with the description above.

::: definition def:cpt-cantor-set (Cantor set)
The **Cantor set** is the set $C = \bigcap_{n \ge 0} C_n$.
:::

::: lean def:cpt-cantor-set
:::

::: figure fig:cpt-cantor-steps {fig=n3-cpt-cantor-steps width=0.8}
The first five stages $C_0, \dots, C_4$ of the Cantor set. Each stage keeps the two outer thirds of each interval of the stage before. The stage $C_n$ consists of $2^n$ closed intervals of length $3^{-n}$, and the Cantor set is what all stages have in common.
:::

The ends of the intervals are never removed, so $0$, $1$, $\tfrac13$, $\tfrac23$, $\tfrac19$, $\tfrac29$ and the other ends lie in $C$. The set holds many other points as well. To see them, we write numbers in base 3.

## Ternary digits

Each $x \in [0, 1]$ can be written as
$$ x = \sum_{k \ge 1} a_k 3^{-k} = 0.a_1 a_2 a_3 \dots_3 , \qquad a_k \in \{0, 1, 2\} , $$
by the method of decimal digits with 3 in place of 10. Some numbers have two such forms, as $\tfrac13 = 0.1000\dots_3 = 0.0222\dots_3$. For a finite word $w = a_1 \dots a_n$ of digits 0 and 2, let $s_w = \sum_{k=1}^n a_k 3^{-k}$ and
$$ I_w = [s_w, \, s_w + 3^{-n}] . $$
For the empty word, $I_w = [0, 1]$. The interval $I_{w0}$ is the left third of $I_w$ and $I_{w2}$ is its right third.

::: proposition prop:cpt-cantor-digits (The Cantor set by its digits)
1. For each $n$, the set $C_n$ is the union of the $2^n$ intervals $I_w$ with $w$ a word of length $n$ in the digits 0 and 2, and these intervals are disjoint.
2. A number $x$ lies in $C$ exactly when $x = \sum_k a_k 3^{-k}$ with each $a_k \in \{0, 2\}$. For $x \in C$ this sequence of digits is unique.
:::

::: proof
For part 1 we use induction on $n$. For $n = 0$, $C_0 = [0, 1] = I_w$ for the empty word. If the claim holds for $n$, then $\tfrac13 I_w = I_{0w}$ and $\tfrac23 + \tfrac13 I_w = I_{2w}$, since dividing by 3 shifts each digit one place to the right. By @eq:cpt-cantor-step, $C_{n+1}$ is the union of the intervals $I_{w'}$ for the words $w'$ of length $n + 1$. Let two words $w \ne w'$ of length $n$ first differ at place $j$, with $a_j = 0$ in $w$ and $a_j = 2$ in $w'$. Then
$$ s_{w'} - s_w \ge 2 \cdot 3^{-j} - \sum_{k = j+1}^{n} 2 \cdot 3^{-k} = 3^{-j} + 3^{-n} > 3^{-n} , $$
so the intervals $I_w$ and $I_{w'}$ do not meet.

For part 2, let $x = \sum_k a_k 3^{-k}$ with each $a_k \in \{0, 2\}$. For each $n$, the tail $\sum_{k > n} a_k 3^{-k}$ lies between $0$ and $3^{-n}$, so $x$ lies in $I_{a_1 \dots a_n} \subseteq C_n$. So $x \in C$. Conversely, let $x \in C$. For each $n$, $x$ lies in exactly one interval $I_{w_n}$ of $C_n$, with $w_n$ of length $n$, by part 1. The interval $I_{w_{n+1}}$ lies in the interval of $C_n$ named by the first $n$ letters of $w_{n+1}$, so that word is $w_n$. So the words $w_n$ extend one another, and they are the first $n$ letters of one sequence $(a_k)$. Since $x$ and $s_{w_n}$ both lie in $I_{w_n}$, we get $|x - s_{w_n}| \le 3^{-n}$, and so $x = \sum_k a_k 3^{-k}$. Two different sequences of digits 0 and 2 first differ at some place $j$, and then they name two disjoint intervals of $C_j$. So they give different numbers.
:::

::: lean prop:cpt-cantor-digits
:::

So the points of $C$ are the numbers whose ternary digits avoid $1$, where for an end such as $\tfrac13$ we take the form $0.0222\dots_3$. For example $\tfrac{1}{10} = 0.\overline{0022}_3$, with the block $0022$ repeated, so $\tfrac{1}{10} \in C$. The number $\tfrac12 = 0.111\dots_3$ has only this form, and it is not in $C$, as it lies in the first middle third. @fig:cpt-cantor-tree shows the digits as a tree: each point of $C$ is an infinite path from the root.

::: figure fig:cpt-cantor-tree {fig=n3-cpt-cantor-tree width=0.55}
The intervals of the first stages of the Cantor set as a tree. Each interval $I_w$ has two children, its left third $I_{w0}$ and its right third $I_{w2}$, and the edges carry the new digit. A point of the Cantor set is a path down the tree without end, and its digits are the labels on the path.
:::

Part 2 gives a bijection $\varphi$ from the set $\{0, 1\}^{\mathbb{N}}$ of the sequences of 0s and 1s onto $C$:
$$ \varphi(\sigma) = \sum_{k \ge 1} 2 \sigma_k 3^{-k} . $$ {#eq:cpt-cantor-map}
If $\sigma$ and $\tau$ agree in their first $n$ terms, then $\varphi(\sigma)$ and $\varphi(\tau)$ lie in the same interval of $C_n$, and $|\varphi(\sigma) - \varphi(\tau)| \le 3^{-n}$. If they first differ at place $n$, the two points lie in the two thirds $I_{w0}$ and $I_{w2}$ of one interval, and they are at distance at least $3^{-n}$. So a sequence of points of $C$ converges exactly when the sequences of their digits agree on longer and longer initial words. This is convergence in the compact space $\{0, 1\}^{\mathbb{N}}$ of @ex:cpt-products.

## The properties of the Cantor set

::: theorem thm:cpt-cantor-set (The Cantor set)
The Cantor set $C$ is compact, it has no isolated points, it contains no interval of positive length, and it is uncountable.
:::

::: proof
Each $C_n$ is a finite union of closed intervals, so it is closed. The intersection $C$ is closed, and it lies in $[0, 1]$, so it is compact by @thm:cpt-heine-borel.

Let $J$ be an interval of positive length inside $C$. For each $n$, $J$ lies in $C_n$. It cannot meet two of the intervals of $C_n$, since it would then contain the gap between them, which is not in $C_n$. So $J$ lies in one interval of $C_n$, and its length is at most $3^{-n}$. This holds for each $n$, which contradicts the positive length of $J$.

Let $x \in C$, with digits $a_k \in \{0, 2\}$. For each $k$, let $x_k$ be the number with the same digits except at place $k$, where $0$ and $2$ are exchanged. Then $x_k \in C$ by @prop:cpt-cantor-digits, $x_k \ne x$, and $|x_k - x| = 2 \cdot 3^{-k}$. So each ball about $x$ contains points of $C$ other than $x$, and $x$ is not an isolated point of $C$.

The set $C$ is closed in the complete space $\mathbb{R}$, so it is complete by @thm:cmpl-closed-subspace. It is nonempty and has no isolated points. By the argument of @sec:cmpl-nested, no sequence lists all the points of $C$. So $C$ is uncountable.
:::

A closed set with no isolated points is called a [perfect set]{.idx}, so the Cantor set is a compact perfect set. Since it contains no interval, its interior is empty (@def:mtop-interior). @exr:cpt-cantor-uncountable gives a second proof that $C$ is uncountable, by the digits and the diagonal argument.

The set $C$ is small in one sense and large in another. The $2^n$ intervals of $C_n$ have total length $(2/3)^n$, which tends to $0$. So $C$ lies in finite unions of intervals of total length as small as we like, and Chapter 13 says that $C$ has measure zero. On the other hand, the map that sends $\sum_k a_k 3^{-k}$, with digits $a_k \in \{0, 2\}$, to $\sum_k (a_k / 2) 2^{-k}$ maps $C$ onto $[0, 1]$, since each number of $[0, 1]$ has a binary form. So $C$ has at least as many points as $[0, 1]$. Chapter 12 extends this map to a continuous increasing function on $[0, 1]$, the Cantor function.

## Counting boxes

How large is $C$ at a fine scale? Let $N(s)$ be the least number of intervals of length $s$ that cover $C$. The $2^n$ intervals of $C_n$ give $N(3^{-n}) \le 2^n$. The gaps between the intervals of $C_n$ have length at least $3^{-n}$, so an interval of length $3^{-n}$ meets at most two of them. Each interval of $C_n$ contains points of $C$, so a cover of $C$ by intervals of length $3^{-n}$ needs at least $2^{n-1}$ intervals. So
$$ 2^{n-1} \le N(3^{-n}) \le 2^n , \qquad \frac{\log N(3^{-n})}{\log 3^n} \to \frac{\log 2}{\log 3} \approx 0.6309 . $$ {#eq:cpt-cantor-boxes}
For an interval the same ratio tends to $1$, and for a square in the plane, covered by squares of side $s$, it tends to $2$. The limit of the ratio $\log N(s) / \log(1/s)$ as $s \to 0$ is the box-counting dimension of a set, and @exr:cpt-box-dimension proves that it is $\log 2 / \log 3$ for $C$. The Cantor set has a dimension between that of a point and that of a line.

The Go package estimates the dimension from data. It takes the $2^{14}$ left ends of the intervals of $C_{14}$, and for $n = 4, \dots, 20$ it counts the boxes $[j s, (j + 1) s)$ of side $s = 2^{-n}$ that contain one of them. The count is one line per point:

```go file=examples/N3/cover/cover.go region=boxes
seen[int64(math.Floor(x/s))] = true
```

The counts grow from $10$ boxes of side $\tfrac{1}{16}$ to $11281$ boxes of side $2^{-20}$. A least-squares line through the points $(n \log 2, \log N_n)$ has slope $0.6295$, close to $\log 2 / \log 3$. The boxes of side $2^{-n}$ do not fit the thirds of the construction, so the counts are not exact powers of 2, but the slope still finds the dimension.

## Every compact metric space comes from the Cantor set

The space $\{0, 1\}^{\mathbb{N}}$, and so the Cantor set, has a universal role among the compact metric spaces. A theorem of Alexandroff and Hausdorff says that each nonempty compact metric space $K$ is the image of $C$ under a continuous map from $C$ onto $K$ [@kechris1995]. The interval $[0, 1]$ is an example, by the map with the binary digits above. Chapter 5 studies continuous maps between metric spaces, and @exr:cpt-cantor-image outlines the proof.

::: check chk:cpt-cantor-set
1. Which of the numbers $\tfrac14$, $\tfrac{3}{10}$, $\tfrac{5}{9}$ and $\tfrac{7}{9}$ lie in $C$?
2. Show that $C$ is symmetric: $x \in C$ exactly when $1 - x \in C$.
3. How many intervals does $C_{10}$ have, and what is their total length?
:::
