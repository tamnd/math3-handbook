---
title: "Trò chơi: Bắt số nguyên tố"
source: content/S4-big-numbers/09-prime-numbers/05-prime-game.md
source_hash: "30f01a08"
translator: agent
reviewed_by: ""
---

Các số nguyên tố rất khó nhận ra trong một dãy số. Trò chơi này luyện mắt cho bạn. Bạn cần hai con xúc xắc, một bàn chơi như trong @fig:prime-game, và các quân cờ hai màu.

::: figure fig:prime-game {fig=s4-prime-game width=0.8}
Bàn chơi “Bắt số nguyên tố”: các số mà hai con xúc xắc tạo được, từ 11 đến 66. Hai con xúc xắc ra 3 và 1, nên người chơi có thể tạo số 13 hoặc 31.
:::

## Cách chơi

Người chơi: 2. Mỗi người chơi có các quân cờ cùng một màu.

1. Đến lượt mình, bạn gieo hai con xúc xắc. Hãy tạo một số có hai chữ số từ chúng: một con xúc xắc cho chữ số hàng chục và con kia cho chữ số hàng đơn vị. Với 3 và 1, bạn có thể tạo số 13 hoặc 31.
2. Nếu bạn tạo được một số nguyên tố chưa bị phủ, hãy nói vì sao nó là số nguyên tố. Rồi đặt một quân cờ lên nó.
3. Nếu không số nào là số nguyên tố, hoặc cả hai số nguyên tố đều đã bị phủ, bạn mất lượt.
4. Người chơi kia kiểm tra lý do của bạn. Nếu số đó không phải là số nguyên tố, quân cờ bị lấy lại.
5. Khi mọi số nguyên tố trên bàn chơi đều đã bị phủ, người chơi có nhiều quân cờ trên bàn nhất thắng.

## Cùng trao đổi về trò chơi

Trong @fig:prime-game, hai con xúc xắc ra 3 và 1. Cả 13 và 31 đều là số nguyên tố, nên người chơi được chọn. Những số nào trên bàn chơi không bao giờ là số nguyên tố, dù bạn gieo được gì? Hãy nhìn các cột có 2, 4 và 6 ở hàng đơn vị: các số này là số chẵn. Cột có 5 chứa các bội của 5. Vậy các số nguyên tố chỉ có thể nằm trong các cột của 1 và 3. Có tám số nguyên tố trên bàn chơi: 11, 13, 23, 31, 41, 43, 53 và 61.

::: example ex:prime-game-roll (Gieo được 2 và 5)
Một người chơi gieo được 2 và 5. Bạn ấy có đặt được quân cờ lên bàn chơi không?

*Đáp án.* Bạn ấy có thể tạo số 25 hoặc 52. 25 có chữ số tận cùng là 5, và $25 = 5 \times 5$. 52 là số chẵn, nên $52 = 2 \times 26$. Không số nào là số nguyên tố, nên bạn ấy mất lượt.
:::

::: pitfall pit:prime-game-33 (Hai chữ số giống nhau)
Kim gieo được 3 và 3 và đặt một quân cờ lên số 33. Nhưng $33 = 3 \times 11$. Một số có hai chữ số giống nhau, chẳng hạn 22, 33 hoặc 55, là một bội của 11, nên trên bàn chơi này nó không bao giờ là số nguyên tố. Chỉ có 11 là số nguyên tố.
:::

::: check chk:prime-game
1. Một người chơi gieo được 1 và 4. Bạn ấy có thể tạo những số nào? Số nào trong đó là số nguyên tố?
2. Những lần gieo nào không cho số nguyên tố nào cả? Hãy nêu hai lần gieo như vậy.
:::
