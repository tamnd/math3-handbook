---
title: Một bài toán trong một biểu thức
source: content/S4-big-numbers/07-which-comes-first/04-ord-stories.md
source_hash: "8d438e08"
translator: agent
reviewed_by: ""
---

Ở S3, Chương 11, bạn đã giải các bài toán hai bước. Bạn viết một phép tính cho mỗi bước. Bây giờ bạn có thể viết cả hai bước trong một biểu thức. Thứ tự thực hiện phép tính cho người đọc biết bước nào làm trước.

## Khi bạn không cần dấu ngoặc

Lan có một tờ tiền 50. Bạn ấy mua 3 quyển vở, mỗi quyển giá 8. Bạn ấy nhận được bao nhiêu tiền thừa? @fig:s4-ord-change-bar cho thấy bài toán dưới dạng một sơ đồ đoạn thẳng.

::: figure fig:s4-ord-change-bar {fig=s4-ord-change-bar width=0.85}
Tờ tiền 50 của Lan dưới dạng một đoạn thẳng. Ba phần, mỗi phần 8, là các quyển vở. Phần có dấu chấm hỏi là tiền thừa của bạn ấy.
:::

Bước thứ nhất là số tiền mua vở, $3 \times 8$. Bước thứ hai lấy 50 trừ đi số tiền này. Trong một biểu thức:
$$50 - 3 \times 8 = 50 - 24 = 26.$$
Lan nhận được 26 tiền thừa. Ở đây ta không cần dấu ngoặc. Theo thứ tự thực hiện phép tính, tích được tính trước, và đó chính là bước thứ nhất của bài toán.

## Khi bạn cần dấu ngoặc

Kim có 15 hạt đỏ và 9 hạt xanh. Bạn ấy chia đều tất cả các hạt cho 4 người bạn. Mỗi người bạn nhận được bao nhiêu hạt? @fig:s4-ord-share-bar cho thấy bài toán.

::: figure fig:s4-ord-share-bar {fig=s4-ord-share-bar width=0.85}
Các hạt của Kim dưới dạng hai đoạn thẳng dài bằng nhau. Đoạn thẳng trên có một phần 15 và một phần 9. Đoạn thẳng dưới có 4 phần bằng nhau, mỗi người bạn một phần.
:::

Bước thứ nhất là tổng, $15 + 9 = 24$. Bước thứ hai chia đều tổng đó: $24 \div 4 = 6$. Ở đây bước thứ nhất là một tổng, và một tổng không tự được tính trước. Vì vậy ta đặt nó vào trong dấu ngoặc:
$$(15 + 9) \div 4 = 24 \div 4 = 6.$$
Mỗi người bạn nhận được 6 hạt.

::: pitfall pit:ord-forgot-brackets (Thiếu một cặp dấu ngoặc)
Ben viết bài toán của Kim thành $15 + 9 \div 4$. Theo thứ tự thực hiện phép tính, biểu thức này chia 9 cho 4 trước, rồi mới cộng 15. Nhưng Kim chia đều cả 24 hạt, chứ không chỉ các hạt xanh. Hãy tự hỏi bước nào làm trước trong bài toán.
:::

## Cách viết một bài toán thành một biểu thức

1. Tìm bước thứ nhất của bài toán, và viết nó ra.
2. Viết bước thứ hai bao quanh nó.
3. Nếu bước thứ nhất là $+$ hoặc $-$, và bước thứ hai là $\times$ hoặc $\div$, hãy đặt bước thứ nhất vào trong dấu ngoặc.
4. Tìm giá trị, và thử lại bằng bài toán.

::: example ex:ord-shop (Hai loại đồ vật)
Ben mua 2 cây bút, mỗi cây giá 5, và 3 cây thước, mỗi cây giá 10. Bạn ấy trả bằng một tờ tiền 50. Hãy viết một biểu thức cho số tiền thừa của bạn ấy.

*Đáp án.* Các cây bút giá $2 \times 5$, và các cây thước giá $3 \times 10$. Để lấy 50 trừ đi toàn bộ số tiền, số tiền đó được đặt trong dấu ngoặc:
$$50 - (2 \times 5 + 3 \times 10) = 50 - (10 + 30) = 50 - 40 = 10.$$
Ben nhận được 10 tiền thừa. Theo @prop:ord-take-two, bạn cũng có thể viết $50 - 2 \times 5 - 3 \times 10 = 50 - 10 - 30 = 10$.
:::

## Từ một biểu thức đến một bài toán

Bạn cũng có thể đi theo chiều ngược lại. Với $(6 + 4) \times 3$, một bài toán có thể là: “3 cái kệ, mỗi kệ có 6 cái cốc đỏ và 4 cái cốc xanh. Có bao nhiêu cái cốc?” Giá trị là 30.

::: example ex:ord-which-story (Bài toán nào?)
Bài toán nào khớp với $4 \times 5 + 2$, và bài toán nào khớp với $4 \times (5 + 2)$?

- Bài toán A: 4 bạn nhỏ, mỗi bạn có 5 cái kẹo và 2 quả táo. Các bạn có bao nhiêu thứ?
- Bài toán B: 4 bạn nhỏ, mỗi bạn có 5 cái kẹo. Cô giáo của các bạn có thêm 2 cái kẹo. Có bao nhiêu cái kẹo?

*Đáp án.* Trong bài toán B, 2 cái kẹo của cô giáo được cộng một lần, ở cuối. Vậy bài toán B là $4 \times 5 + 2 = 22$. Trong bài toán A, mỗi bạn có $5 + 2 = 7$ thứ, nên bài toán A là $4 \times (5 + 2) = 28$.
:::

::: check chk:ord-stories
1. Một hộp có 6 hàng, mỗi hàng 5 quả trứng. Ben làm vỡ 4 quả trứng. Hãy viết một biểu thức cho số quả trứng không bị vỡ, và tìm giá trị của nó.
2. Lan đọc 12 trang vào thứ Hai và 8 trang vào thứ Ba. Bạn ấy làm như vậy trong 3 tuần. Hãy viết một biểu thức cho số trang, và tìm giá trị của nó.
3. Hãy kể một bài toán cho $(20 - 2) \div 3$.
:::
