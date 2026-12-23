---
title: Finite affine planes
---

The four-point model of @sec:hax-incidence satisfies the incidence axioms and Playfair's axiom with exactly one parallel. It is the smallest member of a family of finite models. Order and congruence play no part in this section.

::: definition def:hax-affine-plane (Finite affine plane)
An affine plane is an incidence geometry in which, for each line $\ell$ and each point $P$ not on $\ell$, exactly one line through $P$ is parallel to $\ell$. A **finite affine plane** is an affine plane with finitely many points.
:::

::: lean def:hax-affine-plane
:::

## The plane over a field

Let $K$ be a [[field]] with $q$ elements. The affine plane over $K$ has the points $(x, y)$ with $x, y \in K$, and two kinds of lines: for each $m, b \in K$ the line $y = mx + b$, and for each $c \in K$ the line $x = c$.

::: proposition prop:hax-plane-over-field (The plane over a field) {lean="none: this library has not stated it yet"}
For each finite field $K$ with $q$ elements, the affine plane over $K$ is a finite affine plane with $q^2$ points and $q^2 + q$ lines.
:::

::: proof
Let $(x_1, y_1) \ne (x_2, y_2)$. If $x_1 = x_2$, the line $x = x_1$ holds both points, and no line $y = mx + b$ does, since it holds one point for each value of $x$. If $x_1 \ne x_2$, the line $y = mx + b$ holds both exactly when $m = (y_2 - y_1)/(x_2 - x_1)$ and $b = y_1 - m x_1$, and no line $x = c$ holds both. So I1 holds. Each line has $q \ge 2$ points, and $(0, 0)$, $(1, 0)$, $(0, 1)$ are not collinear.

Two lines $y = mx + b$ and $y = m'x + b'$ with $m \ne m'$ meet at $x = (b' - b)/(m - m')$. With $m = m'$ and $b \ne b'$ they are parallel. Two lines $x = c$ and $x = c'$ with $c \ne c'$ are parallel, and a line $x = c$ meets each line $y = mx + b$. So the parallels to a line are the lines of the same slope, or the other lines $x = c'$. Through a point off the line exactly one of them passes. There are $q^2$ lines $y = mx + b$ and $q$ lines $x = c$.
:::

For a prime $p$ this gives the plane over $\mathbb{F}_p$ of order $p$. The integers modulo $4$ do not form a field, and they do not give a plane: the points $(0, 0)$ and $(2, 0)$ lie on the two lines $y = 0$ and $y = 2x$. A field with four elements exists all the same. Its elements are $0$, $1$, $a$ and $a + 1$, with $1 + 1 = 0$ and $a^2 = a + 1$. The tables follow from these rules; for example $a(a + 1) = a^2 + a = 2a + 1 = 1$.

## Counting

::: proposition prop:hax-finite-affine-counts (Counts in a finite affine plane) {lean="none: the proof is long and is left to a later pass"}
In a finite affine plane there is a number $n \ge 2$, the [order]{.idx key="finite affine plane!order"} of the plane, such that:

1. each line has $n$ points;
2. each point lies on $n + 1$ lines;
3. there are $n^2$ points;
4. there are $n^2 + n$ lines.
:::

::: proof
We call two lines parallel also when they are equal. In an affine plane this relation is transitive. Let $k \parallel m$ and $m \parallel l$, and let $k$ and $l$ meet at a point $P$. If $P$ is on $m$, then $k = m = l$. Otherwise $k$ and $l$ are parallels to $m$ through $P$, so $k = l$.

(1) First let $\ell$ and $m$ meet at a point $O$. Choose $A$ on $\ell$ and $B$ on $m$, both different from $O$, and let $k$ be the line $AB$. For a point $X$ of $\ell$, let $X'$ be the point where the parallel to $k$ through $X$ meets $m$. This parallel does meet $m$, because a line parallel to both $k$ and $m$ would make $k \parallel m$ by transitivity, but $k$ meets $m$ at $B$ only. The map $X \mapsto X'$ is a bijection from $\ell$ to $m$, since the same rule from $m$ to $\ell$ is its inverse. So $\ell$ and $m$ have the same number of points. If $\ell \parallel m$, a line $t$ through a point of $\ell$ and a point of $m$ meets both, and $\ell$ and $m$ each have as many points as $t$.

(2) Let $P$ be a point, and $\ell$ a line not through $P$, which exists by I3. Each of the $n$ points $Q$ of $\ell$ gives the line $PQ$, and these lines are distinct. Each other line through $P$ misses $\ell$, so it is the one parallel. That makes $n + 1$ lines.

(3) This is @exr:hax-n-squared.

(4) Count the pairs of a point and a line through it. Each of the $n^2$ points lies on $n + 1$ lines, and each line has $n$ points, so the number $L$ of lines satisfies $L n = n^2 (n + 1)$.
:::

So the four-point model has the order $2$, and the plane over a field with $q$ elements has the order $q$. Every finite field has a prime power of elements, and there is a field for each prime power, so each prime power is the order of an affine plane. No affine plane of order $6$ or $10$ exists, and no one knows whether a plane exists whose order is not a prime power.

## Checking the axioms by program

A finite incidence structure is a list of lines, each a list of points. The program examples/G2/incidence checks the axioms in this form. It numbers the points $0, 1, \dots, N - 1$.

::: algorithm alg:hax-check-axioms (Check the incidence axioms)
1. for each pair of points $p < q$, count the lines that hold both; if the count is not $1$, report I1
2. for each line, if it has fewer than two points, report I2; if it holds every point, report I3
3. if there is no line, report I3
:::

Step 2 tests I3 in a form that suits a program: there is a line, and no line holds every point. With I1 and I2 this is equivalent to I3.

```go file=examples/G2/incidence/incidence.go region=check-axioms
// CheckAxioms returns nil when the structure satisfies the three incidence
// axioms: two points lie on exactly one line, a line has two points, and
// three points lie on no line. Otherwise it returns the first failure.
func (s Structure) CheckAxioms() error {
    on := s.on()
    for p := 0; p < s.N; p++ {
        for q := p + 1; q < s.N; q++ {
            k := 0
            for i := range s.Lines {
                if on[i][p] && on[i][q] {
                    k++
                }
            }
            if k != 1 {
                return fmt.Errorf("I1: points %d and %d lie on %d lines", p, q, k)
            }
        }
    }
    for i, l := range s.Lines {
        if len(l) < 2 {
            return fmt.Errorf("I2: line %d has %d points", i, len(l))
        }
        if len(l) == s.N {
            return fmt.Errorf("I3: line %d holds every point", i)
        }
    }
    if len(s.Lines) == 0 {
        return fmt.Errorf("I3: there is no line")
    }
    return nil
}
```

The same package counts, for a line $\ell$ and a point $P$ off it, the lines through $P$ that miss $\ell$. Its test file checks that the three-point model and the Fano plane have no parallels, and that the four-point model has one. It also checks that the planes over the fields with $2$, $3$, $4$, $5$ and $7$ elements are affine planes with the counts of @prop:hax-finite-affine-counts.

::: algorithm alg:hax-affine-plane (Build the plane over a field)
1. number the point $(x, y)$ as $xq + y$
2. for each slope $m$ and each $b$, add the line of the points $(x, mx + b)$
3. for each $c$, add the line of the points $(c, y)$
:::

```go file=examples/G2/incidence/incidence.go region=affine-plane
// AffinePlane returns the affine plane over the field f. The point (x, y)
// has the number x*q + y. The lines are y = m x + b for all m and b, and
// x = c for all c, so there are q*q + q of them.
func AffinePlane(f Field) Structure {
    q := f.Q
    s := Structure{N: q * q}
    for m := 0; m < q; m++ {
        for b := 0; b < q; b++ {
            var l []int
            for x := 0; x < q; x++ {
                y := f.Add[f.Mul[m][x]][b]
                l = append(l, x*q+y)
            }
            s.Lines = append(s.Lines, l)
        }
    }
    for c := 0; c < q; c++ {
        var l []int
        for y := 0; y < q; y++ {
            l = append(l, c*q+y)
        }
        s.Lines = append(s.Lines, l)
    }
    return s
}
```

The field is given by its tables of addition and multiplication. For the field with four elements, the program writes $a$ as $2$ and $a + 1$ as $3$. The addition is then the exclusive or of the two bits, since $1 + 1 = 0$ and $a + a = 0$.

::: check chk:hax-finite-models
1. How many points and how many lines does an affine plane of order $5$ have? How many lines pass through each point?
2. In the plane over $\mathbb{F}_5$, find the line through $(1, 2)$ that is parallel to $y = 3x + 1$.
3. In the field with four elements, compute $a \cdot a$, $(a + 1)(a + 1)$ and the inverse of $a$.
:::
