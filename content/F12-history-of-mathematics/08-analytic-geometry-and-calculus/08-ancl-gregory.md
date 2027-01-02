---
title: "Gregory and the series of the arc"
---

The series of Newton and Leibniz were not the first ones for the circle in the letters of the Commercium epistolicum. James Gregory sent three series to John Collins in 1671. This section reads his letter and shows how to find his coefficients by a division of series. It then puts the European dates beside the series of Kerala in @sec:cnin-kerala.

## A letter of 1671

The print of 1712 gives an extract, "Ex Epistola D. Jacobi Gregorii ad D. Collins, 15 Februarii Anno 1670/1 data, cujus habetur Autographon" [@commercium1712, p. 25]. The last words say that the autograph is kept. The print writes the year as 1670/1. This double form marks a date before the new year of the old English calendar, so the letter is of February 1671 in our count.

Gregory has had three letters from Collins since his last one. On Newton's general method he writes "aliqua ex parte, ut opinor, mihi innotescit" [@commercium1712, p. 25]. In part, as he thinks, it is known to him. "Nihilo tamen minus ob Series ad me missas gratias habeo, quas ut remunerem mitto quæ sequuntur." [@commercium1712, p. 25] None the less he thanks Collins for the series sent to him, and in return he sends the ones that follow. He names the radius $r$, the arc $a$, the tangent $t$ and the secant $s$ [@commercium1712, p. 25]. Then he writes, with "&c." where we put dots,
$$ \begin{aligned} a &= t - \frac{t^3}{3r^2} + \frac{t^5}{5r^4} - \frac{t^7}{7r^6} + \frac{t^9}{9r^8} - \cdots , \\ t &= a + \frac{a^3}{3r^2} + \frac{2a^5}{15r^4} + \frac{17a^7}{315r^6} + \frac{62a^9}{2835r^8} + \cdots , \\ s &= r + \frac{a^2}{2r} + \frac{5a^4}{24r^3} + \frac{61a^6}{720r^5} + \frac{277a^8}{8064r^7} + \cdots \end{aligned} $$ {#eq:ancl-gregory}
[@commercium1712, p. 25]. The page goes on with series for the logarithms of the tangent and the secant, and with a series for an arc of an ellipse. On this page the letter gives the series and no derivation of them.

In modern terms the tangent and the secant are lengths on a circle of radius $r$. The arc $a$ has the angle $\theta = a/r$, so $t = r \tan \theta$ and $s = r \sec \theta$. Put $r = 1$. Then the three series of @eq:ancl-gregory are the power series of $\arctan t$, $\tan a$ and $\sec a$ about 0. The series of @prop:leibniz-pi is the value of the first one at $t = 1$. At $t = r$ the arc is an eighth of the circle, and the series becomes $1 - \frac13 + \frac15 - \dots$, but the letter does not write this case.

Newton comments on Gregory in his letter of 24 October 1676. His sentence begins "Sub eo tempore Jacobus Gregorius, ex unica quadam Serie e meis quam D. Collinius ad eum transmiserat" [@commercium1712, p. 71]. It goes on "post multam considerationem (ut ad Collinium rescripsit) pervenit ad eandem Methodum" [@commercium1712, p. 71]. In our English: at that time Gregory started from one series of mine that Collins had sent him. After much thought, as he wrote back to Collins, he came to the same method. Newton adds that Gregory "Tractatum de ea reliquit", left a treatise on it, and that it should not be lost [@commercium1712, p. 71]. We have only these two statements, Gregory's of 1671 and Newton's of 1676. We did not read Gregory's other letters.

## The arc from the tangent

The first series of @eq:ancl-gregory has a short modern proof. Let $\lvert t \rvert \le 1$ and $n \ge 1$. For every $u$, the sum of a geometric series gives
$$ \frac{1}{1 + u^2} = \sum_{j=0}^{n-1} (-1)^j u^{2j} + (-1)^n \frac{u^{2n}}{1 + u^2} . $$
Integrate from 0 to $t$. The left side gives $\arctan t$, and the sum gives $\sum_{j<n} (-1)^j t^{2j+1}/(2j + 1)$. The last term has the absolute value at most $\lvert t \rvert^{2n+1}/(2n + 1)$, since $1 + u^2 \ge 1$. This tends to 0, so
$$ \arctan t = t - \frac{t^3}{3} + \frac{t^5}{5} - \frac{t^7}{7} + \dots \qquad (\lvert t \rvert \le 1) . $$
This is the proof of @thm:cnin-madhava-bounds with the upper limit $t$ in place of 1.

## The tangent and the secant by division

The other two series follow from the series of the sine and the cosine by a division. Write the Taylor coefficients of a function $f$ at 0 as $f^{(k)}(0)/k!$. The division of power series computes the coefficients of a quotient from those of the two terms.

::: proposition prop:ancl-series-division (Division of power series) {lean="none: the general rule of Leibniz for the derivatives of a product, proved here by induction"}
Let $I$ be an open interval that contains 0. Let $f$ and $g$ have derivatives of every order on $I$, with $g(x) \ne 0$ for all $x$ in $I$, and put $h = f/g$. Let $a_k$, $b_k$ and $c_k$ be the Taylor coefficients at 0 of $f$, $g$ and $h$. Then $h$ has derivatives of every order on $I$, and for every $k \ge 0$
$$ c_k = \frac{1}{b_0} \Big( a_k - \sum_{j=1}^{k} b_j\, c_{k-j} \Big) . $$ {#eq:ancl-division}
:::

::: proof
First, let $u$ and $v$ have $k$ derivatives on $I$. We show by induction on $k$ that $uv$ has $k$ derivatives, with
$$ (uv)^{(k)} = \sum_{j=0}^{k} \binom{k}{j} u^{(j)} v^{(k-j)} . $$
For $k = 0$ there is nothing to prove. Let the claim hold for $k$, and let $u$ and $v$ have $k + 1$ derivatives. Each term $u^{(j)} v^{(k-j)}$ is then differentiable, with the derivative $u^{(j+1)} v^{(k-j)} + u^{(j)} v^{(k+1-j)}$ by the product rule (@thm:derivative-rules). Add these derivatives and collect the terms with $u^{(j)} v^{(k+1-j)}$. Their coefficient is $\binom{k}{j-1} + \binom{k}{j} = \binom{k+1}{j}$. This is the claim for $k + 1$.

Next, let $u$ have $k$ derivatives on $I$. We show by induction on $k$ that $u/g$ has $k$ derivatives. For $k = 0$ there is nothing to prove. Let the claim hold for $k$, and let $u$ have $k + 1$ derivatives. By the quotient rule, $u/g$ is differentiable with
$$ \Big( \frac{u}{g} \Big)^{\prime} = \frac{1}{g} \Big( u^{\prime} - \frac{u}{g}\, g^{\prime} \Big) . $$
By the claim for $k$, the function $u/g$ has $k$ derivatives. So $u^{\prime} - (u/g)\,g^{\prime}$ has $k$ derivatives by the first step, and the claim for $k$ applies to it again. So the derivative of $u/g$ has $k$ derivatives, and $u/g$ has $k + 1$. With $u = f$ this shows that $h$ has derivatives of every order on $I$.

Now $f = gh$ on $I$. By the first step at $x = 0$,
$$ f^{(k)}(0) = \sum_{j=0}^{k} \binom{k}{j} g^{(j)}(0)\, h^{(k-j)}(0) . $$
Divide by $k!$, and use $\binom{k}{j} / k! = 1/(j!\,(k-j)!)$. This gives $a_k = \sum_{j=0}^{k} b_j c_{k-j}$. The term with $j = 0$ is $b_0 c_k$, and $b_0 = g(0) \ne 0$. Solve for $c_k$. This gives @eq:ancl-division.
:::

Take $f = \sin$ and $g = \cos$ on the interval $(-\pi/2, \pi/2)$. Their derivatives (@thm:sin-cos-derivatives) give the coefficients $1, -\frac16, \frac{1}{120}, \dots$ of the sine at the odd places, and $1, -\frac12, \frac1{24}, \dots$ of the cosine at the even places. The rule @eq:ancl-division then gives the coefficients of $\tan$ one by one. For instance,
$$ c_3 = a_3 - b_1 c_2 - b_2 c_1 - b_3 c_0 = -\frac16 + \frac12 = \frac13 , $$
since $b_1 = b_3 = c_0 = 0$.
With $f = 1$ it gives the coefficients of $\sec = 1/\cos$. The package does this with exact fractions. Its inner step is the rule @eq:ancl-division:

```go file=examples/F12/calculus/calculus.go region=divide
t := new(big.Rat).Set(at(a, k)) // a_k = b_0 c_k + b_1 c_(k-1) + ... + b_k c_0
for j := 1; j <= k; j++ {
    t.Sub(t, new(big.Rat).Mul(at(b, j), c[k-j]))
}
c[k] = t.Quo(t, b[0]) // c_k = (a_k - b_1 c_(k-1) - ... - b_k c_0) / b_0
```

From ten terms of the sine and the cosine, its tests get $0, 1, 0, \frac13, 0, \frac{2}{15}, 0, \frac{17}{315}, 0, \frac{62}{2835}$ for the tangent. For the secant they get $1, 0, \frac12, 0, \frac{5}{24}, 0, \frac{61}{720}, 0, \frac{277}{8064}$. These are Gregory's coefficients with $r = 1$. For a general radius, $t = r \tan(a/r)$ and $s = r \sec(a/r)$ give the powers of $r$ in @eq:ancl-gregory.

*What the restatement loses.* The proposition gives the Taylor coefficients. It does not show that the series of the tangent converges to $\tan a$. That is true for $\lvert a \rvert < \pi/2$, but the proof needs more, and we do not give it. Gregory writes a sum with "&c." and states no range. He works with lengths on a circle of radius $r$, not with functions of an angle. The route by division is ours. The page that we read does not show Gregory's route, and Newton's remark says only that Gregory found "eandem Methodum", the same method.

## Newton's numbers for the circle

Newton's letter of 24 October 1676 uses series to compute the circle. On p. 79 he finds the area of half a segment of a hyperbola and of half a segment of a circle [@commercium1712, p. 79]. He adds the triangle "$\frac{1}{32}\sqrt3$, seu 0.0541265877365274" and gets the sector of 60 degrees, 0.1308996938995747 [@commercium1712, p. 79]. Six of these sectors make the whole circle, 0.7853981633974482. Divided by the quarter of the diameter, this gives "totam Peripheriam 3.1415926535897928" [@commercium1712, p. 79].

The diameter is 1 here, so the sector is $\pi/24$, the circle is $\pi/4$ and the periphery is $\pi$. Newton's sector agrees with $\pi/24 = 0.13089969389957471\dots$ in all its sixteen places. The multiplications by 6 and by 4 are exact. The package computes $\pi$ to 200 bits from the formula of Machin, and its test finds Newton's value too small by $4.3846 \cdot 10^{-16}$. So his value is right to fifteen places after rounding, and the sixteenth place is off by four units.

Newton also says what more he could do. "Si alias artes adhibuissem, potui per eundem numerum terminorum Seriei pervenisse ad multo plura loca figurarum, puta Viginti quinque aut amplius" [@commercium1712, p. 79]. With other devices, and the same number of terms, he could have reached many more places, say twenty-five or more. His aim was to show "quid per simplex Seriei computum præstari posset", what a simple computation of a series can give [@commercium1712, p. 79].

On the same page he turns to the series of Leibniz. With it, too, the computation can reach many places, "si ultimo loco dimidium termini adjiciatur" [@commercium1712, p. 79]. That is, if half a term is added at the last place. We read this as $S_n + \frac12 (-1)^n/(2n + 1)$, with $S_n$ the sum of the first $n$ terms of $1 - \frac13 + \frac15 - \dots$. This is the mean of two partial sums. For $n = 10$ our own computation gives the error $2.49 \cdot 10^{-2}$ for $S_n$ and $1.13 \cdot 10^{-3}$ with the half term. @sec:cnin-kerala reads finer end corrections in the verses of Kerala. Newton's page names no such source, and we claim no link.

For the best use of the series, Newton takes the arc of 30 degrees, with the tangent $\sqrt{1/3}$ [@commercium1712, p. 79]. Then the series becomes "$1 - \frac{1}{3 \times 3} + \frac{1}{5 \times 9} - \frac{1}{7 \times 27} + \frac{1}{9 \times 81}$ &c. quæ cito convergit", which converges fast [@commercium1712, p. 79]. In modern terms this is
$$ \frac{\pi}{6} = \frac{1}{\sqrt3} \sum_{k=0}^{\infty} \frac{(-1)^k}{(2k + 1)\, 3^k} . $$
Each term is less than a third of the one before. The package sums 40 terms and gets $\pi/6$ to within $10^{-15}$.

## The dates

The pages that we read give these dates for the series of the arc:

1. Gregory's letter with the series $a = t - t^3/3r^2 + \dots$ is of 15 February 1670/1 [@commercium1712, p. 25].
2. Leibniz's letter with the circle $1 - \frac13 + \frac15 - \dots$ is of 27 August 1676 [@commercium1712, p. 58]. In it Leibniz says that he sent this series to friends three years before or more [@commercium1712, p. 61]. That earlier date rests on his own word, and we opened no letter of 1673.
3. Newton's remark on Gregory [@commercium1712, p. 71] and his numbers for the circle [@commercium1712, p. 79] are in his letter of 24 October 1676.

Leibniz's value of the circle and the case $t = r$ of Gregory's first series give the same series for $\pi/4$. The letters that we read do not compare the two series.

@sec:cnin-kerala reads the same series for $\pi/4$ in a verse of the *Tantra Sangraha*, as Charles Whish described it in 1834. That section puts Madhava in the fourteenth century after a preprint, and it leaves the question of transmission open. None of the European pages that we read names India or a source in India. We claim no transmission in either direction. We also claim no independence, since the pages that we read do not decide the question.

::: check chk:ancl-gregory

1. Use @eq:ancl-division with the sine and the cosine to find the coefficient $c_5 = \frac{2}{15}$ of the tangent.
2. With $r = 1$, check that Gregory's series for $s$ and $t$ satisfy $s^2 = 1 + t^2$ up to the power $a^4$.
3. Which of the dates of this section rests on the word of the author?
:::
