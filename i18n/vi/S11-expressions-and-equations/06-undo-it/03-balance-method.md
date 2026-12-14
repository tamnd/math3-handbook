---
title: Phương pháp cân bằng
source: content/S11-expressions-and-equations/06-undo-it/03-balance-method.md
source_hash: "16421f3c"
translator: agent
reviewed_by: ""
---

Chương 5 đã biểu diễn một phương trình như một cân đĩa thăng bằng. Đĩa cân bên trái chứa vế trái, đĩa cân bên phải chứa vế phải. Phương trình $3x + 5 = 20$ là một cân đĩa có ba hộp $x$ và 5 đơn vị ở bên trái, 20 đơn vị ở bên phải. Mỗi hộp chứa cùng một số đơn vị chưa biết. @fig:und-balance-one cho thấy bước thứ nhất: lấy 5 đơn vị ra khỏi mỗi đĩa cân. Hai đĩa cân mất cùng một lượng, nên cân vẫn thăng bằng.

::: figure fig:und-balance-one {fig=s11-und-balance-one width=0.8}
(a) Cân đĩa thăng bằng của $3x + 5 = 20$, với 5 đơn vị bị gạch bỏ trên mỗi đĩa cân. (b) Phần còn lại: ba hộp cân bằng với 15 đơn vị, cân vẫn thăng bằng.
:::

Bây giờ ba hộp cân bằng với 15 đơn vị. @fig:und-balance-two cho thấy bước thứ hai. Chia mỗi đĩa cân thành ba phần bằng nhau và giữ lại một phần ở mỗi bên. Một hộp cân bằng với 5 đơn vị.

::: figure fig:und-balance-two {fig=s11-und-balance-two width=0.8}
(a) Ba hộp cân bằng với 15 đơn vị. (b) Một phần ba của mỗi đĩa cân: một hộp cân bằng với 5 đơn vị, nên $x = 5$.
:::

Các bước trên cân đĩa giống hệt các bước với cỗ máy ở mục trước. Cân đĩa cho thấy vì sao mỗi bước phải thay đổi cả hai đĩa cân: cân đang thăng bằng chỉ còn thăng bằng khi hai đĩa cân thay đổi theo cùng một cách.

## Viết các bước thành một cột

Ta viết mỗi phương trình mới ngay dưới phương trình trước, với các dấu bằng thẳng cột. Bên cạnh mỗi dòng, ghi bước bạn đã làm với cả hai vế. Ghi chép này giúp người đọc theo dõi bài làm của bạn và tìm ra lỗi.

::: example ex:und-column (Một cột các bước)
Giải phương trình $5x - 3 = 27$.

$$
\begin{aligned} 5x - 3 &= 27 && \text{phương trình đã cho} \\ 5x - 3 + 3 &= 27 + 3 && \text{cộng 3 vào cả hai vế} \\ 5x &= 30 && \text{tính cả hai vế} \\ \frac{5x}{5} &= \frac{30}{5} && \text{chia cả hai vế cho 5} \\ x &= 6 && \text{tính cả hai vế} \end{aligned}
$$

Thử lại: $5 \cdot 6 - 3 = 30 - 3 = 27$. Khi đã chắc chắn về các bước, bạn có thể bỏ những dòng ghi bước biến đổi và chỉ viết các kết quả.
:::

::: pitfall pit:und-one-side (Chỉ làm một bước với một vế)
Từ $3x + 5 = 20$, có người học bỏ 5 ở vế trái và viết $3x = 20$. Vế phải không thay đổi, nên cân bị nghiêng. @fig:und-one-side cho thấy điều đó với $x = 5$: đĩa cân bên trái bây giờ chứa 15, còn đĩa cân bên phải chứa 20. Phương trình mới có nghiệm khác. Luôn làm mỗi bước với cả hai vế.
:::

::: figure fig:und-one-side {fig=s11-und-one-side width=0.8}
(a) Cân đĩa thăng bằng của $3x + 5 = 20$. (b) Chỉ lấy năm đơn vị ra khỏi đĩa cân bên trái: với $x = 5$, đĩa cân bên trái chứa 15 còn đĩa cân bên phải chứa 20, nên cân bị nghiêng.
:::

## Đáp số là số âm

Đáp số của một phương trình có thể là một số âm. Các bước vẫn như cũ. Trong $x + 9 = 4$, nhảy 9 đơn vị sang phải từ $x$ thì đến 4, nên $x$ nằm bên trái 4 và cách 4 chín đơn vị. @fig:und-neg-line cho thấy hai bước nhảy.

::: figure fig:und-neg-line {fig=s11-und-neg-line width=0.7}
Nhảy 9 đơn vị sang phải từ $x$ thì đến 4. Bước nhảy nét đứt 9 đơn vị sang trái từ 4 thì đến $x = -5$.
:::

::: example ex:und-negative (Đáp số nhỏ hơn 0)
Giải các phương trình $x + 9 = 4$, $-2x = 10$ và $7 - x = 3$.

$$
\begin{aligned} x + 9 &= 4 && \text{phương trình đã cho} \\ x &= -5 && \text{trừ 9 ở cả hai vế} \end{aligned}
$$

Thử lại: $-5 + 9 = 4$.

$$
\begin{aligned} -2x &= 10 && \text{phương trình đã cho} \\ x &= -5 && \text{chia cả hai vế cho } -2 \end{aligned}
$$

Thử lại: $-2 \cdot (-5) = 10$.

Trong $7 - x = 3$, ẩn bị trừ đi. Trước hết hãy cộng $x$ vào cả hai vế, để ẩn mang dấu cộng.

$$
\begin{aligned} 7 - x &= 3 && \text{phương trình đã cho} \\ 7 &= 3 + x && \text{cộng } x \text{ vào cả hai vế} \\ 4 &= x && \text{trừ 3 ở cả hai vế} \end{aligned}
$$

Thử lại: $7 - 4 = 3$. Dòng cuối $4 = x$ có cùng nghĩa với $x = 4$.
:::

Cân đĩa với hộp và đơn vị không biểu diễn được $x = -5$, vì một đĩa cân không thể chứa ít hơn không đơn vị. Trục số và các bước biến đổi của Chương 5 dùng được với mọi số. Vì vậy các bước vẫn giữ nguyên khi đáp số là số âm.

## Đáp số là phân số

Đáp số cũng có thể là một phân số. Trong $4x + 1 = 7$, bỏ 1 ở cả hai vế: $4x = 6$. Bốn phần bằng nhau tạo thành 6, nên mỗi phần là $\frac{6}{4} = \frac{3}{2}$. @fig:und-fraction-bar cho thấy 6 đơn vị được chia thành bốn phần bằng nhau.

::: figure fig:und-fraction-bar {fig=s11-und-fraction-bar width=0.6}
(a) Bốn phần $x$ và một phần 1 tạo thành 7, nên bốn phần tạo thành 6. (b) Sáu đơn vị chia thành bốn phần bằng nhau: mỗi phần là $\frac{3}{2}$.
:::

::: example ex:und-fraction (Đáp số là một phân số)
Giải phương trình $4x + 1 = 7$.

$$
\begin{aligned} 4x + 1 &= 7 && \text{phương trình đã cho} \\ 4x &= 6 && \text{trừ 1 ở cả hai vế} \\ x &= \frac{3}{2} && \text{chia cả hai vế cho 4} \end{aligned}
$$

Thử lại: $4 \cdot \frac{3}{2} + 1 = 6 + 1 = 7$. Đáp số $\frac{3}{2}$ cũng chính là số $1.5$.
:::

::: pitfall pit:und-one-term (Chỉ chia một hạng tử)
Từ $3x + 6 = 12$, có người học chia cho 3 và viết $x + 6 = 4$. Họ đã chia $3x$ nhưng không chia $6$. Để chia một vế cho 3, bạn chia cả vế đó, tức là chia mọi hạng tử trong vế. @fig:und-groups chia mỗi vế thành ba nhóm bằng nhau. Mỗi nhóm bên trái là $x + 2$, và mỗi nhóm bên phải là 4. Vậy $x + 2 = 4$ và $x = 2$. Thử lại: $3 \cdot 2 + 6 = 12$. Dòng sai $x + 6 = 4$ cho $x = -2$, và $3 \cdot (-2) + 6 = 0$, không phải 12.
:::

::: figure fig:und-groups {fig=s11-und-groups width=0.7}
Các thẻ của $3x + 6 = 12$ được chia thành ba nhóm bằng nhau ở mỗi vế. Mỗi nhóm bên trái gồm $x$ và 2 đơn vị, và mỗi nhóm bên phải gồm 4 đơn vị.
:::

Thứ tự an toàn hơn là thứ tự của mục trước: trừ 6 trước, rồi chia cho 3. Khi đó chỉ còn một hạng tử phải chia.

::: check chk:und-balance
1. Giải $6x + 4 = 40$ và viết các bước thành một cột.
2. Giải $x + 12 = 5$ và $-3x = 21$.
3. Giải $2x + 3 = 6$. Viết đáp số dưới dạng phân số.
4. Một người học viết $4x + 8 = 20$, rồi $x + 8 = 5$. Bạn ấy đã sai ở đâu? Hãy giải phương trình đó.
:::
