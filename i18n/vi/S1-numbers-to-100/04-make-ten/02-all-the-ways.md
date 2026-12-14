---
title: Mọi cách tách
source: content/S1-numbers-to-100/04-make-ten/02-all-the-ways.md
source_hash: "1e1e0279"
translator: agent
reviewed_by: ""
---

Số 7 gồm 5 và 2. Số 7 cũng gồm 4 và 3, và gồm 6 và 1. Một số có thể tách thành hai phần theo nhiều cách. Làm thế nào để chắc chắn rằng ta tìm được mọi cách?

Bắt đầu với tất cả đồ đếm màu sẫm. Rồi mỗi bước, lật một đồ đếm sang màu trắng. @fig:split-six vẽ cách làm này với 6 đồ đếm. Mỗi bước, phần màu sẫm bớt một, và phần màu trắng thêm một. Toàn bộ vẫn là 6.

::: figure fig:split-six {fig=s1-split-six width=0.48}
Sáu đồ đếm. Mỗi hàng có nhiều hơn hàng trên nó một đồ đếm màu trắng. Bên phải là hai phần của mỗi hàng.
:::

Các hàng đi từ “6 và 0” đến “0 và 6”. Phần màu sẫm lần lượt nhận mỗi số từ 6 xuống 0, mỗi số một lần. Vậy không cách nào bị bỏ sót, và không cách nào bị tìm hai lần. Số 6 có 7 cách tách.

Hãy nhìn hai hàng “4 và 2” và “2 và 4”. Cùng hai số đó gộp lại được 6, theo thứ tự ngược lại. Khi bạn biết 4 và 2 được 6, bạn cũng biết 2 và 4 được 6.

::: example ex:ways-for-four (Mọi cách tách 4)
Bắt đầu với 4 đồ đếm màu sẫm, và mỗi bước lật một đồ đếm sang màu trắng: 4 và 0, 3 và 1, 2 và 2, 1 và 3, 0 và 4. Số 4 có 5 cách tách.
:::

## Trò chơi: Lắc và đổ

Trò chơi cho một hoặc hai người chơi. Bạn cần 6 đồ đếm có một mặt màu sẫm và một mặt màu trắng, một cái cốc, và giấy. Dùng đồng xu cũng được: mặt ngửa là màu sẫm, mặt sấp là màu trắng.

1. Bỏ các đồ đếm vào cốc. Lắc cốc, rồi đổ các đồ đếm ra bàn, như ở @fig:shake-spill.
2. Đếm số đồ đếm màu sẫm và số đồ đếm màu trắng. Nói hai phần: “4 và 2 được 6”.
3. Viết hai phần đó ra giấy. Nếu bạn đã có cặp số đó rồi, hãy đánh một dấu bên cạnh nó.
4. Chơi cho đến khi bạn tìm được cả 7 cách tách 6. Cách nào ra nhiều lần nhất?

::: figure fig:shake-spill {fig=s1-shake-spill width=0.74}
(a) Lắc cốc. (b) Các đồ đếm trên bàn: có cái màu sẫm, có cái màu trắng.
:::

::: check chk:all-the-ways
1. Hãy tìm một cách tách 5 thành hai phần.
2. Ở @fig:split-six, có bao nhiêu cách tách 6 thành hai phần?
3. 3 và 5 được 8. Vậy 5 và 3 được bao nhiêu?
:::
