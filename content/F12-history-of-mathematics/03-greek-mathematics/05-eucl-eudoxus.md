---
title: Eudoxus and the definition of equal ratios
---

A proof about ratios of lines that counts units in each line fails when the lines are incommensurable. Book V of the Elements gives a theory of ratios that never needs a common measure. A scholium that Heath reports says that "some say" this book is "the discovery of Eudoxus" [@heath1908, vol. II, p. 112]. The scholium is one of the sources that tie Book V to Eudoxus of Cnidus, a mathematician of the fourth century BCE.

## Definitions 4 and 5

Definition 4 says which magnitudes can have a ratio at all [@heath1908, vol. II, p. 114]:

> Magnitudes are said to have a ratio to one another which are capable, when multiplied, of exceeding one another.

So a line has no ratio to an area, and two lines $a$ and $b$ have a ratio because some multiple of each exceeds the other. This is the axiom of Archimedes of G2 (@def:hax-archimedes), here as a condition for a ratio. Definition 5 then says when two ratios are the same (p. 114):

> Magnitudes are said to be in the same ratio, the first to the second and the third to the fourth, when, if any equimultiples whatever be taken of the first and third, and any equimultiples whatever of the second and fourth, the former equimultiples alike exceed, are alike equal to, or alike fall short of, the latter equimultiples respectively taken in corresponding order.

In modern words, let $a, b$ be magnitudes of one kind and $c, d$ magnitudes of one kind, perhaps of another kind. Then $a : b$ is the **same ratio** as $c : d$ if, for all whole numbers $m, n \ge 1$,
$$ na > mb \iff nc > md, \qquad na = mb \iff nc = md, \qquad na < mb \iff nc < md. $$ {#eq:eucl-def5}
We then write $a : b = c : d$, and we also say that the ratios are *equal ratios*. The definition compares each multiple $na$ with every multiple $mb$, and asks that $nc$ and $md$ stand in the same order. It never divides one magnitude by another and never asks for a common measure.

@fig:eucl-eudoxus shows one test. Let $a$ and $b$ be the side and the diagonal of a square, and $c$ and $d$ those of a larger square. With $n = 5$, the multiple $5a$ lies between $3b$ and $4b$, since $3\sqrt 2 < 5 < 4\sqrt 2$. The multiple $5c$ lies between $3d$ and $4d$ for the same reason. So the tests with $n = 5$ and $m = 3$ or $m = 4$ agree. Definition 5 asks this for all $m$ and $n$, and @exr:eucl-ratio-tests works through two more cases.

::: figure fig:eucl-eudoxus {fig=f12-eucl-eudoxus width=0.9}
Definition 5 for the side $a$ and the diagonal $b$ of one square, and the side $c$ and the diagonal $d$ of a larger square. On each line the ticks mark the multiples of the diagonal, and the dot marks five times the side. Both dots lie between the third and the fourth multiple.
:::

## The definition and the cut

The test "$mb < na$" says that the fraction $m/n$ lies below the ratio of $a$ to $b$. So a ratio decides which fractions lie below it, and Definition 5 says that two ratios are equal when they decide the same way. This is the idea of a Dedekind cut.

We use only these facts about magnitudes of one kind. Any two are comparable, so that exactly one of $x < y$, $x = y$, $x > y$ holds. Sums and multiples behave as in arithmetic, for example $m(nx) = (mn)x$ and $k(x + y) = kx + ky$. Also $x < y$ holds if and only if $nx < ny$, and then $x + z < y + z$. If $x < y$, then $y = x + z$ for some magnitude $z$. And the axiom of Archimedes holds. For such magnitudes $a, b$ put
$$ L(a, b) = \{ m/n : m, n \ge 1 \text{ and } mb < na \}. $$ {#eq:eucl-lower}
If $m/n = m'/n'$, then $mn' = m'n$, and $mb < na$ holds if and only if $n'mb < n'na$, that is, $n(m'b) < n(n'a)$, that is, $m'b < n'a$. So the test depends only on the fraction, and $L(a, b)$ is a well defined set of positive rational numbers.

::: theorem thm:eucl-eudoxus-cuts (Definition 5 and the cut) {lean="none: Euclid's magnitudes are no Mathlib structure, and over the reals the statement is a tautology"}
Let $a, b$ be magnitudes of one kind and $c, d$ magnitudes of one kind, with the facts above. Then $a : b = c : d$ in the sense of Definition 5 if and only if $L(a, b) = L(c, d)$.
:::

::: proof
If $a : b = c : d$, then the first condition of @eq:eucl-def5 says that $mb < na$ if and only if $md < nc$, so $L(a, b) = L(c, d)$.

Suppose now that $L(a, b) = L(c, d)$. Then $mb < na$ if and only if $md < nc$, for all $m, n$. We show next that $na = mb$ implies $nc = md$. Let $na = mb$. If $nc > md$, then $m/n$ lies in $L(c, d) = L(a, b)$, so $mb < na$, which is false. If $nc < md$, write $md = nc + e$. By the axiom of Archimedes there is $k$ with $ke > c$. Then
$$ (km)d = (kn)c + ke > (kn + 1)c, \qquad (km)b = (kn)a < (kn + 1)a. $$
So the fraction $km/(kn + 1)$ lies in $L(a, b)$ but not in $L(c, d)$, which is false. So $nc = md$. The same argument with the two pairs exchanged shows that $nc = md$ implies $na = mb$. Now $na > mb$ holds exactly when neither $na < mb$ nor $na = mb$ holds, and the same is true for $c$ and $d$. So all three conditions of @eq:eucl-def5 hold.
:::

For positive real numbers, $mb < na$ says $m/n < a/b$. So $L(a, b)$, together with the rationals $q \le 0$, is the cut of the real number $a/b$ in the sense of @def:reals-dedekind-cut in N1. Dedekind himself pointed to Euclid. In the preface of his essay of 1888 he describes the definition of an irrational number by the rationals below it and above it. In Beman's translation, he says that for a ratio of two quantities this way of defining is "already set forth in the clearest possible way" by Euclid. He means "the celebrated definition which Euclid gives of the equality of two ratios (Elements, V., 5)" [@dedekind1888, preface]. He names Euclid, not Eudoxus.

## What the restatement loses

The theorem is true, but it puts a modern frame around Euclid. Three differences matter.

1. For Euclid a ratio is a relation between two magnitudes, not a number. Book V defines when two ratios are the same and when one is greater. It does not add ratios as numbers, and it does not multiply them as numbers.
2. The cut is a set of fractions, and the reals of N1 are built from such sets. Euclid builds nothing from ratios. He compares them, one pair of multiples at a time.
3. In Definition 5 the first pair and the second pair may be of different kinds, for example two lines and two areas. The modern reader turns both ratios into one real number and loses the distinction.

So Book V is not a construction of the real numbers. It gives a test of equality that agrees, on each pair of ratios, with equality of the real numbers that we attach to them.

::: check chk:eucl-eudoxus

1. Use @eq:eucl-def5 with $n = 1$ and $m = 1$ to show that $a : b = c : d$ and $a > b$ imply $c > d$.
2. For the diagonal $a$ and the side $b$ of a square, is $7/5$ in $L(a, b)$? Is $3/2$?
3. Why is the fraction $km/(kn + 1)$ in the proof a fraction of the right form?
:::
