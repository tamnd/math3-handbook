---
title: Dedekind's criterion
---

A sublattice of a modular lattice is modular, and $N_5$ is not modular. So a modular lattice has no sublattice isomorphic to $N_5$. Dedekind's criterion says that this is the only obstruction.

::: theorem thm:mdi-dedekind (Dedekind's criterion) {lean="none: Mathlib at commit fc4f59e577f does not have this criterion; planned for Math3/A14/Ch02ModularDistributive.lean"}
A lattice is modular exactly when it has no sublattice isomorphic to $N_5$.
:::

::: proof
We showed above that a modular lattice has no such sublattice. Conversely, let $L$ be a lattice that is not modular. Take $x \le z$ and $y$ with $x \vee (y \wedge z) \ne (x \vee y) \wedge z$, and put
$$ o = y \wedge z, \quad a = x \vee (y \wedge z), \quad b = (x \vee y) \wedge z, \quad i = x \vee y . $$
By @eq:mdi-modular-inequality and the choice of $x$, $y$, $z$, we have $a < b$. Also $o \le a$ and $b \le i$. We compute the joins and meets with $y$. First, $y \wedge b = y \wedge (x \vee y) \wedge z = y \wedge z = o$, since $y \le x \vee y$. Since $o \le a \le b$, this gives $o \le y \wedge a \le y \wedge b = o$, so $y \wedge a = o$. Next, $y \vee a = y \vee x \vee (y \wedge z) = x \vee y = i$, since $y \wedge z \le y$. Since $a \le b \le i$, this gives $i = y \vee a \le y \vee b \le y \vee i = i$, so $y \vee b = i$.

Now $y$ is not comparable with $a$ or with $b$. If $y \le b$, then $y = y \wedge b = o \le a$, so $i = y \vee a = a$, and $b \le i = a$, which is false. If $b \le y$, then $b = y \wedge b = o \le a$, which is false. If $y \le a$, then $y \le b$, which we excluded. If $a \le y$, then $i = y \vee a = y$, so $b \le y$, which we excluded too. Next, $o < a$ and $b < i$. If $o = a$, then $a = o \le y$, and if $b = i$, then $y \le i = b$; both contradict what we showed. So $o < a < b < i$, and the element $y$ is different from all four. The joins and meets above show that $\{o, a, b, y, i\}$ is closed under $\vee$ and $\wedge$. It is a sublattice isomorphic to $N_5$, with $y$ in the place of the side element $c$ of @fig:mdi-n5-m3.
:::

The proof is the one of Burris and Sankappanavar [@burrissankappanavar1981, Theorem I.3.5]. @fig:mdi-dedekind shows the five elements that it builds.

::: figure fig:mdi-dedekind {fig=a14-mdi-dedekind width=0.55}
The pentagon that the proof of @thm:mdi-dedekind builds from $x \le z$ and $y$. The two elements $x \vee (y \wedge z)$ and $(x \vee y) \wedge z$ form the long side, and $y$ forms the short side.
:::

For the subgroups of $D_8$, take $x = \langle s \rangle$, $z = \langle s, r^2 \rangle$ and $y = \langle rs \rangle$. Then $o = 1$, $a = \langle s \rangle$, $b = \langle s, r^2 \rangle$ and $i = D_8$: the proof finds the pentagon of @ex:mdi-dihedral.

## A search for the pentagon

The criterion gives a test for finite lattices. Five elements $o, a, b, c, i$ with $a < b$, $a \vee c = b \vee c = i$ and $a \wedge c = b \wedge c = o$ form a pentagon when also $i \ne b$, $o \ne a$ and $c \notin \{o, i\}$. Then $c$ is not comparable with $a$ or $b$: from $c \le b$ we would get $i = b$, and from $a \le c$ we would get $o = a$. The program of the package searches the tables of the join and the meet for such elements.

```go file=examples/A14/lattices/modular.go region=find-n5
for a := range t.N {
    for b := range t.N {
        if a == b || !t.leq(a, b) {
            continue // we need a < b
        }
        for c := range t.N {
            i, o := t.Join[a][c], t.Meet[b][c]
            if t.Join[b][c] == i && t.Meet[a][c] == o && i != b && o != a && c != i && c != o {
                return []int{o, a, b, c, i}
            }
        }
    }
}
return nil
```

The test of the package runs it on the subgroups of $D_8$ and finds a pentagon. On the normal subgroups of $D_8$ it finds none.

::: check chk:mdi-dedekind

1. Run the proof of @thm:mdi-dedekind on $N_5$ itself with $x = a$, $z = b$ and $y = c$. Which five elements does it give?
2. The partitions of a set with three points form a lattice with five elements. Find them by the method of @ex:ltc-partitions, which treats four points. Is the lattice modular? Is it distributive?
:::
