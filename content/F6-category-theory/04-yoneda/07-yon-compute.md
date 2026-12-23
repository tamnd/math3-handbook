---
title: Computing with presheaves
---

On a finite category, the results of this chapter are finite statements, and a program can test them. The package `yoneda` stores a presheaf $F$ on a finite category $\mathcal{C}$ as tables. The set $F(x)$ is $\{0, \dots, n_x - 1\}$, and for each morphism $f \colon x \to y$ the table of $F(f)$ lists the image in $F(x)$ of each element of $F(y)$. The categories come from the package `fincat` of Chapter 1.

## Presheaves and natural transformations

The function `Check` tests the laws of @def:yon-presheaf on the tables. The composite is reversed: $F(g \circ f)$ must equal $F(f) \circ F(g)$.

::: algorithm alg:yon-presheaves (Check a presheaf)
1. for each morphism $f \colon x \to y$
2. | check that $F(f)$ has one entry for each element of $F(y)$, with values in $F(x)$
3. for each object $x$, check that $F(1_x)$ is the identity
4. for each composable pair $f$, $g$, check $F(g \circ f)(i) = F(f)(F(g)(i))$ for each $i$
:::

::: lean alg:yon-presheaves
:::

```go file=examples/F6/yoneda/yoneda.go region=presheaf
for f := range C.Src { // F(f) goes from F(y) to F(x) for f: x → y
    x, y := C.Src[f], C.Tgt[f]
    if len(F.Map[f]) != F.Size[y] {
        return fmt.Errorf("yoneda: F(%s) does not start at F(%d)", C.Name(f), y)
    }
    for _, v := range F.Map[f] {
        if v < 0 || v >= F.Size[x] {
            return fmt.Errorf("yoneda: F(%s) does not land in F(%d)", C.Name(f), x)
        }
    }
}
for x := 0; x < C.Objects; x++ { // F(1_x) is the identity of F(x)
    for i, v := range F.Map[C.Id[x]] {
        if v != i {
            return fmt.Errorf("yoneda: F sends the identity of %d to a map that is not the identity", x)
        }
    }
}
for g := range C.Src { // F(g ∘ f) = F(f) ∘ F(g), in the reversed order
    for f := range C.Src {
        gf := C.Comp[g][f]
        if gf == fincat.None {
            continue
        }
        for i := range F.Map[g] {
            if F.Map[gf][i] != F.Map[f][F.Map[g][i]] {
                return fmt.Errorf("yoneda: F(%s ∘ %s) is not F(%s) ∘ F(%s)", C.Name(g), C.Name(f), C.Name(f), C.Name(g))
            }
        }
    }
}
```

The function `Representable` builds $\operatorname{Hom}(-, x)$. Its elements at $y$ are the morphisms $y \to x$, and $\operatorname{Hom}(f, x)$ sends $h$ to $h \circ f$. The function `Nats` lists the natural transformations from $F$ to $G$ by a search: it tries every family of maps $F(x) \to G(x)$ and keeps the families whose squares commute. The search is slow, but it does not use the Yoneda lemma, so it can test it.

## The Yoneda lemma

The function `Yoneda` builds the transformation $\alpha^e$ of @thm:yon-lemma from an element $e \in F(x)$, and `Evaluate` reads $\alpha_x(1_x)$ back.

::: algorithm alg:yon-nat (The transformation of an element)
1. for each object $y$
2. | for each morphism $h \colon y \to x$
3. | | send $h$ to $F(h)(e)$
:::

::: lean alg:yon-nat
:::

```go file=examples/F6/yoneda/yoneda.go region=yoneda
for y := 0; y < C.Objects; y++ {
    alpha[y] = []int{}
    for _, h := range C.Hom(y, x) {
        alpha[y] = append(alpha[y], F.Map[h][e]) // h ↦ F(h)(e)
    }
}
```

The test `TestYonedaRandom` takes $200$ random graphs, as presheaves on the parallel pair. For $x = 0$ and $x = 1$ it lists all transformations $\operatorname{Hom}(-, x) \Rightarrow F$ with `Nats`, and checks two things: there are $|F(x)|$ of them, and each one is $\alpha^e$ for its own value $e = \alpha_x(1_x)$. This is the bijection of the lemma, found by a search that does not know it. The test `TestCountsOnTwo` checks the count for a presheaf on $\mathsf{2}$, and `TestGraph` for the graph with two vertices and the edges $0 \to 1$, $1 \to 0$ and $1 \to 1$.

## The category of elements

The function `Elements` builds the category of @def:yon-elements. Each morphism $f \colon y \to x$ of $\mathcal{C}$ and each element $i \in F(x)$ give one morphism $(y, F(f)(i)) \to (x, i)$. Two such morphisms compose as their morphisms in $\mathcal{C}$ do.

::: algorithm alg:yon-elements (Category of elements)
1. number the pairs $(x, i)$ with $i \in F(x)$; these are the objects
2. for each object $(x, i)$ and each morphism $f \colon y \to x$ of $\mathcal{C}$
3. | add a morphism $(y, F(f)(i)) \to (x, i)$ over $f$
4. the composite of the morphisms over $g$ and $f$ is the morphism over $g \circ f$ with the target of $g$
:::

::: lean alg:yon-elements
:::

```go file=examples/F6/yoneda/yoneda.go region=elements
var objs [][2]int
at := map[[2]int]int{} // the object (x, i) of the category of elements
for x := 0; x < C.Objects; x++ {
    for i := 0; i < F.Size[x]; i++ {
        at[[2]int{x, i}] = len(objs)
        objs = append(objs, [2]int{x, i})
    }
}
E := &fincat.Cat{Objects: len(objs), Id: make([]int, len(objs))}
mor := map[[2]int]int{} // the morphism over f with the target t
var over []int          // the morphism of C under each morphism of E
for t, o := range objs {
    for f := range C.Src {
        if C.Tgt[f] == o[0] { // f: y → x gives (y, F(f)(i)) → (x, i)
            mor[[2]int{f, t}] = len(E.Src)
            E.Src = append(E.Src, at[[2]int{C.Src[f], F.Map[f][o[1]]}])
            E.Tgt = append(E.Tgt, t)
            E.Names = append(E.Names, C.Name(f))
            over = append(over, f)
        }
    }
    E.Id[t] = mor[[2]int{C.Id[o[0]], t}]
}
m := len(E.Src)
E.Comp = make([][]int, m)
for g := 0; g < m; g++ {
    E.Comp[g] = make([]int, m)
    for f := 0; f < m; f++ {
        E.Comp[g][f] = fincat.None
        if E.Tgt[f] == E.Src[g] {
            E.Comp[g][f] = mor[[2]int{C.Comp[over[g]][over[f]], E.Tgt[g]}]
        }
    }
}
```

The result is a `fincat.Cat`, so its laws are checked by the `Check` of Chapter 1. The function `Terminal` lists its terminal objects, and `Universal` lists the universal elements of $F$ as the $e$ for which $\alpha^e$ is a bijection at each object. The test `TestElements` checks @thm:yon-elements on $200$ random graphs and the two representable graphs: the two lists are the same for each of them. The test `TestActionGroupoid` builds @fig:yon-elements. It finds $18$ morphisms, each with an inverse, and no terminal object for $S_3$ acting on three points, and $36$ morphisms with six terminal objects for $S_3$ acting on itself.

::: check chk:yon-compute
1. How many morphisms does `Elements` build for $\operatorname{Hom}(-, 1)$ on the parallel pair?
2. For a presheaf $F$ on the parallel pair with $|F(0)| = m$ and $|F(1)| = n$, how many families of maps does `Nats(F, F)` try?
:::
