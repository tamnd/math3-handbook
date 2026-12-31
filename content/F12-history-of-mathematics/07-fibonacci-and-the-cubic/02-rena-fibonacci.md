---
title: Fibonacci and the Flos
---

Fibonacci's book on reckoning begins in Boncompagni's edition with the words "Incipit liber Abaci Compositus a leonardo filio Bonacij Pisano In Anno. Mº ccº ij.º" [@boncompagni1857, p. 1]. In English: here begins the book of the abacus, made by Leonardo, son of Bonaccio, of Pisa, in the year 1202. The same lines send the book to "magister Michael Scotte", Master Michael Scot. Chapter 6 gave the two years 1202 and 1228 of the book through Karpinski (@sec:arab-latin).

## The rabbits

The best known problem of the Liber abaci has the heading "Quot paria coniculorum in uno anno ex uno pario germinentur", how many pairs of rabbits one pair brings forth in one year [@boncompagni1857, p. 283]. A man puts one pair in a place with a wall on all sides. In the words of the print, "cum natura eorum sit per singulum mensem aliud par germinare; et in secundo mense ab eorum natiuitate germinant": it is their nature to bring forth another pair each month, and they bring forth in the second month after their birth.

Fibonacci counts month by month. The first pair bears at once, so there are 2 pairs after the first month. After the second month there are 3, since only the first pair bears. After the third month there are 5. He ends: "in ultimo mense, erunt paria 377", in the last month there will be 377 pairs [@boncompagni1857, p. 284]. A table in the margin lists the counts, and the text adds each count to the one after it. The twelve counts are
$$ 2, \; 3, \; 5, \; 8, \; 13, \; 21, \; 34, \; 55, \; 89, \; 144, \; 233, \; 377 . $$
Each count is the sum of the two before it. The pairs at the end of a month are the pairs of the month before, together with one new pair for each pair that was alive two months before. The function Rabbits in examples/F12/cubic gives the same twelve numbers.

## The Flos and its cubic

The Flos is a shorter work. Its first line in Boncompagni's second volume is "Incipit flos Leonardi bigolli pisani super solutionibus quarumdam questionum ad numerum et ad geometriam" [@boncompagni1862, p. 227]: the flower of Leonardo Bigollo of Pisa, on the solutions of some questions of number and geometry. He writes to "gloriosissime princeps Frederice", most glorious prince Frederick. Master John of Palermo, "phylosophus uester", the prince's philosopher, had discussed many questions of numbers with him at Pisa. One question asked "vt inueniretur quidam cubus numerus, qui cum suis duobus quadratis et decem radicibus in unum collectis essent uiginti" [@boncompagni1862, p. 228]: find a cube that, with two of its squares and ten of its roots, makes twenty. In modern terms,
$$ x^3 + 2x^2 + 10x = 20 . $$ {#eq:rena-flos}
The Flos does not give a date on the pages that we opened.

Fibonacci then compares the root with the irrational lines of Euclid's Book X (@sec:eucl-incommensurable). He goes through them and finds "nullum ipsorum congruere posse uni ex .x. radicibus supradictis", that none of them can be the root [@boncompagni1862, p. 228]. Later he sums up: "linea ab., ut demonstratum est, non est aliqua ex quindecim lineis, de quibus fit mentio in .xº euclidis" [@boncompagni1862, p. 234]. The line $ab$, as he has shown, is none of the fifteen lines of which Book X speaks.

In modern terms each line of Book X is made from a rational line with ruler and compass, since Euclid makes it as the side of a square of a given area. So the modern form of the claim is that the root is not constructible. We prove this from @thm:rcc-wantzel, which says that a constructible number has a degree over $\mathbb{Q}$ that is a power of 2.

::: proposition prop:rena-flos (Fibonacci's claim in modern form) {lean="none: a statement about one cubic, proved here from the rational root theorem and the degree of a constructible number"}
Let $f(x) = x^3 + 2x^2 + 10x - 20$. Then:

1. $f$ has exactly one real root $\alpha$, and $1 < \alpha < 2$;
2. $f$ has no rational root, and $f$ is irreducible over $\mathbb{Q}$;
3. $[\mathbb{Q}(\alpha) : \mathbb{Q}] = 3$, so $\alpha$ is not a constructible number, and $\alpha$ lies in no field $K_n$ of a tower $\mathbb{Q} = K_0 \subset K_1 \subset \dots \subset K_n$ with $[K_{i} : K_{i-1}] = 2$ for each $i$.
:::

::: proof
The plan is to show that $f$ increases, then to test the rational candidates, and last to compare degrees.

For part 1, the derivative is $f^{\prime}(x) = 3x^2 + 4x + 10$. Its discriminant is $16 - 120 < 0$, and its leading coefficient is positive, so $f^{\prime}(x) > 0$ for all real $x$. So $f$ is strictly increasing and has at most one real root. Now $f(1) = -7 < 0$ and $f(2) = 16 > 0$. By the intermediate value theorem (@thm:intermediate-value) $f$ has a root $\alpha$ with $1 < \alpha < 2$.

For part 2, let $r$ be a rational root. By @thm:rrt-rational-root, $r$ is an integer that divides 20. The only real root lies strictly between 1 and 2, and no integer does. So $f$ has no rational root. If $f$ were a product of two polynomials of positive degree with rational coefficients, one of them would have degree 1, and $f$ would have a rational root. So $f$ is irreducible over $\mathbb{Q}$.

For part 3, $f$ is monic, irreducible and has $\alpha$ as a root, so it is the minimal polynomial of $\alpha$, and $[\mathbb{Q}(\alpha) : \mathbb{Q}] = 3$. By @thm:rcc-wantzel the degree of a constructible number is a power of 2, and 3 is not one. So $\alpha$ is not constructible. If $\alpha$ were in $K_n$, then $\mathbb{Q}(\alpha) \subset K_n$, and the tower law would give that $3$ divides $[K_n : \mathbb{Q}] = 2^n$. This is false.
:::

By @thm:rcc-tower the towers of part 3 are the same as the constructible numbers. So part 3 says the same thing twice, once for ruler and compass and once for square roots.

*What the restatement loses.* Fibonacci compares the root with fifteen named kinds of line, one by one, as a geometer of Book X would. He does not speak of fields, of degrees or of all constructions. The modern form proves more than he claims. It also rests on the reading that every line of Book X is constructible, which is a statement about Euclid and not a theorem with a fixed meaning.

## Fibonacci's root

Since no exact line of Euclid fits, Fibonacci turns to an approximation: "studui solutionem eius ad propinquitatem reducere", I worked to bring its solution near [@boncompagni1862, p. 234]. He finds the root "esse unum et minuta .xxii. et secunda .vii. et tertia .xlii. et quarta .xxxiii. et quinta .iiii. et sexta .xl.". This is one, 22 minutes, 7 seconds, 42 thirds, 33 fourths, 4 fifths and 40 sixths. In the notation of Chapter 2 (@def:meso-sexagesimal) it is
$$ 1;22,7,42,33,4,40 = 1 + \frac{22}{60} + \frac{7}{60^2} + \frac{42}{60^3} + \frac{33}{60^4} + \frac{4}{60^5} + \frac{40}{60^6} . $$ {#eq:rena-fib-root}
The page does not say how he found these places, and we do not guess.

We can check the root with the tools of @sec:rena-cardano. The shift $x = y - \frac23$ removes the term in $x^2$ (@prop:rrt-depress). The program does it with exact fractions.

```go file=examples/F12/cubic/cubic.go region=depress
s := new(big.Rat).Quo(a, big.NewRat(3, 1)) // s = a/3, and x = y - s
s2 := new(big.Rat).Mul(s, s)
p = new(big.Rat).Sub(b, new(big.Rat).Mul(big.NewRat(3, 1), s2)) // p = b - 3s^2
q = new(big.Rat).Mul(big.NewRat(2, 1), new(big.Rat).Mul(s2, s)) // 2s^3
q.Sub(q, new(big.Rat).Mul(b, s))                                // - bs
q.Add(q, c)                                                     // + c
return p, q
```

For $a = 2$, $b = 10$ and $c = -20$ it returns $p = \frac{26}3$ and $q = -\frac{704}{27}$. So @eq:rena-flos becomes
$$ y^3 + \frac{26}{3}\,y = \frac{704}{27}, \qquad \left(\frac{352}{27}\right)^2 + \left(\frac{26}{9}\right)^3 = \frac{5240}{27} . $$ {#eq:rena-flos-depressed}
This is a cube and things equal to a number, the kind of @eq:rena-six-twenty, and the number under the square root of the rule is positive. The rule of @thm:rena-cardano gives
$$ y = \sqrt[3]{\sqrt{5240/27} + 352/27} - \sqrt[3]{\sqrt{5240/27} - 352/27} = 2.0354747745 , $$
and $\alpha = y - \frac23 = 1.3688081078214$. Twelve steps of Newton's method from $x = 1$ give the same digits. In sexagesimal places the root is
$$ \alpha = 1;22,7,42,33,4,38,30, \dots $$
So Fibonacci's first five places are right, and his sixth place is 40 where the true digit is 38. As a number, @eq:rena-fib-root minus $\alpha$ is $3.2 \cdot 10^{-11}$. This is about one and a half units of the sixth place, since $60^{-6} = 2.1 \cdot 10^{-11}$.

::: check chk:rena-fibonacci

1. Continue the counts of the rabbits for two more months.
2. Compute $f(1.3688)$ and $f(1.3689)$ for the polynomial of @prop:rena-flos, and say which is negative.
3. Why does part 2 of @prop:rena-flos need only the integer candidates?
:::
