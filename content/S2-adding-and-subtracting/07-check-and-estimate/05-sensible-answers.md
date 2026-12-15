---
title: Does the answer make sense?
---

Some checks are so quick that you can do them every time. You look at the answer and ask: does it make sense? Here are three quick checks.

## Check the last digit

Kim finds $47 + 26$, and she gets 63. Look at the ones: $7 + 6 = 13$. So the sum must end in 3. Her answer ends in 3, so it passes this check. But the last digit is not the whole story, so we try a second check below.

::: proposition prop:est-last-digit (The last digit)
The ones digit of a sum comes from the ones digits of the numbers only. Add the two ones digits. The ones digit of that small sum is the ones digit of the big sum.
:::

::: proof (Why it works)
When you add in columns, you add the ones first, and you write the ones digit of that sum. A carry goes to the tens, never back to the ones. The tens and the hundreds of the numbers do not change the ones column.
:::

The same check works for a difference. In $52 - 17$, the ones digit of the answer must be the ones digit of $12 - 7 = 5$. So $52 - 17$ ends in 5. Ben's answer 45 ends in 5 and passes. But 45 was wrong (@ex:est-find-mistake). The last digit check can catch some mistakes, not all of them.

## Check the size

Now estimate $47 + 26$: $50 + 30 = 80$. Kim's answer, 63, is far from 80. That is a sign of a mistake. Kim looks again: she forgot the carry. Ones: $7 + 6 = 13$, write 3, and carry 1. Tens: $1 + 4 + 2 = 7$. The sum is 73. It ends in 3, and it is near 80. Now both checks pass.

You can also check the size without any estimate. When you add two numbers, the sum is bigger than each of them. When you take a number away, the answer is smaller than the number that you started with. Ben's answer 5911 for $286 + 315$ (in the story at the start of this chapter) is bigger than 1000. But both numbers are less than 400, so the sum is less than 800. His answer cannot be right.

::: example ex:est-catch (Which answers make sense?)
Three children find sums. Ann writes $58 + 34 = 72$. The last digit check: $8 + 4 = 12$, so the sum ends in 2. That passes. The estimate: $60 + 30 = 90$. 72 is 18 away from 90. But an estimate from the nearest tens is at most 10 away from the sum (@prop:est-near). So 72 cannot be right. The sum is 92. Tom writes $305 + 190 = 495$. It ends in 5, and $300 + 200 = 500$ is near. Both checks pass, and 495 is right. Mai writes $640 - 270 = 470$. Take away makes a smaller number, and 470 is smaller than 640. But $640 - 270$ is about $600 - 300 = 300$, and 470 is far from that. The answer is 370.
:::

::: pitfall pit:est-checks-pass (A check that passes does not prove the answer)
When a quick check fails, there is a mistake. When it passes, the answer may still be wrong, as with Ben's 45. To be sure, undo the step (@sec:undo-to-check). The quick checks help you find the mistakes that are easy to see.
:::

## Game: Quick estimate

This is a game for two or more players. Use cards with the digits 1 to 9. Turn over four cards, and make two numbers with two digits each. Each player says an estimate of the sum, and the time is short: count to five. Then all players work out the sum together. The player whose estimate is nearest gets a point.

In @fig:est-game the cards make $46 + 38$. Lan says 80, and Ben says 90. The sum is 84. Lan is 4 away, and Ben is 6 away, so Lan gets the point. Play again, and take away the numbers next time.

::: figure fig:est-game {fig=s2-est-game width=0.9}
The game Quick estimate. (a) The cards make $46 + 38$. (b) Lan says 80, and Ben says 90. The sum is 84, so Lan is nearer.
:::

::: check chk:est-sense
1. What is the last digit of $268 + 357$? Do not find the whole sum.
2. Ben says that $72 + 19 = 101$. The last digit check passes. Use an estimate from the nearest tens to say if 101 makes sense.
3. Kim says that $500 - 123 = 623$. Without any working, how can you tell that this is wrong?
:::
