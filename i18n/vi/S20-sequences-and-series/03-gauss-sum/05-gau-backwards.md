---
title: "Từ tổng quay về số số hạng"
source: content/S20-sequences-and-series/03-gauss-sum/05-gau-backwards.md
source_hash: "62bf8cca"
translator: agent
reviewed_by: ""
---

Cho đến giờ, ta biết số số hạng và tìm tổng. Thường thì câu hỏi đi theo chiều ngược lại. Ta cần bao nhiêu số hạng của $1 + 2 + 3 + \dots$ để vượt qua 1000? Có bao nhiêu người đã bắt tay nhau, nếu có 66 cái bắt tay? Tổng của một cấp số cộng là một biểu thức bậc hai theo $n$, nên các câu hỏi này dẫn tới một [[quadratic-equation|phương trình bậc hai]] với ẩn $n$.

## Giải tìm số số hạng

::: example ex:gau-reach (Vượt qua 1000)
Ta phải cộng bao nhiêu số hạng của $1 + 2 + 3 + \dots$ để được ít nhất 1000?

Ta cần $\frac{n(n + 1)}{2} \ge 1000$, nên $n^2 + n - 2000 \ge 0$. Phương trình $n^2 + n - 2000 = 0$ có nghiệm dương
$$ n = \frac{-1 + \sqrt{1 + 8000}}{2} = \frac{-1 + \sqrt{8001}}{2} \approx 44.2, $$
theo [[quadratic-formula|công thức nghiệm]]. Các tổng tăng theo $n$, nên số tự nhiên đầu tiên lớn hơn nghiệm là đáp số: $n = 45$. Kiểm tra: $T_{44} = 990$ quá nhỏ và $T_{45} = 1035$ đủ lớn.
:::

::: example ex:gau-exact (Một tổng có giá trị đã biết)
Bao nhiêu số hạng của $3 + 7 + 11 + \dots$ có tổng 820?

Ở đây $a_1 = 3$ và $d = 4$, nên theo @thm:gau-sum
$$ S_n = \frac{n\left(6 + 4(n - 1)\right)}{2} = n(2n + 1). $$
Ta giải $2n^2 + n - 820 = 0$. Biệt thức là $1 + 8 \cdot 820 = 6561 = 81^2$, nên $n = \frac{-1 \pm 81}{4}$, tức là 20 hoặc $-20.5$. Số số hạng là một số tự nhiên lớn hơn hoặc bằng 1, nên $n = 20$. Kiểm tra: $a_{20} = 3 + 19 \cdot 4 = 79$ và $\frac{20(3 + 79)}{2} = 820$.
:::

::: pitfall pit:gau-roots (Không phải nghiệm nào cũng là đáp số)
Một nghiệm của phương trình chỉ trả lời câu hỏi nếu nó là một số tự nhiên $n \ge 1$, và chỉ khi các số hạng có nghĩa. Nếu $1 + 2 + \dots + n = 100$ thì $n^2 + n - 200 = 0$. Biệt thức 801 của nó không phải là số chính phương, nên không có số tự nhiên $n$ nào cho tổng 100. Các tổng nhảy từ $T_{13} = 91$ lên $T_{14} = 105$.
:::

::: example ex:gau-logs (Một đống gỗ)
Kenji xếp 200 khúc gỗ thành một đống. Hàng dưới cùng có 20 khúc gỗ, và mỗi hàng có ít hơn hàng ngay dưới nó một khúc gỗ, như trong @fig:gau-logs. Đống gỗ có bao nhiêu hàng?

Các hàng tạo thành một cấp số cộng với $a_1 = 20$ và $d = -1$, nên
$$ S_n = \frac{n\left(40 - (n - 1)\right)}{2} = \frac{n(41 - n)}{2}. $$
Từ $S_n = 200$ ta được $n^2 - 41n + 400 = 0$, nên $(n - 16)(n - 25) = 0$. Cả hai nghiệm đều là số tự nhiên dương. Nhưng một đống gỗ 25 hàng cần $20 - 24 = -4$ khúc gỗ ở hàng trên cùng, và điều này không thể xảy ra. Vậy đống gỗ có 16 hàng, và hàng trên cùng có $20 - 15 = 5$ khúc gỗ.
:::

::: figure fig:gau-logs {fig=s20-gau-logs width=0.7}
Một đống gỗ nhỏ hơn cùng loại: 8 khúc gỗ ở hàng dưới cùng và mỗi hàng phía trên ít hơn một khúc gỗ. 4 hàng của nó chứa $8 + 7 + 6 + 5 = \frac{4(8 + 5)}{2} = 26$ khúc gỗ.
:::

## Các cái bắt tay

Mỗi người trong một căn phòng bắt tay đúng một lần với mỗi người khác. Có bao nhiêu cái bắt tay? @fig:gau-handshakes (a) biểu diễn 6 người bằng các điểm trên một đường tròn, và mỗi cái bắt tay bằng một đoạn thẳng nối hai điểm.

::: figure fig:gau-handshakes {fig=s20-gau-handshakes width=0.9}
(a) Sáu người và 15 cái bắt tay giữa họ, với $5 + 4 + 3 + 2 + 1 = 15$. (b) 6 cạnh và 9 đường chéo của một lục giác. Các đường chéo là các cái bắt tay của (a) trừ đi 6 cạnh.
:::

::: proposition prop:gau-handshakes (Các cái bắt tay)
Nếu mỗi người trong $n$ người bắt tay đúng một lần với mỗi người khác, thì có $\frac{n(n - 1)}{2}$ cái bắt tay.
:::

::: proof
Xếp mọi người thành một hàng. Người thứ nhất bắt tay với $n - 1$ người đứng sau cô ấy. Người thứ hai bắt tay với $n - 2$ người đứng sau anh ấy, và cứ thế. Người cuối cùng không có ai đứng sau. Cách này đếm mỗi cái bắt tay một lần, theo người đứng trước trong hàng. Vậy số cái bắt tay là $(n - 1) + (n - 2) + \dots + 1 + 0 = T_{n - 1} = \frac{(n - 1)n}{2}$.
:::

Có một chứng minh thứ hai. Mỗi người trong $n$ người bắt $n - 1$ bàn tay, tổng cộng là $n(n - 1)$. Nhưng cách này đếm mỗi cái bắt tay hai lần, một lần cho mỗi người trong hai người của nó.

Nếu có 66 cái bắt tay thì $n(n - 1) = 132$. Phương trình $n^2 - n - 132 = 0$ phân tích thành $(n - 12)(n + 11) = 0$, nên có 12 người.

## Đường chéo của một đa giác

Một [[diagonal|đường chéo]] của một [[polygon|đa giác]] nối hai đỉnh không kề nhau. Trong @fig:gau-handshakes (b), các đoạn thẳng nối 6 đỉnh của một lục giác là 15 cái bắt tay của (a). Sáu đoạn trong số đó là cạnh, nên lục giác có $15 - 6 = 9$ đường chéo. Tương tự, một đa giác có $n$ đỉnh có
$$ \frac{n(n - 1)}{2} - n = \frac{n(n - 3)}{2} $$
đường chéo. Đa giác nào có 35 đường chéo? Từ $n(n - 3) = 70$ ta được $n^2 - 3n - 70 = 0$, nên $(n - 10)(n + 7) = 0$ và $n = 10$.

::: check chk:gau-backwards
1. Ta phải cộng bao nhiêu số hạng của $1 + 2 + 3 + \dots$ để được ít nhất 500?
2. Bao nhiêu số hạng của $5 + 7 + 9 + \dots$ có tổng 192?
3. Ở một bữa tiệc có 45 cái bắt tay. Có bao nhiêu người?
4. Có đa giác nào có 30 đường chéo không?
:::
