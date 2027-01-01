---
title: Bombelli's numbers
---

Rafael Bombelli printed his Algebra at Bologna in 1572. One passage of the book is about a new kind of root. He writes: "Ho trouato un'altra sorte di R.c. legate molto differenti dall'altre" [@bombelli1572, p. 169]. I have found another kind of bound cube roots, far different from the others. The same sentence says where they come from. They arise in the chapter of a cube equal to things and a number, when the cube of a third of the things exceeds the square of half the number. This is chapter XII of Cardano with $(p/3)^3 > (q/2)^2$, the case of @sec:rena-imaginary.

## Plus of minus and minus of minus

Bombelli needs a name for the square root of a negative number that stands in such a root. He names it by its sign: "però lo chiamarò più di meno, quando egli si douerà aggiongere" [@bombelli1572, p. 169]. And "quando si douerà cauare, lo chiamerò men di meno". So I will call it plus of minus when it is to be added, and minus of minus when it is to be taken away. In modern terms "più di meno" is $+i$ and "men di meno" is $-i$, as factors of a square root such as $\sqrt{121}$.

He admits a doubt. The idea "parerà à molti più tosto sofistica, che reale, e tale opinione hò tenuto anch'io, fin che hò trouato la sua dimostratione in linee" [@bombelli1572, p. 169]. It will seem to many more sophistic than real, and I held this view too, until I found its proof in lines.

Then come rules of multiplication, one line each. They run from "Più uia più di meno, fà più di meno." to "Meno di meno uia men di meno fà meno." [@bombelli1572, p. 169]. The first says that plus times plus of minus makes plus of minus, so $(+1)(+i) = +i$. The last says that minus of minus times minus of minus makes minus, so $(-i)(-i) = -1$. The two that we quote fix the pattern: $i$ obeys the rules of signs, with $i \cdot i = -1$.

## Bombelli's cubic

Later the book applies the new roots to $x^3 = 15x + 4$. Bombelli begins: "Agguaglisi 1 $\overset{3}{\smile}$ à 15 $\overset{1}{\smile}$ p.4" [@bombelli1572, p. 293]. His sign $\overset{3}{\smile}$ is the cube of the unknown and $\overset{1}{\smile}$ is the unknown, so this says: let a cube be equal to 15 things plus 4. He takes a third of the things, 5, and cubes it to 125. The square of half the number is 4, and $4 - 125 = -121$. The rule gives
$$ x = \sqrt[3]{2 + \sqrt{-121}} + \sqrt[3]{2 - \sqrt{-121}} . $$ {#eq:rena-bombelli}
This is @eq:cx-cardano of S23 for $p = 15$ and $q = 4$. Bombelli finds the two cube roots "2.p. di m.1. & 2.m.di m.1, che gionti insieme fanno 4, e 4. è la ualuta del Tanto" [@bombelli1572, p. 293]. They are 2 plus of minus 1 and 2 minus of minus 1, which added together make 4, and 4 is the value of the thing. He writes "Et benche à molti parerà questa cosa strauagante", and though this will seem extravagant to many, he had held the same view. On the next page he says "tanto cercai, che trouai la dimostratione" [@bombelli1572, p. 294]: I searched so long that I found the proof.

In modern signs his claim is $(2 + i)^3 = 2 + 11i$, with $\sqrt{-121} = 11i$. The cube of $a + bi$ has two parts, and the program computes them with integers.

```go file=examples/F12/cubic/cubic.go region=bombelli
re = a*a*a - 3*a*b*b // the real part: a^3 - 3ab^2
im = 3*a*a*b - b*b*b // the part with i: 3a^2 b - b^3
return re, im
```

For $a = 2$ and $b = 1$ it returns $8 - 6 = 2$ and $12 - 1 = 11$. For $b = -1$ it returns 2 and $-11$. So the two cube roots in @eq:rena-bombelli can be $2 + i$ and $2 - i$, and their sum is 4. The parts with $i$ cancel, as the cross products canceled in chapter XXXVII.

## The other two roots

Bombelli's answer gives one root. Each cube root in @eq:rena-bombelli has three values, so nine sums are possible. The rule needs the two cube roots $u$ and $v$ to satisfy $uv = p/3 = 5$, as in @thm:rena-cardano. Since $(2 + i)(2 - i) = 5$, the pair $2 \pm i$ is right. The other pairs come from the cube root of unity $\omega = (-1 + i\sqrt 3)/2$, with $\omega^3 = 1$ and $\omega^2 = \bar\omega$. They are $u = \omega(2 + i)$ with $v = \omega^2(2 - i)$, and $u = \omega^2(2 + i)$ with $v = \omega(2 - i)$. In both $v = \bar u$, so $u + v = 2\operatorname{Re} u$. Now $\omega(2 + i) = -1 - \frac{\sqrt 3}{2} + \bigl(\sqrt 3 - \frac12\bigr) i$, so the second root is $-2 - \sqrt 3 = -3.7320508076$. In the same way the third root is $-2 + \sqrt 3 = -0.2679491924$. A5 works this example as @ex:kumm-bombelli, and @pit:kumm-pair-roots shows a wrong pair. S23 meets it as @ex:cx-bombelli.

All three roots are real, and two of them are irrational. Yet each one comes from the rule only through the non-real numbers $2 \pm 11i$. Bombelli's rules make that path a computation. They do not give a method to find the cube root $2 + i$. Here it has integer parts, and a short search finds it.

*What the restatement loses.* For Bombelli "più di meno" is a sign attached to a root. A proof of a rule about it is a proof "in linee", in lines. The modern $i$ is an element of a field, $\mathbb{C}$, whose rules come from its construction. He tested the new roots on a cubic whose answer he could check, and he did not ask whether they form a system of numbers.

::: check chk:rena-bombelli

1. Compute $(2 - i)^3$ by the rule of the listing.
2. Write Bombelli's rule "Meno di meno uia men di meno fà meno" as a product with $i$.
3. Why is the sum $(2 + i) + \omega(2 - i)$ not a root of $x^3 = 15x + 4$?
:::
