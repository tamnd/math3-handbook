---
title: Eight rules for sums
---

What does it take to prove $2 + 2 = 4$? We make a game with strings of signs in which this equation is a string that one can reach. The game is so small that you can see all of it. It is also large enough to ask the question of this chapter: can the game ever reach a false equation?

## The terms and the rules

A *closed term* is built from the sign $0$. If $t$ is a term, then $S(t)$ is a term. If $t$ and $u$ are terms, then $(t + u)$ is a term. We omit brackets where no doubt is possible, and we write $SS0$ for $S(S(0))$. The sign $S$ stands for "the next number", so $SS0$ is a name for 2. An equation is a string $t = u$ with two terms $t$ and $u$.

There are eight rules. Three of them have no equation above the line, so they can start a derivation. The letters $t$, $u$, $v$ stand for any terms.

$$ \frac{}{t = t} \qquad \frac{t = u}{u = t} \qquad \frac{t = u \quad u = v}{t = v} \qquad \frac{t = u}{St = Su} $$ {#eq:hilp-rules-equality}

$$ \frac{t = u}{t + v = u + v} \qquad \frac{t = u}{v + t = v + u} \qquad \frac{}{t + 0 = t} \qquad \frac{}{t + Su = S(t + u)} $$ {#eq:hilp-rules-sum}

The first six rules say how equality works. The last two are the only rules that know something about sums, and they say how to add 0 and how to add the next number. A *derivation* is a list of equations in which each one follows by a rule from earlier ones.

::: example ex:hilp-two-plus-two ($2 + 2 = 4$)
This list has seven lines. The right column names the rule and the lines that it uses.

| Line | Equation | Reason |
| --- | --- | --- |
| 1 | $SS0 + SS0 = S(SS0 + S0)$ | sum with $S$ |
| 2 | $SS0 + S0 = S(SS0 + 0)$ | sum with $S$ |
| 3 | $SS0 + 0 = SS0$ | sum with $0$ |
| 4 | $S(SS0 + 0) = SSS0$ | $S$ on both sides of 3 |
| 5 | $SS0 + S0 = SSS0$ | chain of 2 and 4 |
| 6 | $S(SS0 + S0) = SSSS0$ | $S$ on both sides of 5 |
| 7 | $SS0 + SS0 = SSSS0$ | chain of 1 and 6 |
:::

You do not need to know what a number is to check this list. You compare strings. @fig:hilp-opening draws the same derivation as a tree. A line that is used twice in a list appears twice in the tree, but here each line is used once.

::: figure fig:hilp-opening {fig=f13-hilp-opening width=1.0}
The derivation of $SS0 + SS0 = SSSS0$ as a tree. The conclusion stands at the bottom. Over each horizontal line are the equations that a rule uses, and the name of the rule is on the right. The three leaves are the instances of the two rules for sums.
:::

## Can the game reach $0 = S0$?

If one could derive $0 = S0$, the game would be worthless. One can try for a long time without success, but that is no proof, because there are infinitely many derivations. We need a property that all derivable equations have and that $0 = S0$ does not have.

Look again at the list. In each of its seven equations, both sides have the same number of signs $S$: four, three, two, three, three, four, four. This is the property.

::: proposition prop:hilp-toy-consistent (The rules for sums are consistent) {lean="none: a formal proof of this statement in Lean is an exercise of this chapter, and the library has no version of it yet"}
If the equation $t = u$ has a derivation from the eight rules, then $t$ and $u$ contain the same number of signs $S$. In particular $0 = S0$ has no derivation.
:::

::: proof
Let $|t|_S$ be the number of signs $S$ in $t$. We go through the derivation line by line and check that each rule keeps the property.

The equation $t = t$ has it. If $|t|_S = |u|_S$, then $|u|_S = |t|_S$. If also $|u|_S = |v|_S$, then $|t|_S = |v|_S$. The other rules use $|St|_S = |t|_S + 1$ and $|t + v|_S = |t|_S + |v|_S$. If $|t|_S = |u|_S$, then $|St|_S = |Su|_S$, and a term $v$ added on the same side of $t$ and $u$ adds the same number of signs. The sign $0$ has no $S$, so $|t + 0|_S = |t|_S$. In $t + Su$ and in $S(t + u)$ the signs $S$ are those of $t$, those of $u$ and one more.

So each line of a derivation has the property. In $0 = S0$ the left side has no sign $S$ and the right side has one.
:::

Look at what this proof uses. It speaks about strings of signs, all of them finite. It counts signs. It uses induction along a list of lines, for the statement "the two counts are equal", which one can check in each case. It never mentions the set of all numbers, and it never says that the equations are true. Somebody who does not believe in infinite sets can still accept it.

The property also describes the derivable equations completely. Let $\bar{n}$ be the term $S \cdots S0$ with $n$ signs $S$, the *numeral* of $n$. If $t$ has $n$ signs $S$, then $t = \bar{n}$ has a derivation, by induction on $t$. For $0$ use the first rule, and for $St$ put $S$ on both sides. For $t + u$ with $t = \bar{m}$ and $u = \bar{n}$ we get $t + u = \bar{m} + \bar{n}$ from the two rules for sides of a sum, and then $n$ steps as in @ex:hilp-two-plus-two reach the numeral of $m + n$. So if $t$ and $u$ both have $n$ signs $S$, then $t = \bar{n}$ and $\bar{n} = u$ have derivations, and so has $t = u$.

## All equations up to a size

How many equations are derivable? Measure a term by its signs $0$, $S$ and $+$, without the brackets. There are 1, 1, 2, 4 and 9 closed terms with 1, 2, 3, 4 and 5 signs, so 17 terms with at most five signs. They give $17 \cdot 17 = 289$ equations. By what we proved, an equation is derivable when both sides have the same number of signs $S$, and a count gives 83 of them. @fig:hilp-equations shows all.

::: figure fig:hilp-equations {fig=f13-hilp-equations width=0.8}
The 17 closed terms with at most five signs, sorted by their number of signs $S$, on both sides of a square. A dark cell is an equation that has a derivation, and there are 83 of them. They form five square blocks, one for each number from 0 to 4. The empty cells are the 206 equations without a derivation, and $0 = S0$ is one of them.
:::

One can also ask a machine that knows the rules and nothing about counting. It starts with the instances of the three rules without premises and applies the other five rules until nothing new appears. If all terms in all lines have at most five signs, it stops with 83 equations. @sec:hilp-computing has the program.

This small game is a model for the whole chapter. In place of sums we want to treat arithmetic, analysis or set theory. In place of eight rules there will be the rules of logic and a list of axioms. The question stays the same: can one see by such simple means that the game never reaches $0 = 1$?

::: check chk:hilp-opening
1. Why does the derivation of $2 + 2 = 4$ end after finitely many uses of the last rule for sums?
2. Does the equation $(S0 + 0) + S0 = SS0$ have a derivation? Answer without writing one.
3. Which part of the proof of @prop:hilp-toy-consistent would fail if we added the rule $t + u = t$?
:::
