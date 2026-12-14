---
title: Ẩn ở cả hai đĩa cân
source: content/S11-expressions-and-equations/07-both-sides/01-unknowns-on-both-pans.md
source_hash: "43e5c7f0"
translator: agent
reviewed_by: ""
---

Ta hãy giải câu đố của Mia bằng cân đĩa trong @fig:bot-opening. Gọi số viên bi trong một túi là $x$. Đĩa cân bên trái chứa $3x + 4$ viên bi và đĩa cân bên phải chứa $x + 10$ viên bi. Cân thăng bằng, nên phương trình là

$$
3x + 4 = x + 10.
$$

Ẩn nằm ở cả hai vế. Ta không thể làm ngược lần lượt từng phép tính, vì vế phải cũng thay đổi khi $x$ thay đổi. Nhưng một cân đĩa đang thăng bằng vẫn thăng bằng khi ta lấy cùng một thứ ra khỏi cả hai đĩa cân. Vì vậy ta lấy một túi ra khỏi mỗi đĩa cân, như trong @fig:bot-take-x.

::: figure fig:bot-take-x {fig=s11-bot-take-x width=1.0}
Lấy một túi ra khỏi mỗi đĩa cân. Trong (a), các túi bị gạch bỏ được lấy đi. Trong (b), đĩa cân bên trái chứa $2x + 4$, đĩa cân bên phải chứa $10$, và cân vẫn thăng bằng.
:::

Bây giờ các túi chỉ còn ở đĩa cân bên trái. Phương trình $2x + 4 = 10$ là một phương trình như ở Chương 6. Lấy 4 viên bi ra khỏi mỗi đĩa cân, như trong @fig:bot-take-units.

::: figure fig:bot-take-units {fig=s11-bot-take-units width=1.0}
Lấy 4 viên bi ra khỏi mỗi đĩa cân. Trong (a), các ô vuông bị gạch bỏ được lấy đi. Trong (b), hai túi cân bằng với 6 viên bi, nên $2x = 6$.
:::

Hai túi cân bằng với 6 viên bi, nên một túi cân bằng với một nửa số bi đó. Chia đôi cả hai đĩa cân, như trong @fig:bot-halve.

::: figure fig:bot-halve {fig=s11-bot-halve width=1.0}
Giữ lại một nửa của mỗi đĩa cân. Một túi cân bằng với 3 viên bi, nên $x = 3$.
:::

Vậy mỗi túi chứa 3 viên bi. Ta thử lại đáp số với cân đĩa ban đầu. Với $x = 3$, đĩa cân bên trái chứa $3 \cdot 3 + 4 = 13$ viên bi, và đĩa cân bên phải chứa $3 + 10 = 13$ viên bi. Cân thăng bằng. Với một số khác, cân bị nghiêng. @fig:bot-check cho thấy các đĩa cân với $x = 2$ và với $x = 3$.

::: figure fig:bot-check {fig=s11-bot-check width=1.0}
Mỗi túi được vẽ bằng các viên bi bên trong. Trong (a), mỗi túi chứa 2 viên bi: hai đĩa cân chứa 10 và 12 viên, và cân bị nghiêng. Trong (b), mỗi túi chứa 3 viên bi: cả hai đĩa cân đều chứa 13 viên, và cân thăng bằng.
:::

## Phương pháp cân bằng

Ta viết mỗi bước biến đổi trên cân đĩa thành một dòng ký hiệu. Tên của bước biến đổi ghi ở bên phải.

$$
\begin{aligned} 3x + 4 &= x + 10 && \text{phương trình ban đầu} \\ 2x + 4 &= 10 && \text{lấy } x \text{ ra khỏi cả hai vế} \\ 2x &= 6 && \text{lấy 4 ra khỏi cả hai vế} \\ x &= 3 && \text{chia cả hai vế cho 2} \end{aligned}
$$

Mỗi bước là một bước biến đổi của Chương 5, làm trên cả hai vế. Một bước biến đổi trên cả hai vế biến phương trình thành một [[equivalent-equations|phương trình tương đương]], có cùng [[solution-set|tập nghiệm]]. Vì vậy dòng cuối cho nghiệm của dòng đầu.

Bước thứ nhất là bước mới. Ở Chương 5, ta cộng thêm hoặc bớt đi một số. Ở đây ta bớt đi [[term|hạng tử]] $x$, mà ta không biết giá trị. Bước này cũng an toàn. Với mỗi số $x$, cả hai vế đều mất đi cùng một lượng, nên một phương trình đúng vẫn đúng và một phương trình sai vẫn sai.

::: algorithm alg:bot-balance (Phương pháp cân bằng)
Để giải một phương trình có ẩn ở cả hai vế:

1. Tìm vế có ít ẩn hơn. Lấy đúng chừng đó ẩn ra khỏi cả hai vế.
2. Lấy các đơn vị đứng cạnh ẩn ra khỏi cả hai vế, hoặc cộng chúng vào cả hai vế.
3. Chia cả hai vế cho số ẩn còn lại.
4. Thử lại: thay đáp số vào từng vế của phương trình ban đầu.
:::

Ta lấy đi số ẩn nhỏ hơn. Khi đó các ẩn còn lại nằm ở một vế, và số ẩn đó lớn hơn không.

::: example ex:bot-five-two (Năm túi so với hai túi)
Giải phương trình $5x + 1 = 2x + 7$.

Bước 1. Vế phải có ít ẩn hơn. Lấy $2x$ ra khỏi cả hai vế: $3x + 1 = 7$.

Bước 2. Lấy 1 ra khỏi cả hai vế: $3x = 6$.

Bước 3. Chia cả hai vế cho 3: $x = 2$.

Bước 4. Thử lại: $5 \cdot 2 + 1 = 11$ và $2 \cdot 2 + 7 = 11$. Cả hai vế đều bằng 11, nên $x = 2$ là nghiệm.
:::

Các ẩn cũng có thể dồn về vế phải. Điều đó không sao cả: phương trình $6 = 2x$ có cùng nghĩa với $2x = 6$.

::: example ex:bot-right-side (Các ẩn dồn về vế phải)
Giải phương trình $x + 9 = 4x$.

Bước 1. Vế trái có ít ẩn hơn. Lấy $x$ ra khỏi cả hai vế: $9 = 3x$.

Bước 2. Không có đơn vị nào đứng cạnh $3x$, nên không có gì để lấy đi.

Bước 3. Chia cả hai vế cho 3: $3 = x$, tức là $x = 3$.

Bước 4. Thử lại: $3 + 9 = 12$ và $4 \cdot 3 = 12$.
:::

Ví dụ sau đây cho thấy khi nào cân đĩa không giúp được. Trong $x + 5 = x + 2$, lấy $x$ ra khỏi cả hai vế. Bạn được $5 = 2$, là một câu sai. Không có số nào làm cho nó đúng, nên phương trình ban đầu không có nghiệm. Chương 12 nói về những phương trình như vậy.

::: pitfall pit:bot-one-pan (Một bước biến đổi chỉ trên một đĩa cân)
Một người học viết $3x + 4 = x + 10$ rồi viết $2x + 4 = x + 10$. Chữ $x$ chỉ được lấy ra khỏi đĩa cân bên trái, nên cân bị nghiêng. Phương trình mới có nghiệm $6$, mà $6$ không phải là nghiệm của phương trình ban đầu. Hãy đọc to mỗi bước biến đổi kèm theo mấy chữ “ở cả hai vế”.
:::

::: check chk:bot-pans
1. Giải $4x + 2 = x + 11$ bằng phương pháp cân bằng.
2. Giải $2x + 10 = 7x$.
3. Ali viết $6x + 1 = 2x + 9$ rồi viết $4x + 1 = 9$. Ali đã làm bước biến đổi nào?
4. $x = 5$ có phải là nghiệm của $3x - 1 = 2x + 4$ không? Hãy thử lại bằng cách thay số.
:::
