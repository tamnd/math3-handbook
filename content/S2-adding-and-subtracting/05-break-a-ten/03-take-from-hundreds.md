---
title: Break a hundred
---

The school library has 325 books. The teachers take 172 books to the classes. How many books stay in the library? We find $325 - 172$.

Build 325 with 3 flats, 2 rods and 5 small cubes, as in @fig:break-hundred-steps (a). Look at the ones first. There are 5 ones, and you take 2. That is enough: $5 - 2 = 3$. Now look at the tens. There are 2 tens, and you must take 7 tens. That is not enough.

::: figure fig:break-hundred-steps {fig=s2-break-hundred-steps width=1}
$325 - 172$ with blocks. (a) 325 as 3 flats, 2 rods and 5 small cubes. (b) One flat is now ten rods (white): 2 flats, 12 rods and 5 small cubes. Then 1 flat, 7 rods and 2 small cubes are taken away.
:::

So break a hundred. Swap one flat for ten rods, as in @fig:break-hundred-steps (b). Now there are 2 flats, 12 rods and 5 small cubes. That is still 325, because a flat is ten rods. Now there are enough tens: $12 - 7 = 5$. Then the hundreds: $2 - 1 = 1$. Left are 1 flat, 5 rods and 3 small cubes. So $325 - 172 = 153$, and 153 books stay in the library.

@fig:break-hundred-written shows the same steps in columns. The ones need no break. The 3 hundreds are crossed out to 2, and the 2 tens are crossed out to 12.

::: figure fig:break-hundred-written {fig=s2-break-hundred-written width=0.4}
$325 - 172$ in columns. The 3 is crossed out to 2, and the 2 tens to 12.
:::

::: proposition prop:brk-break-next-place (Break the next place)
If a place of the top number has too few, break one unit of the next place to its left. A ten becomes ten ones, and a hundred becomes ten tens. The top number stays the same, and now that place has enough.
:::

::: proof (Why it works)
A hundred is ten tens, as a ten is ten ones (@prop:break-a-hundred). So the swap takes one unit away from a place and puts the same amount back in the next place to the right. The number does not change. After the swap the place has at least 10, and you take at most 9.
:::

::: example ex:brk-two-breaks (Two breaks)
What is $432 - 175$? Ones: 2 is less than 5, so break a ten. 432 is 4 hundreds, 2 tens and 12 ones. Now $12 - 5 = 7$. Tens: there are 2 tens left, and you need 7 tens. Break a hundred: now there are 3 hundreds and 12 tens. $12 - 7 = 5$. Hundreds: $3 - 1 = 2$. So $432 - 175 = 257$. Check: $257 + 175 = 432$.
:::

Go from the right to the left: the ones first, then the tens, then the hundreds. Each place may need its own break. Sometimes there is a zero in the middle, as in $403 - 168$. Then there are no tens to break, and you break a hundred first. Chapter 6 shows how to do that.

::: pitfall pit:brk-forget-cross (Cross out and write one less)
Kim finds $64 - 28$. She breaks a ten and gets $14 - 8 = 6$ ones. But she forgets that 64 now has only 5 tens, and she writes $6 - 2 = 4$ tens. Her answer is 46, and that is wrong. When you break a ten, cross out the tens digit and write one less above it. Then $5 - 2 = 3$, and $64 - 28 = 36$.
:::

::: check chk:brk-take-from-hundreds
1. Find $437 - 265$.
2. Find $524 - 316$.
3. Find $341 - 158$. How many breaks do you need?
:::
