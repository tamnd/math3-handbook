---
title: "Greek mathematics: Euclid's Elements, incommensurability and exhaustion"
---

Chapter 2 found the diagonal of a square on a tablet as $1;24,51,10$ times the side (@sec:meso-ybc7289). Greek geometers asked a sharper question. Is there a length that fits a whole number of times into the side and also into the diagonal? They proved that there is none. This chapter follows three things that grew from that proof. They are a theory of ratios that needs no common measure, the method of exhaustion for areas, and the order of definitions, postulates and proofs in Euclid's Elements. @fig:eucl-descent shows the first step of the proof, where one square gives a smaller square with the same problem.

::: figure fig:eucl-descent {fig=f12-eucl-descent width=0.55}
The square $ABCD$ and its diagonal $AC$. The point $E$ on $AC$ has $AE = AB$, and $EF$ is at right angles to $AC$. Then $BF = FE = EC$, and the tinted square $CEFG$ has the side $EC = AC - AB$ and the diagonal $CF = 2AB - AC$. After Heath's note on Elements X.2 [@heath1908, vol. III, pp. 19-20].
:::

## Goals

After this chapter you can:

1. prove that the side and the diagonal of a square are incommensurable, and compute the anthyphairesis of two lengths;
2. state the definition of equal ratios in Elements V and compare it with a Dedekind cut;
3. prove a theorem of Euclid by exhaustion, and say what its modern form loses;
4. read a proposition of Book II as its source states it, and give both sides of the debate on "geometric algebra";
5. tell the legends of this chapter with their oldest sources, and name the results that settled the three classical problems.

## Prerequisites

You need [[irrational-number|irrational numbers]] (@thm:no-rational-square-two) and [[euclidean-algorithm|Euclid's algorithm]] (@thm:euclid-algorithm) from F1. From N1 you need [[dedekind-cut|Dedekind cuts]] (@def:reals-dedekind-cut) and $n$-th roots (@thm:reals-nth-root), and from G2 the [[archimedes-axiom|axiom of Archimedes]] (@def:hax-archimedes). The school volumes give the [[pythagorean-theorem|Pythagorean theorem]] (@thm:pyth-theorem), the [[parallel-postulate|parallel postulate]] and the [[parabola]]. @sec:eucl-problems cites A5 on [[constructible-number|constructible numbers]] (@thm:rcc-wantzel). From Chapter 1 you need @sec:srcm-restatement and @sec:srcm-legends.
