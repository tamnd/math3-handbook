---
title: Notes
---

## History

Archimedes, in the third century before our era, found the area of the parabolic segment in his *Quadrature of the Parabola*. He filled the segment with triangles: one large triangle, then two smaller ones in the gaps, then four, and so on. Each new row has $\frac14$ of the area of the row before, so the total is the large triangle times $1 + \frac14 + \frac{1}{16} + \dots = \frac43$ [@heath1897]. He proved the result by contradiction, the method of exhaustion.

In the seventeenth century, the sums of this chapter became a method. Bonaventura Cavalieri compared regions slice by slice. Pierre de Fermat found the area under $x^m$ for every exponent with rectangles whose widths form a geometric sequence, which avoids the formulas for sums of powers [@fermat1679]. John Wallis, in his *Arithmetica Infinitorum* of 1656, computed the ratios $\frac{0^m + 1^m + \dots + n^m}{(n + 1)\,n^m}$ for large $n$ and guessed that they tend to $\frac{1}{m + 1}$ [@wallis1656]. Grégoire de Saint-Vincent and Alphonse Antonio de Sarasa noticed around 1650 that the areas under the hyperbola $\frac1x$ behave like logarithms, the fact of @prop:are-stretch [@maor1994].

Isaac Newton and Gottfried Wilhelm Leibniz, in the 1660s and 1670s, each discovered that the slope of the area function is the height of the curve, the link of @sec:are-area-function. It turned the hard work of finding areas into the easier work of guessing a function with a given slope. This is the *fundamental theorem of calculus* [@stillwell2010]. A definition of the area as a limit of sums came later. Augustin-Louis Cauchy defined it with left sums in 1823, and Bernhard Riemann gave the general definition, with any point of each strip, in 1854 [@riemann1867; @grabiner1983].

## Where it goes

N1 Calculus defines the *integral* of a function as the limit of sums like those of this chapter, with strips of any widths and a point anywhere in each strip. It proves that the limit exists for every continuous function. It proves the link of @thm:are-slope-height in general as the fundamental theorem of calculus, and it calls a function $G$ with slope $f$ an *antiderivative* of $f$. The midpoint, trapezoid and Simpson rules come back in numerical analysis. The area under $\frac1x$ becomes the definition of $\ln$ in many books. Chapter 12 puts the slope and the area side by side once more.

## Other books

Courant and Robbins [@courant1996] explain the area as a limit of sums and the link between slopes and areas, with history and without heavy notation. Simmons [@simmons1981] and Spivak [@spivak2008] treat the integral in a first course of calculus, Spivak with full proofs. Stillwell [@stillwell2010] and Maor [@maor1994] tell the story of the area under the hyperbola and of the logarithm. Heath's edition of Archimedes [@heath1897] contains the *Quadrature of the Parabola* in English.
