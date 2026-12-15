---
title: Một biểu thức, một giá trị
source: content/S4-big-numbers/07-which-comes-first/01-ord-one-value.md
source_hash: "817fdca8"
translator: agent
reviewed_by: ""
---

Một dòng gồm các số và các dấu, như $5 + 3 \times 4$, là một *biểu thức*. Số mà bạn nhận được khi tính nó là *giá trị* của nó. Trong mục này bạn thấy vì sao một biểu thức cần có một giá trị, và dấu nào được tính trước.

## Hai con đường, hai đáp số

Lan và Kim đã tính $5 + 3 \times 4$ theo hai cách. @fig:s4-ord-two-paths cho thấy hai cách đó dưới dạng các máy số.

::: figure fig:s4-ord-two-paths {fig=s4-ord-two-paths width=1}
Hai cách tính $5 + 3 \times 4$. (a) Lan cộng trước: $5 + 3 = 8$, rồi $8 \times 4 = 32$. (b) Kim nhân trước: $3 \times 4 = 12$, rồi $12 + 5 = 17$.
:::

Hai con đường dùng cùng những chiếc máy nhưng theo thứ tự khác nhau, nên các đáp số khác nhau. Một phép tính viết trên giấy phải có cùng một nghĩa với mọi người đọc. Nếu Ben viết $5 + 3 \times 4$ trong một lá thư, bạn của Ben phải nhận được đúng số mà Ben nghĩ tới. Vì vậy mọi người thống nhất với nhau về một thứ tự. Quy ước đó nói rằng con đường của Kim là con đường đúng.

## Một tích là một số lượng

Vì sao quy ước lại chọn con đường của Kim? Hãy nhìn lại @fig:s4-ord-opening. Dấu $\times$ trong $3 \times 4$ nối 3 với 4. Nó nói “3 gói, mỗi gói 4”. 3 gói đó là một số lượng hình dán, 12 hình dán. Rồi Ben cộng 5 hình dán lẻ của mình vào số lượng này. Vì vậy ta tính tích trước, rồi mới cộng:
$$5 + 3 \times 4 = 5 + 12 = 17.$$

Con đường của Lan cộng 3 vào 5 trước. Nhưng 3 không phải là số hình dán. Đó là số gói. Lan cộng 3 gói với 5 hình dán lẻ, và điều đó không có nghĩa.

Phép chia cũng vậy. Trong $20 - 12 \div 3$, phần $12 \div 3$ là một số lượng: 12 chia đều cho 3 là 4. Vậy $20 - 12 \div 3 = 20 - 4 = 16$.

::: proposition prop:ord-times-first (Nhân và chia trước)
Trong một biểu thức không có dấu ngoặc, hãy làm mỗi phép nhân và mỗi phép chia trước. Rồi mới cộng và trừ.
:::

::: proof (Vì sao lại như vậy)
Quy tắc này là một quy ước, nên ta không chứng minh nó. Nhưng nó có một lý do tốt. Một tích như $3 \times 4$ chỉ các nhóm bằng nhau, 3 nhóm, mỗi nhóm 4. Trong một câu chuyện, các nhóm tạo thành một số lượng, như 3 gói hình dán trong @fig:s4-ord-opening tạo thành 12 hình dán. Vì vậy ta tìm số lượng đó trước, rồi mới cộng nó với các số khác hoặc bớt nó đi. Một thương như $12 \div 3$ cũng là một số lượng: số lượng của một phần.
:::

## Nhiều hơn một tích

Một biểu thức có thể có hai tích. Khi đó bạn tính từng tích, và cộng sau cùng.

::: example ex:ord-eggs (Trứng trong hộp và trên khay)
Một hộp có 2 hàng, mỗi hàng 6 quả trứng. Một khay có 3 hàng, mỗi hàng 4 quả trứng. Hãy viết một biểu thức cho số quả trứng, và tìm giá trị của nó.

*Đáp án.* Hộp có $2 \times 6$ quả trứng, và khay có $3 \times 4$ quả trứng. Vậy số quả trứng là $2 \times 6 + 3 \times 4$. Hãy tính cả hai tích trước: $2 \times 6 + 3 \times 4 = 12 + 12 = 24$.
:::

::: example ex:ord-mixed (Tích và thương)
Tìm giá trị của mỗi biểu thức.

1. $40 - 8 \times 3$
2. $9 + 18 \div 2$
3. $6 \times 3 - 20 \div 4$

*Đáp án.*

1. Nhân trước: $40 - 8 \times 3 = 40 - 24 = 16$.
2. Chia trước: $9 + 18 \div 2 = 9 + 9 = 18$.
3. Tính cả hai trước: $6 \times 3 - 20 \div 4 = 18 - 5 = 13$.
:::

::: pitfall pit:ord-left-to-right (Không phải lúc nào cũng từ trái sang phải)
Ben tính $7 + 6 \times 5$ như sau: $7 + 6 = 13$, và $13 \times 5 = 65$. Bạn ấy đọc các dấu từ trái sang phải, như khi đọc chữ. Nhưng dấu $\times$ nối 6 và 5 thành một số lượng, nên nó được tính trước. Giá trị là $7 + 30 = 37$. Trước khi bắt đầu, hãy nhìn cả biểu thức. Hãy tìm mỗi dấu $\times$ và mỗi dấu $\div$ trước.
:::

Để không bị lạc, hãy viết mỗi bước sau một dấu $=$ mới, như trong $40 - 8 \times 3 = 40 - 24 = 16$. Số cuối cùng là giá trị.

::: check chk:ord-one-value
1. Tìm giá trị của $4 + 5 \times 2$ và của $30 - 4 \times 5$.
2. Tìm giá trị của $3 \times 3 + 4 \times 4$.
3. Lan nói $10 + 10 \div 2 = 10$. Bạn ấy có đúng không? Hãy nói vì sao.
:::
