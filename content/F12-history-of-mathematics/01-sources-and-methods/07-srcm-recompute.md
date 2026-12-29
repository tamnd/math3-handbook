---
title: Numbers as evidence
---

A mathematical source has one advantage over most other sources: you can check it. Each number of a table was made by some rule. If you find the rule, you can make the number again and compare. Where the two differ, the source has an error. The kind of error tells you something about how the source was made.

We sort the errors of a source into three kinds.

1. An *error of copying* puts a right number in a wrong form when the scribe moves it from one place to another. Two places run together, a place drops out, or one sign is read as a similar sign.
2. An *error of computation* is a wrong result of one operation, as a sum in place of two separate places.
3. An *error of method* puts in a number that the method makes at another step. Examples are a square where its side belongs, or a number not halved where the method halves.

The third kind is the most useful. It shows which numbers the writer had in hand, and so it is evidence for the method.

## The rule of Plimpton 322

Robson builds each row from a number $x$ and its reciprocal $1/x$ [@robson2001, p. 186]. Put
$$ \frac{b}{l} = \frac{1}{2}\left(x - \frac{1}{x}\right), \qquad \frac{d}{l} = \frac{1}{2}\left(x + \frac{1}{x}\right). $$
Then $(d/l)^2 - (b/l)^2 = x \cdot (1/x) = 1$, by the difference of squares. So $b/l$, $1$ and $d/l$ are the short side, the long side and the diagonal of a right triangle. Column I is $(d/l)^2$, and columns II and III are $b$ and $d$, multiplied by a number that clears the fractions (p. 185).

::: example ex:srcm-row-eleven (Row 11 from its number)
Take $x = 2$, so $1/x = 0;30$. Then $b/l = (2 - 0;30)/2 = 0;45$ and $d/l = (2 + 0;30)/2 = 1;15$. The square $(1;15)^2 = 1;33\,45$ gives column I, and the tablet shows $33\,45$ after the lost first place. Multiply by 60 to clear the fractions: $b = 45$ and $d = 1\,15$, as in columns II and III. The long side is $l = 60$.
:::

## The program

The program `examples/F12/sources/plimpton.go` does this for all fifteen rows, with exact fractions. For each row it takes the number $x$ of Robson's table and writes $x = p/q$ in lowest terms. It forms the triple $(p^2 - q^2, p^2 + q^2, 2pq)$ and divides it by its greatest common divisor, which gives the smallest whole numbers in the ratio $b : d : l$. Then it compares the tablet with the recomputation. A row is right in columns II and III when both are the same multiple of the triple. When the two multiples differ, it trusts the column whose multiple is regular, that is, has no prime factor other than 2, 3 and 5.

```go file=examples/F12/sources/plimpton.go region=recompute
x := ParseSexagesimal(r.X)
b, d, l := Triple(x)
s := new(big.Rat).SetFrac(d, l)
s.Mul(s, s)
col1 := Places(FractionPlaces(s, 20))
if col1 != r.I {
    out = append(out, Disagreement{r.N, "I", r.I, col1})
}
kb := new(big.Rat).Quo(ParseSexagesimal(r.II), new(big.Rat).SetInt(b))
kd := new(big.Rat).Quo(ParseSexagesimal(r.III), new(big.Rat).SetInt(d))
if kb.Cmp(kd) != 0 {
    switch {
    case Regular(kb) && !Regular(kd):
        out = append(out, Disagreement{r.N, "III", r.III, sexInt(kb, d)})
    case Regular(kd) && !Regular(kb):
        out = append(out, Disagreement{r.N, "II", r.II, sexInt(kd, b)})
    default:
        out = append(out, Disagreement{r.N, "II or III",
            r.II + ", " + r.III, sexInt(kd, b) + ", " + sexInt(kb, d)})
    }
}
```

Run on the tablet as the scribe wrote it, the program prints seven disagreements, and no others. They are the seven errors of Robson's Table 2 [@robson2001, p. 175]. The table gives them with Robson's comment, in our words, and with the kind in our sorting.

| Row | Column | Tablet | Recomputed | Robson's comment | Kind |
| --- | --- | --- | --- | --- | --- |
| 2 | I | 56 56 58 14 56 15 | 56 56 58 14 50 06 15 | the places 50 and 06 run together | copying |
| 8 | I | 41 33 59 03 45 | 41 33 45 14 03 45 | the places 45 and 14 added, $45 + 14 = 59$ | computation |
| 13 | I | 27 03 45 | 27 00 03 45 | the empty place not marked by a space | copying |
| 9 | II | 9 01 | 8 01 | 9 and 8 look alike in cuneiform | copying |
| 13 | II | 7 12 01 | 2 41 | the square of the right value | method |
| 15 | II or III | 56, 53 | 28, 1 46 | twice or half the right value | method |
| 2 | III | 3 12 01 | 1 20 25 | no clear relation to the right value | unexplained |

@exr:srcm-row-nine checks row 9 by hand, and @exr:srcm-recompute asks you to run the program.

## What the errors tell

Each error is a small fact about the making of the tablet. In row 13 the tablet has $7\,12\,01$ where the triple needs $2\,41$. Now $2\,41 = 161$ and $161^2 = 25921 = 7 \cdot 3600 + 12 \cdot 60 + 1$. So the scribe wrote a square in place of its side, and the squares were in his hands while he worked. In row 15 one column is twice or half its right value, and halving is a step of the rule above.

Robson sets aside four simple mistakes, which probably arose when the scribe copied rough work onto the clean tablet [@robson2001, p. 178]. A reading of the tablet must then explain how the three other errors arose (p. 178). The error in row 2 of column III has no simple relation to the right value. Robson reports that some earlier writers make it the crux of their argument (pp. 178-179). @sec:meso-plimpton-readings takes up that argument.

::: check chk:srcm-recompute

1. Check that $(1;15)^2 = 1;33\,45$ by writing both numbers as fractions.
2. Which kind of error is row 9 of column II, and why can recomputation not tell you the kind without more evidence?
3. In row 15, show that $28^2 + 45^2 = 53^2$, while $56^2 + 45^2 \ne 53^2$.
:::
