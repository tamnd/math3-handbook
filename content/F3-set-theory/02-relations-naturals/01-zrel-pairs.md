---
title: Ordered pairs as sets
---

In F1 an ordered pair $(a, b)$ was a new kind of object, given by one rule (@def:sets-ordered-pair): two pairs are equal exactly when their first entries are equal and their second entries are equal. ZFC has no objects except sets, so a pair must be a set. We need a set, built from $a$ and $b$ by the axioms, from which we can read $a$ and $b$ back, in the right order. The set $\{a, b\}$ does not work, since $\{a, b\} = \{b, a\}$. It forgets the order.

## The Kuratowski pair

The idea is to mark the first entry by putting it in a set of its own.

::: definition def:zrel-kuratowski-pair (Kuratowski pair)
For sets $a$ and $b$, the **Kuratowski pair** of $a$ and $b$ is the set
$$ (a, b) = \{\{a\}, \{a, b\}\} . $$
We call $a$ its *first coordinate* and $b$ its *second coordinate*.
:::

::: lean def:zrel-kuratowski-pair
:::

The pair exists by the axiom of pairing, used three times: once for $\{a\} = \{a, a\}$, once for $\{a, b\}$, and once for the set of these two. @fig:zrel-kuratowski draws it as a tree. The first coordinate $a$ is in both elements of the pair, and the second coordinate $b$ is in one element only, unless $b = a$.

::: figure fig:zrel-kuratowski {fig=f3-zrel-kuratowski width=0.85}
The pair $(a, b)$ as a membership tree: the children of a node are its elements. Left: for $a \ne b$ the pair has two elements, $\{a\}$ and $\{a, b\}$, and $a$ is under both of them. Right: for $a = b$ the two elements are the same set $\{a\}$, so $(a, a) = \{\{a\}\}$ has one element.
:::

::: example ex:zrel-small-pairs (Pairs of small sets)
Let $0 = \emptyset$ and $1 = \{\emptyset\}$, as in Section 2.4. Then
$$ (0, 0) = \{\{0\}\} = \{1\}, \qquad (0, 1) = \{\{0\}, \{0, 1\}\}, \qquad (1, 0) = \{\{1\}, \{0, 1\}\} . $$
The sets $(0, 1)$ and $(1, 0)$ differ: the first has the element $\{0\}$, and the second does not, since $\{1\} \ne \{0\}$. In the codes of Section 1.7, $\{0\}$ has the code $2^0 = 1$ and $\{0, 1\}$ has the code $2^0 + 2^1 = 3$, so $(0, 1)$ has the code $2^1 + 2^3 = 10$.
:::

## The main property

The definition is right if it has the property that F1 asked of a pair.

::: theorem thm:zrel-pair (The property of the pair)
For all sets $a, b, c, d$:
$$ (a, b) = (c, d) \quad \text{if and only if} \quad a = c \text{ and } b = d . $$
:::

::: proof
If $a = c$ and $b = d$, then the two pairs are built from the same sets, so they are equal. For the converse, let $(a, b) = (c, d)$. We use two cases.

Case $a = b$. Then $(a, b) = \{\{a\}\}$ has one element. So $(c, d)$ has one element, and $\{c\} = \{c, d\}$, which gives $c = d$. Then $\{\{a\}\} = \{\{c\}\}$, so $\{a\} = \{c\}$ and $a = c$. So $a = b = c = d$.

Case $a \ne b$. Then $(a, b)$ has two elements, so $(c, d)$ has two elements, and $c \ne d$. The element $\{a\}$ of $(a, b)$ has one element, so in $(c, d)$ it must be the element with one element, which is $\{c\}$. So $\{a\} = \{c\}$ and $a = c$. The other elements must also be equal: $\{a, b\} = \{c, d\} = \{a, d\}$. Since $b \ne a$ and $b \in \{a, d\}$, we get $b = d$.
:::

::: lean thm:zrel-pair
:::

So the Kuratowski pair satisfies @def:sets-ordered-pair, and from now on "ordered pair" means this set. A proof in F1 that used only the rule of the pair is still a proof. The set has other properties that the rule does not give, for example $\{a\} \in (a, b)$. Nothing in mathematics depends on them, and a different choice of pair would serve as well. @exr:zrel-other-pair gives one.

## Reading the coordinates

How do we find $a$ and $b$ from the set $p = (a, b)$? The first coordinate is the element that is in every element of $p$:
$$ \bigcap p = \{a\} \cap \{a, b\} = \{a\}, \qquad \bigcup p = \{a\} \cup \{a, b\} = \{a, b\} . $$
So $a$ is the one element of $\bigcap p$. The second coordinate is the element of $\bigcup p$ that is not $a$, or $a$ itself if $\bigcup p$ has only one element. Both descriptions use only $\in$ and $=$, so "$x$ is the first coordinate of $p$" can be written as a formula of Section 1.2. This is what separation needs when it cuts sets of pairs out of larger sets in the next section.

The same idea gives ordered triples and lists. We let $(a, b, c) = ((a, b), c)$, and in general $(a_1, \dots, a_{n+1}) = ((a_1, \dots, a_n), a_{n+1})$. Two uses of @thm:zrel-pair show that $(a, b, c) = (a', b', c')$ exactly when $a = a'$, $b = b'$ and $c = c'$. Section 2.3 gives a second way to make lists: a list of length $n$ is a function on $\{0, 1, \dots, n - 1\}$.

## Pairs as codes

For hereditarily finite sets, the pair is a computation on codes. If $a$ and $b$ have the codes $a$ and $b$, then $\{a\}$ has the code $2^a$ and $\{a, b\}$ has the code $2^a + 2^b$ for $a \ne b$.

::: algorithm alg:zrel-pair (Pairs and their coordinates)
1. pair($a$, $b$): let $s = 2^a$ and $p = s \mathbin{|} 2^b$; if $p = s$, return the member list $[s]$; else return $[s, p]$
2. coordinates($[s]$): $a$ = the one member of $s$; return $(a, a)$
3. coordinates($[s, p]$): $a$ = the one member of $s$, $b$ = the one member of $p$ that is not in $s$; return $(a, b)$
:::

The code of the pair is $2^s + 2^p$, which for $b$ near 64 has more than $2^{63}$ binary digits. So `KPair` in the package examples/F3/hfset returns the codes of the two members of the pair, and not the code of the pair.

```go file=examples/F3/hfset/hfset.go region=pair
s := uint64(1) << a // the code of {a}
p := s | 1<<b       // the code of {a, b}
if p == s {
    return []uint64{s} // a = b, and the pair is {{a}}
}
return []uint64{s, p} // s < p, since p has the bit of s and one more bit
```

The function `Coords` reads the coordinates back. It also checks that the input is a pair: one member with one element, or two members, one with one element and one with two, the first inside the second.

```go file=examples/F3/hfset/hfset.go region=coords
switch len(ms) {
case 1: // {{a}} is the pair (a, a)
    if Size(ms[0]) != 1 {
        return 0, 0, false
    }
    a = Members(ms[0])[0]
    return a, a, true
case 2: // {{a}, {a, b}} with a ≠ b
    s, p := ms[0], ms[1]
    if s > p {
        s, p = p, s
    }
    if Size(s) != 1 || Size(p) != 2 || s&p != s {
        return 0, 0, false
    }
    a = Members(s)[0]      // the first coordinate is in both members
    b = Members(p &^ s)[0] // the second coordinate is in {a, b} only
    return a, b, true
}
return 0, 0, false
```

The tests of the package check @thm:zrel-pair on all $64 \cdot 64 = 4096$ pairs of sets with codes below 64: the 4096 member lists are all different, and `Coords` returns the two coordinates of each.

::: check chk:zrel-pairs
1. Write $(1, 1)$ and $(0, \{1\})$ with braces only, where $0 = \emptyset$ and $1 = \{\emptyset\}$.
2. Show that $(a, b) = \{\{b\}, \{a, b\}\}$ only when $a = b$.
3. Is $\{\{0\}, \{1\}\}$ a pair? Explain with the description of the coordinates.
:::
