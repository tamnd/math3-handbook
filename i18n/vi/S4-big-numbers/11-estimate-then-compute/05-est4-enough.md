---
title: Có đủ không?
source: content/S4-big-numbers/11-estimate-then-compute/05-est4-enough.md
source_hash: "ced6a67a"
translator: agent
reviewed_by: ""
---

Đôi khi bạn không cần đáp án chính xác. Bạn cần biết có đủ tiền, đủ ghế hay đủ thời gian không. Khi đó bạn có thể cố ý làm tròn, làm tròn lên hoặc làm tròn xuống.

## Thừa và thiếu

Một ước lượng lớn hơn đáp án chính xác là một **ước lượng thừa**. Một ước lượng nhỏ hơn đáp án chính xác là một **ước lượng thiếu**.

Hãy nhìn @fig:est4-round-up. Để ước lượng $46 \times 25$, bạn có thể làm tròn lên cả hai số, thành 50 và 30. Hình chữ nhật 46 nhân 25 nằm gọn trong hình chữ nhật 50 nhân 30. Vậy $50 \times 30 = 1500$ là một ước lượng thừa. Bạn cũng có thể làm tròn xuống cả hai số, thành 40 và 20. Hình chữ nhật 40 nhân 20 nằm gọn trong hình chữ nhật 46 nhân 25. Vậy $40 \times 20 = 800$ là một ước lượng thiếu.

::: figure fig:est4-round-up {fig=s4-est4-round-up width=0.9}
Hai cách làm tròn $46 \times 25$. (a) Làm tròn lên cả hai số: hình chữ nhật 46 nhân 25 nằm gọn trong hình chữ nhật 50 nhân 30, nên 1500 là thừa. (b) Làm tròn xuống cả hai số: hình chữ nhật 40 nhân 20 nằm gọn trong hình chữ nhật 46 nhân 25, nên 800 là thiếu.
:::

::: proposition prop:est4-up-down (Làm tròn lên thì thừa, làm tròn xuống thì thiếu)
Làm tròn lên mọi số của một tổng hoặc một tích. Khi đó ước lượng là một ước lượng thừa, hoặc nó đúng bằng đáp án. Làm tròn xuống mọi số. Khi đó ước lượng là một ước lượng thiếu, hoặc nó đúng bằng đáp án.
:::

::: proof (Vì sao lại như vậy)
Với một tổng, mỗi số tròn lớn hơn hoặc bằng số mà nó thay thế. Vậy tổng các số tròn lớn hơn hoặc bằng tổng chính xác. Với một tích, hãy dùng @prop:est4-between: nếu cả hai thừa số lớn lên thì tích lớn lên. Làm tròn xuống cũng như vậy, với các số nhỏ hơn.
:::

Khi bạn làm tròn lên một số và làm tròn xuống số kia, như trong $50 \times 20$, bạn không thể biết ngay ước lượng là thừa hay thiếu.

## Đủ tiền, đủ ghế

Hãy nhìn @fig:est4-enough. Hình cho thấy hai câu hỏi.

::: figure fig:est4-enough {fig=s4-est4-enough width=0.95}
(a) 19 vé, mỗi vé 48, có giá ít hơn $20 \times 50 = 1000$, nên 1000 là đủ tiền. (b) 7 lớp, mỗi lớp 62 bạn, là nhiều hơn $7 \times 60 = 420$ bạn, nên 400 ghế là không đủ.
:::

::: example ex:est4-enough (Đủ hay không đủ)
(a) Một lớp muốn mua 19 vé xem biểu diễn. Mỗi vé giá 48. Lớp có 1000. Như vậy có đủ không? (b) 7 lớp, mỗi lớp 62 bạn, đến hội trường. Hội trường có 400 ghế. Có đủ ghế không?

*Đáp án.* (a) Làm tròn lên cả hai số: $20 \times 50 = 1000$. Đó là một ước lượng thừa, nên tiền vé nhiều nhất là 1000. Tiền là đủ. Tiền vé chính xác là $19 \times 48 = 912$. (b) Làm tròn xuống 62: $7 \times 60 = 420$. Đó là một ước lượng thiếu, nên có ít nhất 420 bạn. Số đó lớn hơn 400, nên ghế không đủ. Số chính xác là $7 \times 62 = 434$.
:::

Để chỉ ra rằng bạn có đủ, hãy dùng một ước lượng thừa của số bạn cần. Để chỉ ra rằng bạn không có đủ, hãy dùng một ước lượng thiếu của số bạn cần.

## Hai bước, một ước lượng

Nhiều bài toán có nhiều hơn một bước, như ở S3, Chương 11. Bạn có thể ước lượng từng bước rồi gộp các ước lượng lại. Để chỉ ra rằng có đủ, hãy làm tròn lên mọi số.

Một lớp lên kế hoạch cho một chuyến tham quan. Tiền xe buýt là 1850. Lớp có 28 bạn, và một vé vào bảo tàng giá 45. Lớp có 3500. Như vậy có đủ không? @fig:est4-trip cho thấy chi phí.

::: figure fig:est4-trip {fig=s4-est4-trip width=0.85}
Chi phí của chuyến tham quan. Khi làm tròn lên, tiền xe buýt là 1900 và tiền vé là $30 \times 50 = 1500$, nên chuyến đi tốn nhiều nhất là 3400. Chi phí chính xác là $1850 + 1260 = 3110$. Cả hai thanh đều kết thúc trước 3500.
:::

Làm tròn lên tiền xe buýt thành 1900. Làm tròn lên 28 thành 30 và 45 thành 50, nên tiền vé nhiều nhất là $30 \times 50 = 1500$. Chuyến đi tốn nhiều nhất là $1900 + 1500 = 3400$, và 3400 nhỏ hơn 3500. Vậy tiền là đủ, và bạn không cần chi phí chính xác. Chi phí chính xác là $1850 + 28 \times 45 = 1850 + 1260 = 3110$.

Nếu lớp chỉ có 3300, thì ước lượng thừa 3400 không giúp quyết định được. Khi đó bạn cần một ước lượng gần hơn hoặc chi phí chính xác. Ở đây chi phí chính xác 3110 cho thấy 3300 cũng đủ.

::: pitfall pit:est4-wrong-round (Làm tròn sai chiều)
Ben hỏi 500 có đủ mua 12 cuốn sách, mỗi cuốn 43, không. Bạn ấy làm tròn xuống 43 thành 40: $12 \times 40 = 480$, và 480 nhỏ hơn 500. Vậy bạn ấy nói “đủ”. Nhưng 480 là một ước lượng thiếu, nên số tiền có thể nhiều hơn 500. Thật ra $12 \times 43 = 516$, và 500 là không đủ.
:::

::: check chk:est4-enough
1. $30 \times 70 = 2100$ là ước lượng thừa hay ước lượng thiếu của $27 \times 68$?
2. Mỗi hộp nước trái cây giá 39. 400 có đủ mua 9 hộp nước trái cây không?
3. Một xe buýt có 52 chỗ ngồi. 6 xe buýt có đủ chở 290 bạn không?
:::
