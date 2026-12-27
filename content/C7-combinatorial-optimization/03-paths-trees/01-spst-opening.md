---
title: Strings and pins
---

## Hanging the net

Take the map of Section 1.1 with its twelve roads. Tie the net of strings, fix the knot A with a pin, and let everything else hang. How deep does each knot hang below A? Try D before you read on.

A knot falls until some string holds it. The knot B hangs on the string AB, at the depth 5. The knot D could hang on CD, on DE or on DG. The string CD holds it at the depth $6 + 5 = 11$, and the others are slack. Here are all depths.

| knot | A | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| depth when hanging from A | 0 | 5 | 6 | 11 | 9 | 11 | 15 | 5 |

These are the distances from A on the map. There are two reasons, one for each inequality.

*No knot is deeper than its distance.* Take any way from A to a knot $v$. Each string on it bridges a difference of depth of at most its length. So the depth of $v$ is at most the length of the way.

*No knot is higher than its distance.* A knot $v$ that hangs freely has a tight string that goes straight up to a higher knot. From there another tight string goes up, and so on, until we are at the pin A. This is a way from A to $v$, and its length is exactly the depth of $v$.

The second argument also finds a shortest way to each knot: follow the tight strings upward. From G we climb over D and C to A.

## Pulling two knots apart

Now we want only the way from A to G. Forget the other pins and gravity, and give each knot $v$ a number $\pi(v)$, its depth. What must be true for these numbers? The string between $u$ and $v$ with the length $\ell_{uv}$ allows at most this difference:
$$ \lvert \pi(u) - \pi(v) \rvert \le \ell_{uv} \quad \text{for each road } uv . $$ {#eq:spst-strings}

Whatever numbers with this property we take, each way from A to G has at least the length $\pi(G) - \pi(A)$. To see this for the way A, B, E, D, G, add the four differences:
$$ \pi(G) - \pi(A) = (\pi(B) - \pi(A)) + (\pi(E) - \pi(B)) + (\pi(D) - \pi(E)) + (\pi(G) - \pi(D)) \le 5 + 4 + 4 + 4 = 17 . $$
The way A, C, D, G gives the bound $6 + 5 + 4 = 15$. So nobody can pull A and G further apart than 15. The table above has $\pi(G) - \pi(A) = 15$. One way and one list of depths have the same number, so both are the best of their kind.

This is a second problem beside the first one. The first asks for the shortest way. The second asks for the largest difference $\pi(G) - \pi(A)$ under @eq:spst-strings. *Each solution of the second problem is a proof for the first.* A friend who does not trust your program needs only the eight numbers. She checks twelve inequalities and one subtraction.

## Many lists of depths

The list is not unique. If A and G are 15 apart, the knots on the tight way A, C, D, G have no freedom. The others do. Here are three lists that all prove the number 15.

| knot | A | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| deepest | 0 | 5 | 6 | 11 | 9 | 11 | 15 | 5 |
| highest | 0 | 3 | 6 | 11 | 7 | 9 | 15 | 3 |
| middle | 0 | 4 | 6 | 11 | 8 | 10 | 15 | 4 |

The first list has the distances from A. In the second list the depth of a knot is 15 minus its distance to G. These are the two pictures of @fig:spst-opening. The third list is the mean of the other two. A mean of two lists with @eq:spst-strings satisfies @eq:spst-strings again, since the inequalities are linear.

In the first list the string CF is tight, and in the second one it is slack. A tight string is on a shortest way only if we can go on from it with tight strings to both ends. The way must be tight from A to G. In the left picture of @fig:spst-opening the way A, B, E is tight, and then it stops, because the string DE is slack.

::: pitfall pit:spst-loose-way (Tight at one place is not enough)
A tight string does not have to be on a shortest way from A to G, and a slack string is on none. So the slack strings are the useful information. If a list of depths proves the best number and a string is slack in it, then no shortest way uses this string.
:::

The map has roads that you can use in both directions. For a one-way road from $u$ to $v$ only one inequality is left, $\pi(v) - \pi(u) \le \ell_{uv}$. The road says nothing about ways from $v$ to $u$. There is no string for this. But the argument with the sum of the differences still works, and it works even for negative lengths. The next section goes there.

::: check chk:spst-opening
1. The road CD becomes longer and has 7 km now. How deep does G hang below A? How many shortest ways from A to G are there?
2. Somebody gives you the list $\pi = (0, 4, 5, 9, 8, 10, 13, 4)$ for the knots A to H of the map. Is it allowed? What does it prove?
3. All strings of the net are cut to half their length. What happens to the depths and to the tight strings?
:::
