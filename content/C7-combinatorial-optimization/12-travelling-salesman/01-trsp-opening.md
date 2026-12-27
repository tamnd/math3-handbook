---
title: Thirty-eight kilometers
---

Take the map of @fig:trsp-opening and draw a round trip through all eight towns before you read on. A round trip visits each town, and it ends where it starts. How long is yours?

The alphabet gives the trip A, B, C, D, E, F, G, H, A with 56 km. Most people find something near 40 km after a minute. We need the distances between all pairs of towns. Here they are, each one the length of a shortest way on the roads.

| | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 5 | 6 | 11 | 9 | 11 | 15 | 5 |
| B | | 5 | 8 | 4 | 10 | 12 | 4 |
| C | | | 5 | 9 | 5 | 9 | 9 |
| D | | | | 4 | 10 | 4 | 8 |
| E | | | | | 14 | 8 | 4 |
| F | | | | | | 6 | 14 |
| G | | | | | | | 12 |

There are $7!/2 = 2520$ round trips through eight towns, if we do not count the direction and the start. A computer can try all of them, and the shortest one has 38 km. Three trips have this length: ABCFGDEH, ABHEDGFC and ACFGDEBH.

## A number as a proof

Suppose that you found one of these three trips by hand. How can you convince a friend that no trip is shorter, without the list of 2520 trips? You need a number and a reason: *each round trip has at least 38 km, because ...*

Here is a first reason. In @ex:gopt-relaxations we saw that each trip has at least 35 km, since a trip without one of its parts still connects the towns. A better reason uses disks. Draw a disk around each town, with the radius 3 at A and at F, and with the radius 2 at the other six towns. The distance of two towns is never smaller than the sum of their two radii. For example, $AB = 5 = 3 + 2$, $EH = 4 = 2 + 2$ and $FG = 6 > 3 + 2$. So on the way from one town to the next, the trip leaves one disk and enters another one, and this costs at least the two radii. Around the whole trip each disk is left once and entered once. Its radius counts twice:
$$ \text{length} \ \ge \ 2 \cdot (3 + 3 + 2 + 2 + 2 + 2 + 2 + 2) = 36 . $$

We need two more kilometers. Look at the towns C and F together. The ways that leave this pair have some space left. The road CD has the length 5, and the disks of C and D use only 4. The road FG has the length 6, and the disks use 5. For the way AC it is the same: 6 against 5. So we put a ring of width 1, a moat, around the two disks of C and F. The trip has to enter the set $\{C, F\}$ and to leave it, so it crosses the moat at least twice. This gives $36 + 2 = 38$.

You can check this proof with the table in some minutes. For a pair of towns, add the two radii, and add 1 if exactly one of the two is C or F. The sum must be at most the distance.

::: example ex:trsp-check-disks (Four of the 28 pairs)
For BC we have $2 + 2 + 1 = 5$, and the distance is 5. For AF we have $3 + 3 + 1 = 7 \le 11$. For CF the moat does not count, because both towns are inside: $3 + 2 = 5$, and the distance is 5. For EG we have $2 + 2 = 4 \le 8$. For exactly 12 pairs the sum is equal to the distance, and these are the 12 roads of the map. So a trip of 38 km can use only roads, and it can cross the moat only twice.
:::

This is the kind of proof that we want: some numbers that anybody can add. The numbers are those of @ex:spst-map-relaxation, now as a picture. Where do they come from? In Section 12.4 a linear program finds them.

## How far does a list of trips go?

For $n$ towns there are $(n-1)!/2$ round trips. For 40 towns this is more than $10^{46}$. A table does much better than the list. It stores, for each set of towns and each last town in it, the length of a shortest path from town 1 through this set. This is the algorithm of Bellman, Held and Karp (@thm:dyp-held-karp), and it takes about $n^2 2^n$ steps. For $n = 20$ these are $4 \cdot 10^8$ steps, a few seconds at most. For $n = 40$ they are $1.8 \cdot 10^{15}$, and the table has $2^{39}$ sets. For $n = 100$ no computer will ever finish.

But in 2006 four authors reported a shortest tour through 85,900 places [@applegate2006]. The places are points on a computer chip, and the tour has the length 142,382,641. A later paper gives a program and data that certify that no shorter tour exists [@applegate2009]. Such a proof has the same form as our disks and our moat, only larger. The number $2^{85900}$ has more than 25,000 digits, so no table and no list was used.

The two facts do not contradict each other. The problem is NP-hard (@cor:ckl-tsp), and this is a statement about all instances and about long inputs. It does not forbid that one large instance has a short proof. And it does not forbid an algorithm that is fast for all instances and returns a tour that is only a bit too long. We begin with the second kind.

::: check chk:trsp-opening
1. Find the length of the round trip A, H, E, B, D, G, F, C, A.
2. In the proof with disks, replace all radii by 2. Which bound do you get without a moat?
3. Why can the radius of A not be 4 when all other radii stay the same?
4. A friend finds a proof with disks and moats for the bound 41 on another map, and you have a round trip of 43 km there. All distances are whole numbers. What do you know about the shortest round trip?
:::
