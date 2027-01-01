---
title: Six kinds of equation
---

Al-Khwarizmi works with three kinds of number: roots, squares and simple numbers [@rosen1831, p. 5]. A problem of his book states that some of these, taken together, equal some others. His first task is to bring every such problem into one of a small list of forms. The two operations of his title do this work.

## Restoration and opposition

Rosen explains the two Arabic words in his notes. The verb behind *jebr*, in his spelling, "properly signifies to restore something broken, especially to cure a fractured bone" [@rosen1831, pp. 177-178]. In algebra it means "to transpose negative quantities to the opposite side by changing their signs" [@rosen1831, p. 178]. His example turns $x^2 - 6 = 23$ into $x^2 = 29$. For *mokābalah* Rosen translates a later Arabic writer, Abu Abdallah al-Hosain ben Ahmed. The word means "the removal of equal magnitudes on both sides (of the equation)" [@rosen1831, p. 183].

::: definition def:arab-jabr (al-jabr and al-muqabala) {lean="none: the names of two steps of a calculation, not a mathematical object"}
Let an equation have on each side a sum of terms, and let some terms be subtracted. **Al-jabr and al-muqabala** are the two steps that put it in a standard form. *Al-jabr* (restoration) adds each subtracted term to both sides, so that no term is subtracted. *Al-muqabala* (opposition) takes away from both sides the same amount of a power that stands on both sides, so that each power stands on one side only.
:::

For example, start from $2x^2 + 5 - 3x = x^2 + 3 + x$. Al-jabr adds $3x$ to both sides, which gives $2x^2 + 5 = x^2 + 4x + 3$. Al-muqabala takes away $x^2$ and $3$ from both sides, which gives $x^2 + 2 = 4x$. The rules below take one square, so a last step divides both sides by the number of squares. The book says, "Whenever you meet with a multiple or sub-multiple of a square, reduce it to one entire square" [@rosen1831, p. 13]. Here the number of squares is already 1.

## The six kinds

After the two steps, each of the three kinds of number stands on one side or is absent. Al-Khwarizmi lists the forms that result [@rosen1831, pp. 5-8]. Three are simple: squares equal roots, squares equal numbers, and roots equal numbers. Three are compound: squares and roots equal numbers, squares and numbers equal roots, and roots and numbers equal squares. He has no form with zero on one side. In such a form all the terms are positive, so their sum is never zero.

The count six follows from a general rule. Section 6.5 uses the same rule for cubics.

::: proposition prop:arab-count (The number of kinds) {lean="none: a count of pairs of sets, which the text proves in four lines by inclusion and exclusion"}
Let $n \ge 1$. The number of unordered pairs $\{L, R\}$ of disjoint nonempty subsets of a set with $n$ elements is
$$ \frac{3^n - 2 \cdot 2^n + 1}{2} . $$ {#eq:arab-count}
For $n = 3$ it is $6$, and for $n = 4$ it is $25$.
:::

::: proof
Each element goes into $L$, into $R$ or into neither. This gives $3^n$ ordered pairs $(L, R)$ of disjoint subsets. Of these, $2^n$ have $L$ empty and $2^n$ have $R$ empty, and one pair has both empty. So $3^n - 2 \cdot 2^n + 1$ ordered pairs have both sets nonempty. The exchange $(L, R) \mapsto (R, L)$ sorts them into pairs of two. No ordered pair is its own exchange, since $L = R$ with $L \cap R$ empty forces $L$ to be empty. So the number of unordered pairs is half the number of ordered pairs. For $n = 3$ this is $(27 - 16 + 1)/2 = 6$, and for $n = 4$ it is $(81 - 32 + 1)/2 = 25$.
:::

The terms $x^2$, $x$ and $1$ form a set of three elements, so there are six kinds. With the number of squares made 1 and $b, c > 0$, they are
$$ x^2 = bx, \quad x^2 = c, \quad x = c, \quad x^2 + bx = c, \quad x^2 + c = bx, \quad x^2 = bx + c . $$
Each simple kind has one positive root: $b$, $\sqrt c$ and $c$ in turn.

## The rules for the compound kinds

The first compound kind is the problem of Section 6.1. Its one positive root is @eq:arab-first-rule, as @prop:meso-cut-and-paste proves. The second kind is the first with two answers. Al-Khwarizmi's example reads [@rosen1831, p. 11]:

> a square and twenty-one in numbers are equal to ten roots of the same square

In our notation this is $x^2 + 21 = 10x$. Halve the roots, which gives 5, and square the half, which gives 25. Take away 21, which leaves 4, whose root is 2. Subtract 2 from 5, and the root of the square is 3. Then the book goes on: "Or you may add the root to the moiety of the roots; the sum is seven" [@rosen1831, p. 11]. Both $9 + 21 = 30$ and $49 + 21 = 70$ check. The book also tells the reader to "try its solution by addition, and if that do not serve, then subtraction certainly will" [@rosen1831, p. 11]. If the square of the half is less than the number, "the instance is impossible". If the two are equal, the root is the half of the roots [@rosen1831, p. 12].

The third kind has one answer. The example is that "three roots and four of simple numbers are equal to a square" [@rosen1831, p. 12]. Halve the roots, which gives $1\frac12$, and square it, which gives $2\frac14$. Add 4, which gives $6\frac14$, whose root is $2\frac12$. Add the half, and the root is 4 [@rosen1831, pp. 12-13]. The check is $12 + 4 = 16$.

In modern terms the rules are the following proposition. It counts only positive roots, as the book does.

::: proposition prop:arab-rules (The rules of the second and third kinds) {lean="none: two cases of the quadratic formula for positive numbers, which the text proves by completing the square"}
Let $b, c > 0$.

1. If $(b/2)^2 > c$, then $x^2 + c = bx$ has the two positive roots $b/2 - \sqrt{(b/2)^2 - c}$ and $b/2 + \sqrt{(b/2)^2 - c}$. If $(b/2)^2 = c$, it has the one root $b/2$. If $(b/2)^2 < c$, it has no real root.
2. The equation $x^2 = bx + c$ has the one positive root $b/2 + \sqrt{(b/2)^2 + c}$.
:::

::: proof
By [[completing-the-square|completing the square]] (@thm:cs-complete),
$$ x^2 - bx + c = \left(x - \frac b2\right)^2 - \left(\frac{b^2}{4} - c\right) . $$
So the roots of the second kind are the $x$ with $(x - b/2)^2 = (b/2)^2 - c$. This gives the three cases of part 1, as in @thm:qf-discriminant. In the first case, $\sqrt{(b/2)^2 - c} < b/2$ since $c > 0$, so both roots are positive.

In the same way $x^2 - bx - c = (x - b/2)^2 - ((b/2)^2 + c)$. So the roots of the third kind are $b/2 \pm \sqrt{(b/2)^2 + c}$. Since $\sqrt{(b/2)^2 + c} > b/2$, the root with the plus sign is positive and the other is negative.
:::

The three cases of part 1 are al-Khwarizmi's three cases. The number $(b/2)^2 - c$ is a quarter of the [[discriminant|discriminant]] $b^2 - 4c$. In the equal case the two roots meet in a [[double-root|double root]].

The program in examples/F12/arabic states the rule of the second kind as the book does. For $b = 10$ and $c = 21$ it returns 3 and 7.

```go file=examples/F12/arabic/arabic.go region=rules
h := b / 2   // halve the roots
d := h*h - c // square the half and take away the number
switch {
case d < 0:
    return nil // the problem is impossible
case d == 0:
    return []float64{h} // the root is the half
}
r := math.Sqrt(d)
return []float64{h - r, h + r} // subtract the root, or add it
```

The book proves the three rules with figures. Section 6.4 gives these proofs.

::: check chk:arab-six-cases

1. Use al-jabr and al-muqabala on $3x^2 + 4 - x = 2x^2 + 7x - 8$. Which kind results, and what are its positive roots?
2. For which $c > 0$ does $x^2 + c = 8x$ have two positive roots? What happens for $c = 16$?
3. A problem has $x^2$, $x$, $1$ and also $x^3$. How many kinds does @eq:arab-count give now?
:::
