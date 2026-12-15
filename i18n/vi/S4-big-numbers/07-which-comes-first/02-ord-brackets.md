---
title: Trong ngoặc làm trước
source: content/S4-big-numbers/07-which-comes-first/02-ord-brackets.md
source_hash: "c6718180"
translator: agent
reviewed_by: ""
---

Đôi khi ta muốn cộng trước. Khi đó ta cần một cách để nói điều này. Cách đó là dấu ngoặc.

## Hạt xâu trên dây

Kim làm 4 chiếc vòng tay. Mỗi chiếc vòng tay có 5 hạt đỏ và 3 hạt trắng. Bạn ấy dùng bao nhiêu hạt?

Mỗi chiếc vòng tay có $5 + 3 = 8$ hạt, và có 4 chiếc vòng tay. Vậy Kim dùng $8 \times 4 = 32$ hạt. Ở đây tổng $5 + 3$ phải được tính trước. Nếu ta viết $5 + 3 \times 4$, quy tắc của @prop:ord-times-first nói rằng ta nhân trước, và ta được 17. Đó là số sai.

Vì vậy ta đặt tổng vào trong dấu ngoặc: $(5 + 3) \times 4$. **Dấu ngoặc** là hai dấu cong ( và ). Chúng giữ một phần của biểu thức lại với nhau, và phần đó được tính trước:
$$(5 + 3) \times 4 = 8 \times 4 = 32.$$

@fig:s4-ord-bracket-arrays (a) cho thấy các hạt của Kim. Mỗi hàng là một chiếc vòng tay, với 5 chấm tô kín và 3 vòng tròn rỗng. Hình có 4 hàng, mỗi hàng 8.

::: figure fig:s4-ord-bracket-arrays {fig=s4-ord-bracket-arrays width=1}
Dấu ngoặc qua hình vẽ. (a) 4 hàng, mỗi hàng có 5 chấm tô kín và 3 vòng tròn rỗng: $(5 + 3) \times 4 = 32$. (b) 3 hàng, mỗi hàng có 4 chấm tô kín và 5 vòng tròn rỗng: $3 \times (4 + 5) = 27$.
:::

Dấu ngoặc có thể đứng đầu hoặc đứng cuối biểu thức. Trong @fig:s4-ord-bracket-arrays (b), có 3 hàng, và mỗi hàng có 4 chấm tô kín và 5 vòng tròn rỗng. Mỗi hàng có $4 + 5 = 9$, nên hình có
$$3 \times (4 + 5) = 3 \times 9 = 27.$$
Không có dấu ngoặc, $3 \times 4 + 5 = 12 + 5 = 17$. Đó là một số khác, và nó kể một câu chuyện khác: 3 hàng, mỗi hàng 4, và thêm 5.

::: example ex:ord-with-without (Có và không có dấu ngoặc)
Tìm giá trị của mỗi cặp biểu thức. So sánh hai giá trị.

1. $2 \times 6 + 4$ và $2 \times (6 + 4)$
2. $20 - 8 + 2$ và $20 - (8 + 2)$
3. $24 \div 6 - 2$ và $24 \div (6 - 2)$

*Đáp án.*

1. $2 \times 6 + 4 = 12 + 4 = 16$. Có dấu ngoặc, $2 \times (6 + 4) = 2 \times 10 = 20$.
2. $20 - 8 + 2 = 12 + 2 = 14$. Có dấu ngoặc, $20 - (8 + 2) = 20 - 10 = 10$.
3. $24 \div 6 - 2 = 4 - 2 = 2$. Có dấu ngoặc, $24 \div (6 - 2) = 24 \div 4 = 6$.

Trong mỗi cặp, dấu ngoặc làm thay đổi giá trị.
:::

## Từng bước một

Một biểu thức dài có thể có cả dấu ngoặc lẫn các tích. Hãy tính trong ngoặc trước. Rồi làm các phép nhân và các phép chia. Rồi cộng và trừ. @fig:s4-ord-steps cho thấy các bước của $30 - (2 + 4) \times 3$. Trong mỗi dòng, khung chữ nhật cho thấy phần mà bạn tính tiếp theo.

::: figure fig:s4-ord-steps {fig=s4-ord-steps width=0.65}
Các bước của $30 - (2 + 4) \times 3$. Khung chữ nhật trong mỗi dòng cho thấy phần mà bạn tính tiếp theo: trước hết là trong ngoặc, rồi đến phép nhân, rồi đến phép trừ. Giá trị là 12.
:::

::: example ex:ord-long (Dấu ngoặc và một tích)
Tìm giá trị của $(7 - 2) \times 4 + 6$ và của $50 - 3 \times (9 + 1)$.

*Đáp án.* Trong ngoặc trước, rồi đến phép nhân, rồi đến phép cộng:
$$(7 - 2) \times 4 + 6 = 5 \times 4 + 6 = 20 + 6 = 26.$$
Ở biểu thức thứ hai, trong ngoặc làm trước, rồi đến phép nhân:
$$50 - 3 \times (9 + 1) = 50 - 3 \times 10 = 50 - 30 = 20.$$
:::

Những dấu ngoặc không làm thay đổi thứ tự thì không sai. $5 + (3 \times 4)$ bằng 17, giống như $5 + 3 \times 4$. Những dấu ngoặc như vậy có thể giúp người đọc.

::: pitfall pit:ord-lost-brackets (Giữ dấu ngoặc cho đến khi tính xong phần trong ngoặc)
Lan tính $2 \times (6 + 4)$ như sau: $2 \times 6 + 4 = 12 + 4 = 16$. Bạn ấy đã bỏ dấu ngoặc đi trước khi tính tổng ở bên trong. Không có dấu ngoặc, biểu thức có một nghĩa mới. Hãy tính phần bên trong trước, $6 + 4 = 10$. Chỉ khi đó dấu ngoặc mới được bỏ đi: $2 \times 10 = 20$.
:::

::: check chk:ord-brackets
1. Tìm giá trị của $(6 + 4) \times 5$ và của $6 + 4 \times 5$.
2. Tìm giá trị của $3 \times (4 + 5)$.
3. Đặt dấu ngoặc vào $2 + 3 \times 4$ để giá trị bằng 20.
:::
