---
title: Computing the pieces
---

All subgroups of this chapter are defined with words such as "largest" or "all". A program needs a short list of steps instead. For a permutation group with some thousand elements we can list the elements and work with sets. Then a few simple operations are enough.

## The algorithm

The basic operation is the core. For a subgroup $H$ of $G$ the largest normal subgroup of $G$ inside $H$ is the intersection of all conjugates of $H$. To find it we need only the generators of $G$.

::: algorithm alg:gfit-fitting (Fitting subgroup, radical and layer) {lean="none: checked by the Go tests"}
Input: a list of the elements of a finite group $G$, some generators of $G$, and a Sylow $p$-subgroup $P_p$ for each prime $p$ that divides $|G|$. Output: $F(G)$, $R(G)$, $E(G)$ and $F^*(G)$.

1. *Core of a subgroup $H$.* Keep only the $x \in H$ with $sxs^{-1} \in H$ for each generator $s$. Repeat this with the smaller set until nothing changes.
2. *$p$-core of a quotient.* For a normal subgroup $N$ compute the core of $P_pN$. It is the preimage of $O_p(G/N)$.
3. *Fitting subgroup of a quotient.* The product of the groups from step 2 over all $p$ is the preimage of $F(G/N)$. For $N = 1$ this is $F(G)$.
4. *Radical.* Start with $N = 1$. Replace $N$ by the group from step 3 until nothing changes. The result is $R(G)$.
5. *Layer.* Let $F = F(G)$, $C = C_G(F)$ and $Z = C \cap F$. Find the minimal normal subgroups $M/Z$ of $G/Z$ with $M \le C$: for $x \in C$ outside $Z$ take the normal closure of $x$ in $G$ times $Z$, and keep the smallest ones. Let $S$ be the product of $Z$ and all these $M$. Then $E(G) = [S, S]$.
6. The product $E(G)F(G)$ is $F^*(G)$.
:::

Let us see why the steps are correct. Each set in step 1 is the intersection of $H$ with some of its conjugates, so it is a subgroup. At the end it is mapped to itself by each generator, so it is normal in $G$. Step 1 never removes an element of a normal subgroup of $G$ inside $H$. So the result is the core.

For step 2 let $P = P_p$. The group $PN/N$ is a Sylow $p$-subgroup of $G/N$, and the intersection of its conjugates is $O_p(G/N)$ by @eq:gfit-core. The preimages of these conjugates are the conjugates of $PN$. Step 3 is @eq:gfit-product, and step 4 is the Fitting series from Section 7.8.

For step 5 look again at the proof of @thm:gfit-bender. No $M/Z$ is abelian, because then $M$ would be nilpotent and $M \le C \cap F = Z$. So $M/Z$ is a product of nonabelian simple groups $L/Z$. By @lem:gfit-lift each $[L, L]$ is a component, and $L = [L, L]Z$. As $Z$ is central in $S$, the group $[S, S]$ is a product of components, and $[S, S] \le E(G)$. Conversely let $K$ be a component. It commutes with $F$, so $K \le C$. We have $Z(K) \le Z(E(G)) \le F$, so $K \cap Z = Z(K)$. Hence $KZ/Z$ is simple, and its conjugates generate a minimal normal subgroup of $G/Z$, as in Step 2 of the proof of @thm:gfit-inner. So $K \le S$, and $K = [K, K] \le [S, S]$.

## The program

In Go a subgroup is a set of positions in the list of the elements. The method `Conj(s, x)` gives $sxs^{-1}$, and `Join` gives the subgroup that some sets generate.

```go file=examples/A15/fitting/fitting.go region=core
// Core returns the largest normal subgroup of G in the subgroup h.
func (g *Group) Core(h Set) Set {
    for size := h.Len(); ; {
        d := make(Set, len(h))
        for x := range h {
            d[x] = h[x]
            for _, s := range g.Gens {
                d[x] = d[x] && h[g.Conj(s, x)]
            }
        }
        h = d
        if h.Len() == size {
            return h
        }
        size = h.Len()
    }
}

// PCore returns the preimage in G of O_p(G/N): the core of PN, for a Sylow
// p-subgroup P.
func (g *Group) PCore(p int, n Set) Set {
    pn, _ := g.Span(append(n.List(), g.sylow[p]...)...)
    return g.Core(pn)
}

// Fitting returns the preimage in G of the Fitting subgroup of G/N.
func (g *Group) Fitting(n Set) Set {
    f := n
    for _, p := range primes(len(g.Elems)) {
        f = g.Join(f, g.PCore(p, n))
    }
    return f
}

// Radical returns the solvable radical of G, the last member of the Fitting
// series 1 < F(G) < ...
func (g *Group) Radical() Set {
    r := g.One()
    for {
        f := g.Fitting(r)
        if f.Len() == r.Len() {
            return r
        }
        r = f
    }
}
```

The layer follows step 5. The method `Minimal` returns the subgroups $M$, and with $N = 1$ and $C = G$ it gives the socle of $G$.

```go file=examples/A15/fitting/fitting.go region=star
// Layer returns E(G), the derived subgroup of S, where S/Z is the product of
// the minimal normal subgroups of G/Z in C/Z, C = C_G(F) and Z = the
// intersection of C and F.
func (g *Group) Layer() Set {
    f := g.Fitting(g.One())
    c := g.Centralizer(f)
    z := Meet(c, f)
    return g.Derived(g.Join(append(g.Minimal(z, c), z)...))
}

// Star returns the generalized Fitting subgroup F^*(G) = E(G)F(G).
func (g *Group) Star() Set { return g.Join(g.Layer(), g.Fitting(g.One())) }
```

For a group with millions of elements we would not list the elements. The stabilizer chains of @sec:alt-schreier-sims give the order of such a group and a membership test, but the core and the centralizer then need better methods.

## Results

| Group $G$ | $\lvert G \rvert$ | $\lvert F(G) \rvert$ | Orders of the components | $\lvert F^*(G) \rvert$ | $\lvert R(G) \rvert$ |
| --- | --- | --- | --- | --- | --- |
| $\mathrm{GL}_2(3)$ | 48 | 8 | none | 8 | 48 |
| $A_4 \times S_3$ | 72 | 12 | none | 12 | 72 |
| $\mathrm{SL}_2(5)$ | 120 | 2 | 120 | 120 | 2 |
| $\mathrm{GL}_2(5)$ | 480 | 4 | 120 | 240 | 4 |
| $S_6$ | 720 | 1 | 360 | 360 | 1 |
| $A_5 \times S_4$ | 1440 | 4 | 60 | 240 | 24 |
| $A_5 \wr \mathbb{Z}/2$ | 7200 | 1 | 60, 60 | 3600 | 1 |
| the group of @ex:gfit-two-sl25 | 7200 | 2 | 120, 120 | 7200 | 2 |

The tests compare these results with the theorems of the chapter. In each group of the table the program checks $C_G(F^*(G)) \le F^*(G)$. It also computes $F(G)$ in a second way, as the set of all $x$ with a nilpotent normal closure. Baer's theorem is tested in the same way for one subgroup from each of the 56 classes of subgroups of $S_6$.

In the row of $\mathrm{GL}_2(5)$ the three numbers 4, 120 and 240 show again why both parts are necessary. The groups $F(G)$ and $E(G)$ have the product $F^*(G)$ of order $4 \cdot 120/2 = 240$, and the center of $\mathrm{SL}_2(5)$ is counted only once.

::: check chk:gfit-computing
1. Let $G = S_4$ with the generators $(1\ 2\ 3\ 4)$ and $(1\ 2)$, and let $H$ be the stabilizer of the point 4. Do step 1 by hand. Which elements are left after the first round, and what is the core?
2. The table gives $|F(G)| = 1$ for $S_6$ and for $A_5 \wr \mathbb{Z}/2$. What do we know then about $F^*(G)$?
3. For which rows of the table is $G$ solvable? How does one see this in the table?
:::
