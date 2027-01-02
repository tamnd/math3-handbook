---
title: Khayyam's twenty-five kinds
---

Omar Khayyam's algebra adds a fourth degree to al-Khwarizmi's three. In Woepcke's translation the first three degrees are "le nombre, la chose et le carré", and the cube is the fourth [@woepcke1851, p. 9]. The thing (*la chose*) is the unknown root. With four degrees there are more kinds of equation, and most of the new ones need more than Euclid.

## The list

Khayyam sorts the equations into simple and compound ones, and the compound ones into trinomials and quadrinomials [@woepcke1851, pp. 9-12]. There are six simple kinds, twelve trinomials and seven quadrinomials. He closes the list with the words "toutes ces vingt-cinq espèces", all these twenty-five kinds [@woepcke1851, p. 12].

We write the number as $c$, the roots as $bx$ and the squares as $ax^2$, with $a, b, c > 0$. Woepcke's notes use other letters, but this choice keeps $c$ the number, as in Section 6.3. @fig:arab-types lists the twenty-five kinds in these letters.

::: figure fig:arab-types {fig=f12-arab-types width=0.85}
Khayyam's twenty-five kinds of equation, in three columns by the number of terms. The six kinds without a cube are those of al-Khwarizmi, and the nineteen kinds with a cube are in a second color. After [@woepcke1851, pp. 9-12].
:::

The count twenty-five is @prop:arab-count for $n = 4$. The four terms $c$, $bx$, $ax^2$ and $x^3$ form a set of four elements, and a kind is an unordered pair of disjoint nonempty sets of terms. So there are $(81 - 32 + 1)/2 = 25$ kinds. A pair with $k$ terms in all can be chosen in $\binom 4k (2^{k-1} - 1)$ ways. This gives 6, 12 and 7 for $k = 2$, 3 and 4, which is Khayyam's split.

The program in examples/F12/arabic lists the kinds as the proof of @prop:arab-count counts them. Each term goes to the left side, to the right side or nowhere, and the highest term goes to the left.

```go file=examples/F12/arabic/arabic.go region=types
var left, right []Term
c := code
for i := 0; i < n; i++ { // term i goes left (1), right (2) or nowhere (0)
    switch c % 3 {
    case 1:
        left = append(left, Term(i))
    case 2:
        right = append(right, Term(i))
    }
    c /= 3
}
if len(left) == 0 || len(right) == 0 || len(left)+len(right) != k {
    continue
}
if right[len(right)-1] > left[len(left)-1] {
    continue // the same pair with the sides exchanged
}
out = append(out, Type{left, right})
```

For degree 2 it returns the six kinds of Section 6.3, and for degree 3 the twenty-five kinds.

## Which kinds are new

Nineteen of the twenty-five kinds contain a cube. Five of them reduce to lower kinds. The kind $x^3 = ax^2$ gives $x = a$, and $x^3 = bx$ gives $x^2 = b$. The three trinomials $x^3 + ax^2 = bx$, $x^3 + bx = ax^2$ and $x^3 = ax^2 + bx$ become kinds of al-Khwarizmi after division by $x$. Khayyam reports that the algebraists call these three proportional to the first three, but that they did not prove it for magnitudes [@woepcke1851, p. 11].

Fourteen kinds remain: $x^3 = c$, six trinomials and seven quadrinomials. For the six trinomials Khayyam writes [@woepcke1851, p. 11]:

> De ces six espèces rien n'a paru dans les traités d'algèbre, excepté la discussion isolée d'une d'entre elles.

That is, nothing on these six kinds has appeared in the treatises of algebra, except the isolated discussion of one of them. Two sentences later he names his tool: "La démonstration de ces six espèces n'est possible qu'au moyen des propriétés des sections coniques" [@woepcke1851, p. 11]. Of the seven quadrinomials he says that he has solved none "que géométriquement", except geometrically [@woepcke1851, p. 12].

Even $x^3 = c$ needs a conic. Khayyam reduces it to two mean proportionals between the unit and $c$ [@woepcke1851, p. 32]. His construction of the two mean proportionals is the second of the two constructions attributed to Menaechmus, as Woepcke notes [@woepcke1851, p. 29]. This is the meeting of two parabolas in @prop:eucl-menaechmus.

## Numbers and lines

Khayyam asks for two kinds of solution. Euclid gives the geometric one for the first three degrees, and Khayyam adds a numerical one. For the cubic kinds he cannot do this, and he says so. His sentence begins "Lorsque l'objet du problème est un nombre absolu", and goes on [@woepcke1851, p. 9]:

> ni moi, ni aucun des savants qui se sont occupés d'algèbre, n'avons réussi à trouver la démonstration de ces équations (et peut-être un autre qui nous succédera comblera-t-il cette lacune), que lorsqu'elles renferment seulement les trois premiers degrés

That is, when the object is an absolute number, no one has found the proof, except for the first three degrees. Perhaps a successor will fill this gap. Woepcke's note explains "nombre absolu": the task is to satisfy the equation "par un nombre entier", by a whole number [@woepcke1851, p. 9]. So the gap is a rule that gives a whole number root of a cubic, as al-Khwarizmi's rules give the roots of the second degree. Chapter 7 follows the Italian algebraists who found rules for the cubic with roots of numbers.

In the geometric solution every term is a magnitude of the third dimension. Khayyam's "nombre solide" is a solid whose base is the unit square and whose height is the given number [@woepcke1851, p. 33]. So the number $b$ of roots becomes a square $p^2$ on a line $p$, and the term $bx$ becomes the solid $p^2 x$. The number $c$ becomes a solid $p^2 q$ with the same base, so $q = c/b$. Section 6.6 uses exactly these two lines $p = \sqrt b$ and $q = c/b$.

::: check chk:arab-khayyam-types

1. Use @prop:arab-count to count the kinds of equation with the terms $1$, $x$, $x^2$, $x^3$ and $x^4$.
2. Which of Khayyam's kinds becomes $x^2 + c = bx$ after division by $x$? Write it with $a$ and $b$.
3. For $x^3 + 6x = 20$, find the lines $p$ and $q$ of the solid numbers.
:::
