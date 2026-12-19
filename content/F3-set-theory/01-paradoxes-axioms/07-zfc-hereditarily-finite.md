---
title: Hereditarily finite sets
---

Which sets can we build from $\emptyset$ with pairing, union and power set in finitely many steps? This section describes all of them, codes each one by a natural number, and shows that together they satisfy every axiom of ZFC except infinity. So infinity does not follow from the other axioms, and a computer can store each of these sets as one integer.

## The stages

Define the sets $H_n$ by recursion on $n$:
$$ H_0 = \emptyset, \qquad H_{n+1} = \mathcal{P}(H_n) . $$
So $H_1 = \{\emptyset\}$, $H_2 = \{\emptyset, \{\emptyset\}\}$ and $H_3 = \{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}, \{\emptyset, \{\emptyset\}\}\}$, as in @ex:zfc-power-small. The set $H_n$ has $t(n)$ elements, where $t(0) = 0$ and $t(n + 1) = 2^{t(n)}$. The numbers $t(n)$ are $0, 1, 2, 4, 16, 65536$, and $t(6) = 2^{65536}$ has 19729 decimal digits.

::: definition def:zfc-hereditarily-finite (Hereditarily finite set)
A set $x$ is a **hereditarily finite set** if $x \in H_n$ for some natural number $n$. We write $\mathrm{HF}$ for the class of hereditarily finite sets.
:::

::: lean def:zfc-hereditarily-finite
:::

The name has this reason. Each $H_n$ is finite, so each hereditarily finite set is finite; its elements are in $H_{n-1}$, so they are also finite; and so on down. Conversely, under foundation, a set is hereditarily finite exactly when it is finite, its elements are finite, their elements are finite, and so on (@exr:zfc-hf-finite). With the axiom of infinity, $\mathrm{HF} = \bigcup \{H_n : n \in \omega\}$ is a set by replacement and union. Chapter 10 calls it $V_\omega$.

::: lemma lem:zfc-stages (The stages grow)
For each $n$:

1. $H_n \subseteq H_{n+1}$;
2. if $x \in H_n$ and $y \in x$, then $y \in H_n$;
3. if $x \subseteq H_n$, then $x \in H_{n+1}$.
:::

::: proof
Part 3 is the definition of $H_{n+1}$. We prove parts 1 and 2 together by induction on $n$. For $n = 0$ there is nothing to prove, since $H_0$ is empty. Assume both parts for $n$. Let $x \in H_{n+1}$, so $x \subseteq H_n$. By part 1 for $n$, $x \subseteq H_{n+1}$, so $x \in H_{n+2}$. This is part 1 for $n + 1$. If $y \in x$, then $y \in H_n \subseteq H_{n+1}$. This is part 2 for $n + 1$.
:::

::: lean lem:zfc-stages
:::

By part 2, an element of a hereditarily finite set is hereditarily finite. A class with this property is *transitive*. Chapter 2 makes transitive sets a main tool.

## Ackermann's coding

Each natural number $n$ has a unique binary expansion $n = \sum_{i \in B(n)} 2^i$, where $B(n)$ is the finite set of positions of the 1-bits of $n$. For example $B(11) = \{0, 1, 3\}$, since $11 = 2^0 + 2^1 + 2^3$. Since $i < 2^i \le n$ for each $i \in B(n)$, each element of $B(n)$ is less than $n$. So we can define the sets $d(n)$ by strong recursion:
$$ d(n) = \{d(i) : i \in B(n)\} . $$
Then $d(0) = \emptyset$, since $B(0)$ is empty, and $d(1) = \{d(0)\} = \{\emptyset\}$. Next $d(2) = \{d(1)\} = \{\{\emptyset\}\}$, $d(3) = \{d(0), d(1)\} = \{\emptyset, \{\emptyset\}\}$, and $d(11) = \{d(0), d(1), d(3)\} = \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}$. @fig:zfc-hf-trees draws the sets $d(0)$ to $d(15)$ as trees.

::: figure fig:zfc-hf-trees {fig=f3-zfc-hf-trees width=0.95}
The sets $d(0)$ to $d(15)$ as trees. The children of a node are its elements, and a node with no children is $\emptyset$. Under each tree is its code $n$ in decimal and in binary. The 1-bits of $n$ name the children: the tree of $n$ has the tree of $i$ as a child exactly when bit $i$ of $n$ is 1.
:::

::: theorem thm:zfc-ackermann (Ackermann's coding)
The map $d$ is a bijection from $\mathbb{N}$ onto $\mathrm{HF}$. Its inverse $c$ satisfies
$$ c(x) = \sum_{y \in x} 2^{c(y)} $$
for each $x \in \mathrm{HF}$. For hereditarily finite $x$ and $y$, $y \in x$ exactly when bit $c(y)$ of $c(x)$ is 1, and then $c(y) < c(x)$. The set $H_n$ is $\{d(i) : i < t(n)\}$.
:::

::: proof
*$d$ is injective.* We show by strong induction on $k$: if $\max(m, n) = k$ and $d(m) = d(n)$, then $m = n$. Let $i \in B(m)$. Then $d(i) \in d(m) = d(n)$, so $d(i) = d(j)$ for some $j \in B(n)$. Both $i$ and $j$ are less than $k$, so $i = j$ by the induction hypothesis. So $B(m) \subseteq B(n)$. In the same way $B(n) \subseteq B(m)$. So $m$ and $n$ have the same binary expansion, and $m = n$.

*The image of $d$.* We show by induction on $k$ that $H_k = \{d(i) : i < t(k)\}$. For $k = 0$ both sides are empty. Assume the claim for $k$. Let $n < t(k + 1) = 2^{t(k)}$. Then $B(n) \subseteq \{0, \dots, t(k) - 1\}$, so $d(n) \subseteq H_k$ by the hypothesis, and $d(n) \in H_{k+1}$. Conversely let $x \in H_{k+1}$, so $x \subseteq H_k$. Each $y \in x$ is $d(i_y)$ for one $i_y < t(k)$, and the numbers $i_y$ are different for different $y$ since $d$ is a function. Let $n = \sum_{y \in x} 2^{i_y}$. Then $n < 2^{t(k)}$, $B(n) = \{i_y : y \in x\}$, and $d(n) = x$.

So $d$ maps $\mathbb{N}$ onto $\mathrm{HF}$, since $t(k) \to \infty$, and $d$ is a bijection. Let $c$ be its inverse. For $x = d(n)$ the set $B(n)$ is $\{c(y) : y \in x\}$, which gives the formula for $c(x)$ and the rule for membership. If $y \in x$, then $c(y) < 2^{c(y)} \le c(x)$.
:::

The membership rule makes $\mathrm{HF}$ into arithmetic. The relation $y \in x$ becomes "bit $c(y)$ of $c(x)$ is 1", which a computer tests with one shift. Ackermann introduced this coding in 1937, in a paper on the consistency of set theory [@ackermann1937].

::: example ex:zfc-codes (Codes of small sets)
The code of $\{\emptyset, \{\{\emptyset\}\}\}$ is $2^{c(\emptyset)} + 2^{c(\{\{\emptyset\}\})} = 2^0 + 2^2 = 5$, since $c(\{\{\emptyset\}\}) = 2^{c(\{\emptyset\})} = 2^1$. In the other direction, $13 = 2^0 + 2^2 + 2^3$, so $d(13) = \{d(0), d(2), d(3)\} = \{\emptyset, \{\{\emptyset\}\}, \{\emptyset, \{\emptyset\}\}\}$. The code of $H_n$ is $\sum_{i < t(n)} 2^i = 2^{t(n)} - 1 = t(n+1) - 1$, so the codes of $H_0, \dots, H_4$ are $0, 1, 3, 15, 65535$.
:::

## The coding as a program

The two maps $c$ and $d$ are recursions on trees and on bits.

::: algorithm alg:zfc-ackermann (Ackermann coding)
1. encode($x$): let $n = 0$; for each element $y$ of $x$: set bit encode($y$) of $n$ to 1; return $n$
2. decode($n$): let $x = \emptyset$; for each $i$ with bit $i$ of $n$ equal to 1: add decode($i$) to $x$; return $x$
:::

The package examples/F3/hfset stores a set as a `Tree`, the slice of its elements, and a code as a `*big.Int`, since codes grow fast. Setting a bit that is already set does nothing, so an element listed twice counts once, as extensionality requires.

```go file=examples/F3/hfset/hfset.go region=encode
n := new(big.Int)
for _, y := range t {
    c := Encode(y)
    if !c.IsInt64() || c.Int64() > 1<<30 {
        panic("hfset: a member has a code too large for a bit position")
    }
    n.SetBit(n, int(c.Int64()), 1) // add 2^code(y), once for each member
}
return n
```

```go file=examples/F3/hfset/hfset.go region=decode
t := Tree{}
for i := 0; i < n.BitLen(); i++ {
    if n.Bit(i) == 1 {
        t = append(t, Decode(big.NewInt(int64(i)))) // bit i is set: the set with code i is a member
    }
}
return t
```

The operations of Sections 1.3 and 1.4 become bit operations on codes. A code below $2^{64}$ fits in a `uint64`, and its elements have codes below 64.

::: algorithm alg:zfc-hf-ops (Operations on codes)
1. membership: $y \in x$ when bit $y$ of $x$ is 1
2. pair: $\{a, b\}$ has the code $2^a \mathbin{|} 2^b$, where $|$ is bitwise or
3. union: $\bigcup x$ has the code $y_1 \mathbin{|} \dots \mathbin{|} y_k$, where $y_1, \dots, y_k$ are the elements of $x$
4. separation: $\{y \in x : p(y)\}$ has the code of $x$ with the bits $y$ that fail $p$ set to 0
5. power set: $\mathcal{P}(x)$ has the code $\sum 2^s$ over all $s$ with $s \mathbin{\&} x = s$, where $\&$ is bitwise and
:::

Step 3 holds because the bits of $y_i$ are the elements of $y_i$, so a bit of the result is set exactly when it is an element of some element of $x$. Step 5 holds because the subsets of $x$ are the codes whose bits are some of the bits of $x$. The program runs through these submasks with the rule $s \mapsto (s - 1) \mathbin{\&} x$, which gives each submask once, from $x$ down to 0.

```go file=examples/F3/hfset/hfset.go region=union
var u uint64
for _, y := range Members(x) {
    u |= y // the bits of y are the members of y
}
return u
```

```go file=examples/F3/hfset/hfset.go region=power
p := new(big.Int)
for s := x; ; s = (s - 1) & x { // the subsets s of x, from x down to 0
    p.SetBit(p, int(s), 1)
    if s == 0 {
        break
    }
}
return p
```

The tests check that $\lvert \mathcal{P}(x) \rvert = 2^{\lvert x \rvert}$ for all codes $x < 2^{12}$, and that a list of elements and its shuffles with repeats give the same code. They also check that each nonempty code has an $\in$-minimal element, its lowest bit. Last, they compute the codes of $H_0, \dots, H_4$: the code of $H_4$ is $65535$, and the code of $H_5$ has $65536$ bits.

## A model of all axioms but infinity

We say that a formula *holds in* $\mathrm{HF}$ if it is true when each quantifier $\forall x$ and $\exists x$ ranges only over hereditarily finite sets. This is the same as truth in the structure $(\mathrm{HF}, \in)$ in the sense of first-order logic in F2.

::: theorem thm:zfc-hf-model (The hereditarily finite sets as a model)
Each axiom of ZFC except infinity holds in $\mathrm{HF}$. The negation of the axiom of infinity holds in $\mathrm{HF}$.
:::

::: proof
We use @lem:zfc-stages and @thm:zfc-ackermann. Elements of hereditarily finite sets are hereditarily finite, and a finite set $x \subseteq \mathrm{HF}$ is in $\mathrm{HF}$: each element is in some $H_{n}$, take $n$ larger than all of them, and then $x \subseteq H_n$, so $x \in H_{n+1}$.

*Extensionality.* If $x, y \in \mathrm{HF}$ have the same hereditarily finite elements, they have the same elements, since all their elements are hereditarily finite. So $x = y$.

*Separation.* For $x \in \mathrm{HF}$ and a formula $\varphi$, the set $\{y \in x : \varphi(y) \text{ holds in } \mathrm{HF}\}$ is a finite subset of $\mathrm{HF}$, so it is in $\mathrm{HF}$.

*Pairing, union and power set.* For $a, b \in \mathrm{HF}$ the set $\{a, b\}$ is a finite subset of $\mathrm{HF}$. For $x \in \mathrm{HF}$ the set $\bigcup x$ is a finite union of finite sets of hereditarily finite sets, so it is in $\mathrm{HF}$. If $x \subseteq H_n$, each subset of $x$ is in $H_{n+1}$, so $\mathcal{P}(x) \subseteq H_{n+1}$ and $\mathcal{P}(x) \in H_{n+2}$. In each case the set that the axiom asks for is the real one, and it is in $\mathrm{HF}$.

*Replacement.* Let $\psi$ define a class function $F$ on $x \in \mathrm{HF}$ when its quantifiers range over $\mathrm{HF}$. The values $F(y)$ for $y \in x$ are hereditarily finite, and there are finitely many of them. So $F[x]$ is a finite subset of $\mathrm{HF}$, and it is in $\mathrm{HF}$.

*Foundation.* Let $x \in \mathrm{HF}$ be nonempty, and let $y$ be its element with the least code. If $z \in y \cap x$, then $c(z) < c(y)$ by @thm:zfc-ackermann, which contradicts the choice of $y$. So $y \cap x = \emptyset$.

*Choice.* Let $\mathcal{F} \in \mathrm{HF}$ be a set of nonempty sets. Let $f(X)$ be the element of $X$ with the least code. The function $f$ is a finite set of ordered pairs of hereditarily finite sets. With the pairs of Chapter 2, each such pair is in $\mathrm{HF}$, so $f \in \mathrm{HF}$.

*Infinity fails.* An inductive set contains the different sets $\emptyset, S(\emptyset), S(S(\emptyset)), \dots$ (@exr:zfc-successors-differ), so it is infinite. Each hereditarily finite set is finite, so none is inductive.
:::

::: lean thm:zfc-hf-model
:::

So, if ZFC is consistent, the axioms of ZFC without infinity do not prove infinity. If they did, the proof would also work inside $\mathrm{HF}$, where infinity is false, and ZFC would prove a contradiction. In this sense infinity is the one axiom that takes set theory past the finite. The other axioms only build finite sets from finite sets.

::: check chk:zfc-hereditarily-finite
1. Compute $d(6)$ and $d(9)$, and find the code of $\{\{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}$.
2. The set with code 11 has which elements, as codes? What is the code of its union?
3. Why is $\omega$ not in $\mathrm{HF}$?
:::
