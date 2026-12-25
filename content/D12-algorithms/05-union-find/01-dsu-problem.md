---
title: The disjoint-set problem
---

Kruskal's algorithm (@alg:kruskal) takes the edges of a graph in the order of their weights. For each edge it asks one question: do the two ends lie in one component of the forest built so far? The components only grow, since edges are added and never removed. A search of the forest for each edge costs $O(n)$ steps, and $m$ edges then cost $O(mn)$. This chapter answers the question in an amortized time that is a constant for all practical purposes.

## Operations on disjoint sets

::: definition def:dsu-disjoint-sets (Disjoint-set structure)
A **disjoint-set structure** keeps a family of disjoint sets. Each set has one of its elements as its representative. The structure has three operations:

1. $\mathrm{MakeSet}(x)$ adds the new set $\{x\}$, for an element $x$ that is in no set yet;
2. $\mathrm{Find}(x)$ returns the representative of the set that contains $x$;
3. $\mathrm{Union}(x, y)$ replaces the sets of $x$ and $y$ by their union, if they are different, and gives the union a representative.
:::

::: lean def:dsu-disjoint-sets
:::

A disjoint-set structure is also called a union-find structure. Two elements $x$ and $y$ lie in one set exactly when $\mathrm{Find}(x) = \mathrm{Find}(y)$, as long as no union comes between the two finds. In this chapter, $n$ is the number of MakeSet operations and $m$ is the number of all operations, so $m \geq n$. The sets are the blocks of a partition of the $n$ elements, and the partition only becomes coarser.

The problem has many uses:

- In Kruskal's algorithm, the sets are the vertex sets of the components of the forest. An edge $uv$ is taken when $\mathrm{Find}(u) \neq \mathrm{Find}(v)$, and then $\mathrm{Union}(u, v)$ joins the two components.
- A graph whose edges arrive one at a time has components that only grow. The structure tells at each moment whether two vertices are joined by a path.
- A compiler reads statements that say "these two names are the same variable". The classes of names are the sets, and each statement is a union [@galler1964].

## Linked lists

The simplest structure keeps each set as a list of its elements, and each element stores the name of its set. The name is the representative. Then $\mathrm{Find}(x)$ reads the name of $x$ in one step. $\mathrm{Union}$ must change the name of each element of one of the two lists. The rule that saves time is to relabel the shorter list.

```go file=examples/D12/unionfind/lists.go region=lists
a, b := l.name[x], l.name[y]
if a == b {
    return false
}
if len(l.members[a]) < len(l.members[b]) { // relabel the smaller list
    a, b = b, a
}
for _, z := range l.members[b] {
    l.name[z] = a
    l.Relabels++
}
l.members[a] = append(l.members[a], l.members[b]...)
l.members[b] = nil
```

::: proposition prop:dsu-lists (Lists with the smaller list relabelled) {lean="none: this library has not stated the linked lists with the smaller list relabelled as a program with a count of its steps"}
With linked lists and the rule that the shorter list is relabelled, a sequence of $m$ operations that contains $n$ MakeSet operations costs $O(m + n \log n)$ steps.
:::

::: proof
A MakeSet and a Find cost $O(1)$ steps each. A union costs $O(1)$ steps plus one step for each element that it relabels. Follow one element $x$. When $x$ is relabelled, its list is the shorter one, so the list of $x$ after the union is at least twice as long as before. A list has at most $n$ elements, so $x$ is relabelled at most $\log_2 n$ times. So all unions together relabel at most $n \log_2 n$ elements.
:::

The bound is tight for this structure. Start with $n = 2^k$ sets of one element and join them in pairs, then the pairs in pairs, and so on, as in a tournament. Each of the $k$ rounds relabels $n/2$ elements, so the $n - 1$ unions relabel $\frac{n}{2} \log_2 n$ elements. The rest of the chapter replaces the lists by trees, in which a union is cheap and a find does the work.

::: check chk:dsu-problem
1. Start from the sets $\{1\}, \dots, \{6\}$ and do $\mathrm{Union}(1, 2)$, $\mathrm{Union}(3, 4)$, $\mathrm{Union}(2, 4)$ and $\mathrm{Union}(5, 6)$. Which sets are left?
2. In the lists of @prop:dsu-lists, how many relabels do the unions of question 1 make?
3. Which questions of Kruskal's algorithm are finds, and which steps are unions?
:::
