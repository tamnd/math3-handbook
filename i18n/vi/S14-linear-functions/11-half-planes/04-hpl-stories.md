---
title: "Lựa chọn tốt nhất trong một miền"
source: content/S14-linear-functions/11-half-planes/04-hpl-stories.md
source_hash: "ee74822f"
translator: agent
reviewed_by: ""
---

Một xưởng làm bàn và ghế. Một cái bàn cần 4 đơn vị gỗ và một cái ghế cần 2 đơn vị. Xưởng có 40 đơn vị gỗ trong một tuần. Một cái bàn mất 2 giờ làm việc và một cái ghế cũng mất 2 giờ, và xưởng có 24 giờ. Xưởng lãi 30 với một cái bàn và 20 với một cái ghế. Xưởng nên làm bao nhiêu cái mỗi loại để lãi nhiều nhất?

## Miền của một câu chuyện

Gọi $x$ là số bàn và $y$ là số ghế. Gỗ cho $4x + 2y \leq 40$, tức là $2x + y \leq 20$. Số giờ cho $2x + 2y \leq 24$, tức là $x + y \leq 12$. Các số này không thể âm, nên $x \geq 0$ và $y \geq 0$. Miền của bốn bất phương trình này là một hình có bốn đỉnh. Xưởng lãi $30x + 20y$, và ta muốn tìm điểm của miền mà tại đó giá trị này lớn nhất.

## Các giá trị dọc theo một đoạn thẳng

Tiền lãi $30x + 20y$ là một biểu thức $px + qy$. Mệnh đề sau cho thấy một biểu thức như vậy thay đổi thế nào dọc theo một đoạn thẳng.

::: proposition prop:hpl-segment (Các giá trị dọc theo một đoạn thẳng)
Cho $v = px + qy$, và cho $A$ và $B$ là hai điểm, với các giá trị $v_A$ và $v_B$. Với $0 \leq t \leq 1$, điểm nằm ở phần $t$ của quãng đường từ $A$ đến $B$ có giá trị $v_A + t \times (v_B - v_A)$. Vậy mọi giá trị trên đoạn thẳng $AB$ đều nằm giữa $v_A$ và $v_B$, và giá trị lớn nhất trên đoạn thẳng đạt tại $A$ hoặc tại $B$.
:::

::: proof
Cho $A = (a_1, a_2)$ và $B = (b_1, b_2)$. Điểm nằm ở phần $t$ của quãng đường từ $A$ đến $B$ là $(a_1 + t(b_1 - a_1), a_2 + t(b_2 - a_2))$, như trong Chương 4. Giá trị của nó là
$$p a_1 + pt(b_1 - a_1) + q a_2 + qt(b_2 - a_2) = v_A + t \times (v_B - v_A).$$
Khi $t$ đi từ 0 đến 1, giá trị này đi từ $v_A$ đến $v_B$ và luôn nằm giữa hai giá trị đó.
:::

Các cạnh của miền là các đoạn thẳng nối các đỉnh. Theo @prop:hpl-segment, giá trị lớn nhất trên mỗi cạnh đạt tại một đỉnh. Một điểm ở bên trong miền nằm trên một đoạn thẳng nằm ngang nối hai điểm của các cạnh, nên giá trị của nó nhiều nhất là giá trị tại một trong hai điểm đó. Vậy giá trị lớn nhất của miền đạt tại một đỉnh.

::: example ex:hpl-workshop (Bàn và ghế)
Hãy tìm phương án có tiền lãi lớn nhất.

Bước 1. Tìm các đỉnh. Ba đỉnh dễ tìm: $(0, 0)$; $(10, 0)$, nơi $2x + y = 20$ cắt $y = 0$; và $(0, 12)$, nơi $x + y = 12$ cắt $x = 0$. Đỉnh thứ tư là nghiệm của $2x + y = 20$ và $x + y = 12$. Trừ hai phương trình, như trong Chương 8, cho $x = 8$, và khi đó $y = 4$.

Bước 2. Kiểm tra các đỉnh với cả bốn bất phương trình. Ví dụ, $(10, 0)$ cho $10 + 0 \leq 12$, và $(0, 12)$ cho $0 + 12 \leq 20$.

Bước 3. Tính tiền lãi tại các đỉnh: $(0, 0)$ cho 0, $(10, 0)$ cho 300, $(0, 12)$ cho 240, và $(8, 4)$ cho $240 + 80 = 320$.

Bước 4. Phương án tốt nhất là 8 cái bàn và 4 cái ghế, với tiền lãi 320. Phương án này dùng $32 + 8 = 40$ đơn vị gỗ và $16 + 8 = 24$ giờ, tức là dùng hết cả gỗ lẫn giờ.
:::

@fig:hpl-workshop cho thấy miền và các giá trị tại các đỉnh của nó.

::: figure fig:hpl-workshop {fig=s14-hpl-workshop width=0.65}
Các phương án của xưởng: miền của $2x + y \leq 20$, $x + y \leq 12$, $x \geq 0$ và $y \geq 0$. Các đỉnh $(0, 0)$, $(10, 0)$, $(8, 4)$ và $(0, 12)$ của nó cho tiền lãi 0, 300, 320 và 240. Phương án tốt nhất là đỉnh $(8, 4)$.
:::

::: example ex:hpl-not-whole (Một phản ví dụ: một đỉnh không có tọa độ nguyên)
Một xưởng thứ hai có miền $3x + y \leq 20$, $x + 2y \leq 16$, $x \geq 0$, $y \geq 0$, và cũng lãi $30x + 20y$. Hai đường biên xiên cắt nhau tại $\left(\frac{24}{5}, \frac{28}{5}\right)$, nơi tiền lãi là 256. Nhưng xưởng không thể làm $\frac{24}{5}$ cái bàn. Trong các điểm có tọa độ nguyên, điểm tốt nhất là $(5, 5)$, với tiền lãi 250, và nó không phải là một đỉnh. Khi đỉnh không phải là điểm có tọa độ nguyên, hãy thử các điểm có tọa độ nguyên ở gần nó.
:::

::: pitfall pit:hpl-words (Nhiều nhất và ít hơn)
“Nhiều nhất 40 đơn vị” có nghĩa là $\leq 40$: được phép dùng đúng 40, và đường biên là nét liền. “Ít hơn 40 đơn vị” có nghĩa là $< 40$, và đường thẳng là nét đứt. “Ít nhất” có nghĩa là $\geq$. Hãy đọc cẩn thận từng điều kiện của câu chuyện, và thử một điểm mà bạn kiểm tra được bằng tay.
:::

::: check chk:hpl-stories
1. Một lớp mua bút với giá 3 mỗi cây và vở với giá 5 mỗi quyển, và lớp có nhiều nhất là 60. Hãy viết các bất phương trình cho $x$ cây bút và $y$ quyển vở.
2. Hãy tìm tiền lãi $30x + 20y$ của xưởng tại trung điểm của các đỉnh $(0, 12)$ và $(8, 4)$, và so sánh với @prop:hpl-segment.
3. Xưởng lãi 10 với một cái bàn và 30 với một cái ghế. Bây giờ đỉnh nào là tốt nhất?
4. Một miền có các đỉnh $(0, 0)$, $(6, 0)$, $(4, 3)$ và $(0, 5)$. Hãy tìm giá trị lớn nhất của $x + 2y$ trên miền.
:::
