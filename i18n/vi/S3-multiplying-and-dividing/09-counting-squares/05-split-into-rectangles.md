---
title: Tách thành các hình chữ nhật
source: content/S3-multiplying-and-dividing/09-counting-squares/05-split-into-rectangles.md
source_hash: "2be3bf6d"
translator: agent
reviewed_by: ""
---

Hình trong @fig:csq-split không phải là một hình chữ nhật. Nó là một hình chữ L. Nhưng bạn có thể cắt nó thành hai hình chữ nhật bằng một đường kẻ. Phần trên có 2 hàng, mỗi hàng 3 ô vuông, nên có 6 ô vuông. Phần dưới có 2 hàng, mỗi hàng 6 ô vuông, nên có 12 ô vuông. Diện tích của hình chữ L là $6 + 12 = 18$ ô vuông.

::: figure fig:csq-split {fig=s3-csq-split width=0.8}
Một hình chữ L được tách thành hai hình chữ nhật: (a) hình chữ L; (b) một phần 6 ô vuông và một phần 12 ô vuông.
:::

::: proposition prop:csq-split (Cộng các phần lại)
Nếu bạn cắt một hình thành các phần không chồng lên nhau, thì diện tích của hình bằng tổng diện tích của các phần.
:::

::: proof (Vì sao lại như vậy)
Mỗi ô vuông của hình nằm trong một phần, và chỉ trong một phần. Vậy khi bạn cộng số đếm của các phần, bạn đếm mỗi ô vuông của hình đúng một lần.
:::

::: example ex:csq-big (Một hình chữ nhật lớn)
Một hình chữ nhật có 4 hàng, mỗi hàng 13 ô vuông. Hãy tách mỗi hàng thành 10 ô vuông và 3 ô vuông, như ở @sec:split-tens-and-ones. Hai phần có $4 \times 10 = 40$ và $4 \times 3 = 12$ ô vuông. Diện tích là $40 + 12 = 52$ ô vuông.
:::

::: pitfall pit:csq-overlap (Đừng đếm một phần hai lần)
Ben tách hình chữ L của @fig:csq-split thành một phần cao gồm 4 hàng, mỗi hàng 3, và một phần rộng gồm 2 hàng, mỗi hàng 6. Bạn ấy được $12 + 12 = 24$. Nhưng hai phần chồng lên nhau: 2 hàng, mỗi hàng 3 ô, ở góc dưới bên trái nằm trong cả hai phần. Hãy cắt hình sao cho mỗi ô vuông chỉ nằm trong một phần.
:::

## Trò chơi: Lấp đầy lưới

Trò chơi cho hai người chơi, với hai con xúc xắc, một lưới 10 hàng, mỗi hàng 10 ô vuông, và mỗi người chơi một cái bút chì. Gieo hai con xúc xắc. Một con cho số hàng và con kia cho số ô vuông trong mỗi hàng. Vẽ hình chữ nhật đó lên lưới, ở chỗ chưa có ô vuông nào được dùng, và viết diện tích của nó vào bên trong. Nếu không còn chỗ cho một hình chữ nhật cỡ đó, bạn mất lượt. Khi không người chơi nào vẽ được nữa, mỗi người chơi cộng diện tích các hình chữ nhật của mình. Tổng lớn hơn thì thắng. @fig:csq-game cho thấy một ván chơi sau bốn lượt.

::: figure fig:csq-game {fig=s3-csq-game width=0.6}
Lấp đầy lưới sau bốn lượt: Lan đã vẽ 3 nhân 4 và 2 nhân 5, còn Ben đã vẽ 6 nhân 1 và 4 nhân 4.
:::

::: check chk:csq-split
1. Một hình được ghép từ một hình chữ nhật 3 hàng, mỗi hàng 4 ô vuông, và một hình chữ nhật 2 hàng, mỗi hàng 2 ô vuông. Tìm diện tích của nó.
2. Tìm diện tích của một hình chữ nhật có 3 hàng, mỗi hàng 12 ô vuông. Hãy tách nó thành chục và đơn vị.
3. Trong trò chơi, Ben gieo được 5 và 6. Bạn ấy viết diện tích nào vào hình chữ nhật?
:::
