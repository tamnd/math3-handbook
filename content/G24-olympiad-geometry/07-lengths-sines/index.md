---
title: Lengths by trigonometry
---

A point $P$ lies inside the triangle $ABC$, with $\angle PAB = 10^\circ$, $\angle PAC = 40^\circ$, $\angle PBA = 20^\circ$ and $\angle PCA = 30^\circ$ (@fig:lgt-opening). Find $\angle PBC$. The angle sum gives $\angle PBC + \angle PCB = 80^\circ$, and every chase of angles in the figure gives this sum again. One more fact must come from lengths.

::: figure fig:lgt-opening {fig=g24-lgt-opening width=0.6}
The point $P$ inside the triangle $ABC$ with the four given angles. The two angles $x = \angle PBC$ and $y = \angle PCB$ have the sum $80^\circ$, and the problem asks for $x$.
:::

The law of sines turns angles into ratios of lengths. In this chapter the ratio in which a line through a vertex cuts the opposite side is written with two sides and two sines. Ceva's theorem of Chapter 4 then becomes an equation in sines, and the opening problem becomes one equation in one unknown angle. The same tools give the isogonal conjugate and the symmedian, the length of a cevian, and Ptolemy's theorem on four points of a circle.

## Goals

After this chapter you can:

1. write the ratio in which a cevian cuts a side with two sides and two sines;
2. use Ceva's theorem in sines, and prove that an angle that it gives is the only one;
3. reflect three lines in the bisectors of the angles, and find the isogonal conjugate of a point;
4. find the symmedian of a triangle, its ratio, and its point on the two tangents;
5. compute the length of a cevian with Stewart's theorem;
6. use Ptolemy's theorem, with its inequality and its case of equality, for any four points;
7. solve olympiad problems on angles and lengths with these tools.

## What you need

From S19 you need the law of sines (@thm:law-sines, @thm:law-sines-circle), the area $\tfrac12 bc \sin A$ (@prop:law-area), the supplement rule (@prop:law-supplement) and the addition formulas (@thm:afm-addition, @thm:dha-double). From S16 you need the angle bisector theorem (@thm:smr-angle-bisector), the theorem of Apollonius (@thm:cop-apollonius), the area of a triangle (@thm:ara-triangle) and the facts on circles (@thm:ctr-circumcentre, @thm:cir-inscribed, @cor:cir-semicircle, @thm:cir-tangent-radius). From S23 you need the dot product. From Chapter 1 you need directed angles (@def:dan-directed-angle, @prop:dan-laws, @prop:dan-signed, @lem:dan-direction, @prop:dan-reflection, @prop:dan-tangent, @thm:dan-concyclic) and the foot of an altitude (@lem:dan-foot). Chapter 2 gives the altitude and the circumcentre (@prop:cyq-circumradius-altitude), and Chapter 3 gives directed lengths (@lem:rax-directed-rules, @prop:rax-signed-ratio). From Chapter 4 you need Ceva's theorem (@thm:cev-ceva) and the feet of concurrent cevians (@ex:cev-positions). From Chapter 5 you need the sides of the pedal triangle (@prop:tcc-pedal-sides) and the Simson line (@thm:tcc-simson).

::: note {for=teachers}
@sec:lgt-ratio and @sec:lgt-sine-ceva fit one meeting, @sec:lgt-isogonal one meeting, @sec:lgt-stewart and @sec:lgt-ptolemy one meeting, and @sec:lgt-olympiad one meeting. Ask the students to test each identity on the triangle with the sides $13$, $14$, $15$ before they prove it.
:::
