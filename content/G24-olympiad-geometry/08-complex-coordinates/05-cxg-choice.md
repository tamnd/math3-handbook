---
title: When to choose complex numbers
---

Complex numbers turn a figure into algebra, and the algebra can grow fast. This section says when the method pays, and how to write a solution that a reader can check.

## Signs that the method fits

- Many points are on one circle. Make it the unit circle. Then $\overline{a} = 1/a$, and chords, tangents, feet and the orthocentre have short formulas (@sec:cxg-unit-circle).
- The figure has turns through fixed angles: equilateral triangles, squares, regular polygons. A turn is a product with $\omega$, $i$ or another root of unity (@sec:cxg-similar).
- The claim is that an angle is right, that lines are parallel, or that points are concyclic. Then the end is one test from @prop:cxg-lines or @thm:cxg-concyclic.

## Signs that it does not fit

- The figure has two or more circles in general position. Only one of them can be the unit circle.
- The data are ratios of angles, as in IMO 2020/1 (@sec:cxg-olympiad). An angle $2x$ is a square of $e^{ix}$, and an angle $3x$ is a cube, so the formulas need roots.
- The figure has a bisector, an incircle or an excircle. Then we need the square roots of @lem:cxg-square-roots, and the choice of signs must be done with care.
- The claim is about a sum of lengths. A sum of moduli does not simplify.

In these cases angles, the power of a point or the maps of Chapter 6 are often shorter.

## How to write a solution

A solution with coordinates is a proof like any other, so it must give its reasons. Use these five steps.

1. Say how you put the figure in the plane: which circle is the unit circle, or which point is 0.
2. Name the free points and the conditions on them: on the unit circle, different from each other, and in which sense they run.
3. Give each other point by a formula, with the result that gives the formula.
4. For each fraction, say why the denominator is not 0. Usually this is because two points are different.
5. Finish with one test, and say which result turns the test into the claim. Look at the cases that the test leaves out.

::: example ex:cxg-reflect-midpoint (The reflection of the orthocentre in a midpoint)
Let $ABC$ be a triangle with the circumcentre $O$, the orthocentre $H$ and the midpoint $M$ of $BC$. Show that the reflection of $H$ in $M$ is the point of the circumcircle opposite to $A$.

*The search.* Chapter 2 proves this with angles (@thm:cyq-reflect-orthocentre (b)). Here the vertices are on one circle, and $h = a + b + c$, so the method fits.

::: proof
Let the circumcircle be the unit circle, so $o = 0$. The free points are $a$, $b$, $c$ on the unit circle, different from each other. By @prop:cxg-orthocentre, $h = a + b + c$, and $m = (b + c)/2$ by the table of @sec:cxg-dictionary. The reflection of $H$ in $M$ is the point $h'$ with the midpoint $m$ of $H$ and $H'$, so $h' = 2m - h = -a$. The point $-a$ is on the unit circle, and $O = 0$ is the midpoint of $A$ and it, so it is the point opposite to $A$. No denominator contains a letter, so no case is left out.
:::
:::

## Testing a guess by numbers

Before you prove a claim, you can test it on random figures. In the program `examples/G24/cxgeo`, a claim about a triangle on the unit circle is a function that returns 0 when the claim holds. The region below tries it on random triangles and returns the largest modulus that it finds.

```go file=examples/G24/cxgeo/cxgeo.go region=guess
// Guess is a statement about a triangle abc on the unit circle. It returns
// a number that is 0 when the statement holds for this triangle.
type Guess func(a, b, c complex128) complex128

// Worst tries the guess on n random triangles on the unit circle, with a
// fixed seed. It returns the largest modulus of the result. A small value
// is evidence, not a proof.
func Worst(g Guess, n int, seed uint64) float64 {
    r := rand.New(rand.NewPCG(seed, 8))
    on := func() complex128 { return cmplx.Rect(1, 2*math.Pi*r.Float64()) }
    worst := 0.0
    for k := 0; k < n; k++ {
        worst = math.Max(worst, cmplx.Abs(g(on(), on(), on())))
    }
    return worst
}
```

The test file `cxgeo_test.go` tries two guesses on 10,000 triangles. The first says that the reflection of $H$ in $BC$ is on the circumcircle, and its worst value is about $1.3 \cdot 10^{-15}$. The second says that $O$, the incentre $I$ and $H$ are collinear, and its worst value is near 1. So the second guess is false, and one of the random triangles is a counterexample. The first guess is still only probable. A small number is evidence and no proof, because rounding hides small errors and 10,000 triangles are not all triangles. The proof is @exr:cxg-reflect-orthocentre.

::: check chk:cxg-choice
1. For each problem, say whether complex numbers fit well, and why. (a) Squares are built on the sides of a parallelogram. (b) Two circles meet at $P$ and $Q$, and a line through $P$ meets them again. (c) In a triangle, $\angle A = 2\angle B$.
2. Write a `Guess` that is 0 when the foot of the altitude from $A$ is on the nine-point circle. Use the function `Foot(a, b, z)` of the package, the foot from $z$ on the line $ab$.
3. A guess has the worst value $3 \cdot 10^{-16}$ on $10^6$ triangles. Is the claim proved?
:::
