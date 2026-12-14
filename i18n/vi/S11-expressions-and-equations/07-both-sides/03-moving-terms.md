---
title: Chuyển vế
source: content/S11-expressions-and-equations/07-both-sides/03-moving-terms.md
source_hash: "b4b88a06"
translator: agent
reviewed_by: ""
---

Giải $5x - 3 = 2x + 9$ bằng phương pháp cân bằng. Bước đầu tiên là cộng 3 vào cả hai vế, để $-3$ mất đi. @fig:bot-move cho thấy bước này trong ba dòng.

::: figure fig:bot-move {fig=s11-bot-move width=0.75}
Cộng $3$ vào cả hai vế của $5x - 3 = 2x + 9$. Ở vế trái, $-3 + 3 = 0$, nên hạng tử đó mất đi. Ở vế phải, $9 + 3 = 12$. Hạng tử $-3$ dường như nhảy sang vế kia và trở lại thành $+3$.
:::

Hãy nhìn dòng đầu và dòng cuối. Hạng tử $-3$ rời khỏi vế trái, và hạng tử $+3$ xuất hiện ở vế phải. Trông như thể hạng tử đó đã chuyển qua dấu “$=$” và đổi dấu. Đây là cách viết tắt của bước biến đổi “cộng 3 vào cả hai vế”. Nó không phải là một quy tắc mới.

## Vì sao dấu thay đổi

Cách viết tắt này đúng với mọi hạng tử, kể cả hạng tử chứa $x$, như $2x$. Đây là phát biểu cho một [[term|hạng tử]] $T$ bất kỳ.

::: proposition prop:bot-move-term (Chuyển một hạng tử)
Cho $A$, $B$ và $T$ là các biểu thức của $x$. Hai phương trình $A + T = B$ và $A = B - T$ có cùng tập nghiệm.
:::

::: proof
Lấy một số bất kỳ thay cho $x$. Khi đó $A$, $B$ và $T$ trở thành các số. Nếu $A + T = B$ đúng với số này, bớt giá trị của $T$ ở cả hai vế: $A = B - T$ đúng. Nếu $A = B - T$ đúng, cộng giá trị của $T$ vào cả hai vế: $A + T = B$ đúng. Vậy một số thỏa mãn phương trình thứ nhất khi và chỉ khi nó thỏa mãn phương trình thứ hai.
:::

::: lean prop:bot-move-term
:::

Nói bằng lời: một hạng tử chuyển sang vế kia thì đổi dấu. Hạng tử $+T$ trở thành $-T$, và hạng tử $-T$ trở thành $+T$. Mệnh đề này chính là quy tắc “làm như nhau ở cả hai vế”, viết trên một dòng.

## Kế hoạch giải

Với cách làm tắt, một phương trình bậc nhất chỉ cần bốn dòng hoặc ít hơn.

::: algorithm alg:bot-solve (Giải một phương trình bậc nhất)
Để giải một phương trình bậc nhất:

1. Chuyển tất cả các hạng tử chứa $x$ về một vế, và đổi dấu mỗi hạng tử bạn chuyển.
2. Chuyển tất cả các số về vế kia, và cũng đổi dấu của chúng.
3. Thu gọn các [[like-terms|hạng tử đồng dạng]] ở mỗi vế.
4. Chia cả hai vế cho hệ số của $x$.
5. Thử lại đáp số trong phương trình ban đầu.
:::

Hãy chọn vế cho $x$ sao cho hệ số của nó dương. Như vậy bạn đỡ phải xử lý một dấu trừ.

::: example ex:bot-short (Cách làm tắt)
Giải phương trình $5x - 3 = 2x + 9$.

$$
\begin{aligned} 5x - 3 &= 2x + 9 && \text{phương trình ban đầu} \\ 5x - 2x &= 9 + 3 && \text{chuyển } 2x \text{ sang trái và } -3 \text{ sang phải, đổi dấu} \\ 3x &= 12 && \text{thu gọn các hạng tử đồng dạng} \\ x &= 4 && \text{chia cả hai vế cho 3} \end{aligned}
$$

Thử lại: $5 \cdot 4 - 3 = 17$ và $2 \cdot 4 + 9 = 17$.
:::

::: example ex:bot-right (Ẩn chuyển sang phải)
Giải phương trình $4 - 3x = 2x - 11$.

Bước 1. Hệ số $-3$ nhỏ hơn $2$. Chuyển $-3x$ sang phải, ở đó nó trở thành $+3x$: $4 = 2x + 3x - 11$.

Bước 2. Chuyển $-11$ sang trái, ở đó nó trở thành $+11$: $4 + 11 = 2x + 3x$.

Bước 3. Thu gọn: $15 = 5x$.

Bước 4. Chia cho 5: $x = 3$.

Bước 5. Thử lại: $4 - 3 \cdot 3 = -5$ và $2 \cdot 3 - 11 = -5$.
:::

::: example ex:bot-fraction (Đáp số là một phân số)
Giải phương trình $6x + 5 = 2x + 7$.

Bước 1. Chuyển $2x$ sang trái: $6x - 2x + 5 = 7$.

Bước 2. Chuyển $5$ sang phải: $6x - 2x = 7 - 5$.

Bước 3. Thu gọn: $4x = 2$.

Bước 4. Chia cho 4: $x = \frac{2}{4} = \frac{1}{2}$.

Bước 5. Thử lại: $6 \cdot \frac{1}{2} + 5 = 8$ và $2 \cdot \frac{1}{2} + 7 = 8$.
:::

Quy tắc này chuyển các hạng tử, tức là các phần nối với nhau bằng dấu $+$ hoặc $-$. Nó không chuyển một thừa số. Ví dụ sau đây, nơi quy tắc không áp dụng được, cho thấy sự khác nhau.

::: pitfall pit:bot-coefficient (Thừa số không chuyển vế như hạng tử)
Trong $3x = 12$, số 3 là một thừa số của hạng tử $3x$. Nó không phải là một hạng tử. Vì vậy $3x = 12$ không cho $x = 12 - 3$. Để làm ngược “nhân 3”, hãy dùng [[inverse-operation|phép toán ngược]]: chia cả hai vế cho 3, được $x = 4$.
:::

Lỗi thường gặp nhất của chương này là chuyển một hạng tử mà vẫn giữ nguyên dấu của nó.

::: pitfall pit:bot-sign (Hạng tử đã chuyển vế mà vẫn giữ dấu cũ)
Một người học viết $5x - 3 = 2x + 9$ thành $5x - 2x = 9 - 3$. Hạng tử $2x$ đã đổi dấu, nhưng $-3$ thì không. Người học được $3x = 6$ và $x = 2$. Thử lại: $5 \cdot 2 - 3 = 7$, nhưng $2 \cdot 2 + 9 = 13$. Bảng trong @fig:bot-sign-table cho thấy hai vế. Chúng khác nhau tại $x = 2$ và bằng nhau tại $x = 4$. Hãy đổi dấu mọi hạng tử đi qua dấu “$=$”, và không đổi dấu hạng tử nào khác. Nếu chưa chắc chắn, hãy viết bước biến đổi trên cả hai vế: “cộng 3 vào cả hai vế”.
:::

::: figure fig:bot-sign-table {fig=s11-bot-sign-table width=0.6}
Giá trị của $5x - 3$ và $2x + 9$. Tại $x = 2$, hai vế là 7 và 13, nên 2 không phải là nghiệm. Tại $x = 4$, cả hai vế đều bằng 17.
:::

::: check chk:bot-moving
1. Chuyển hạng tử $-7$ sang vế kia trong $4x - 7 = x$, rồi giải.
2. Giải $3x + 8 = 5x - 2$.
3. Ben viết $2x + 5 = x - 1$ thành $2x - x = -1 + 5$. Hãy tìm lỗi của Ben, và cho đáp số đúng.
:::
