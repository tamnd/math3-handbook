---
title: "Lời giải"
source: content/S14-linear-functions/11-half-planes/solutions.md
source_hash: "9c47a5d7"
translator: agent
reviewed_by: ""
---

::: answer chk:hpl-above
1. Với $(0, 0)$: $0 > -1$, là một nghiệm. Với $(1, 5)$: $5 > 1$, là một nghiệm. Với $(2, 3)$: $3 > 3$ là sai, nên nó không phải là một nghiệm. Nó nằm trên đường biên.
2. Các điểm nằm trên hoặc ở phía dưới đường thẳng nằm ngang $y = 3$, một nửa mặt phẳng đóng.
3. $y > 2x + 1$.
4. Nét liền với $y \geq x - 4$, và nét đứt với $y < 5x$.
:::

::: answer chk:hpl-test
1. $0 + 0 \geq 4$ là sai, nên các nghiệm ở phía của đường thẳng $x + 2y = 4$ không chứa $(0, 0)$, phía trên đường thẳng.
2. $2y < 8 - 4x$, nên $y < -2x + 4$. Các nghiệm ở phía dưới đường biên.
3. Các điểm ở bên trái đường thẳng đứng $x = -1$. Đường thẳng là nét đứt, vì bất phương trình là ngặt.
4. Ở đây $q = 3 > 0$, nên $-x + 3y \leq 6$ sẽ cho phía dưới. Bất phương trình có dấu $\geq$, nên các nghiệm của nó là phía còn lại, nằm trên hoặc ở phía trên đường thẳng. Tính trực tiếp: $3y \geq x + 6$ cho $y \geq \frac{1}{3}x + 2$.
:::

::: answer chk:hpl-systems
1. Với $(2, 2)$: $2 \geq 1$, $2 \leq 3$ và $4 \leq 7$, nên nó là một nghiệm. Với $(5, 3)$: $5 + 3 = 8$, và $8 \leq 7$ là sai, nên nó không phải là nghiệm.
2. $(0, 0)$, $(8, 0)$ và $(0, 4)$. Hai đỉnh sau là nơi $x + 2y = 8$ cắt các trục.
3. Không. Một nghiệm sẽ cần $2x + 1 \leq y \leq 2x - 3$, nên $1 \leq -3$, là sai.
4. Có, theo @prop:hpl-midpoint. Trung điểm là $(3, 2)$, và $3 + 2 = 5 \leq 5$.
:::

::: answer chk:hpl-stories
1. $3x + 5y \leq 60$, $x \geq 0$ và $y \geq 0$, với các số tự nhiên $x$ và $y$.
2. Trung điểm là $(4, 8)$, với tiền lãi $120 + 160 = 280$. Đây là $240 + \frac{1}{2} \times (320 - 240)$, như @prop:hpl-segment nói với $t = \frac{1}{2}$.
3. Tiền lãi $10x + 30y$ tại các đỉnh là 0, 100 tại $(10, 0)$, 200 tại $(8, 4)$ và 360 tại $(0, 12)$. Đỉnh tốt nhất là $(0, 12)$: không có bàn và 12 cái ghế.
4. Tại các đỉnh, $x + 2y$ bằng 0, 6, 10 và 10. Giá trị lớn nhất là 10, đạt tại $(4, 3)$ và tại $(0, 5)$, và theo @prop:hpl-segment cũng đạt tại mọi điểm của cạnh nối hai đỉnh đó.
:::

::: solution exr:hpl-points
Với $(0, 0)$: $0 \leq -2$ là sai. Với $(1, 1)$: $1 \leq 1$ là đúng. Với $(2, 5)$: $5 \leq 4$ là sai. Với $(3, 0)$: $0 \leq 7$ là đúng. Vậy $(1, 1)$ và $(3, 0)$ là các nghiệm.
:::

::: solution exr:hpl-solid-dashed
1. Nét đứt, phía dưới.
2. Nét liền, phía trên.
3. Nét đứt, bên phải đường thẳng đứng $x = 4$.
4. Nét liền, phía dưới.
:::

::: solution exr:hpl-graph1
Với $y > x - 2$, vẽ đường thẳng qua $(0, -2)$ và $(2, 0)$ bằng nét đứt, và tô màu phía trên nó. Với $y \leq 3$, vẽ đường thẳng nằm ngang $y = 3$ bằng nét liền, và tô màu phía dưới nó.
:::

::: solution exr:hpl-write
Hệ số góc là $\frac{0 - 2}{4 - 0} = -\frac{1}{2}$, và tung độ gốc là 2. Vậy bất phương trình là $y \leq -\frac{1}{2}x + 2$, hay $x + 2y \leq 4$.
:::

::: solution exr:hpl-solve-y
1. $3y < 9 - 6x$, nên $y < -2x + 3$.
2. $-2y \geq 8 + 4x$. Chia cho $-2$ thì đổi chiều bất phương trình: $y \leq -2x - 4$.
:::

::: solution exr:hpl-test1
Với $5x - y \geq 10$: $0 \geq 10$ là sai, nên các nghiệm ở phía không chứa $(0, 0)$, nằm trên hoặc ở phía dưới đường thẳng. Với $x + y < 3$: $0 < 3$ là đúng, nên các nghiệm ở phía chứa $(0, 0)$.
:::

::: solution exr:hpl-bag
$2x + y \leq 12$ với $x \geq 0$ và $y \geq 0$. Với 4 quyển sách và 3 chai nước, $8 + 3 = 11 \leq 12$, nên có. Với 5 quyển sách và 3 chai nước, $10 + 3 = 13$, nên không.
:::

::: solution exr:hpl-count
Miền là hình tam giác có các đỉnh $(0, 0)$, $(5, 0)$ và $(0, 5)$. Với $y = 0, 1, 2, 3, 4, 5$, có $6, 5, 4, 3, 2, 1$ điểm có tọa độ nguyên, nên tất cả có 21 điểm.
:::

::: solution exr:hpl-corners
Miền nằm trên hoặc ở phía trên $y = x - 2$, nằm trên hoặc ở phía dưới $y = 4$, và nằm trên hoặc ở bên phải $x = 0$. Các đường thẳng $y = x - 2$ và $y = 4$ cắt nhau tại $(6, 4)$. Đường thẳng $y = x - 2$ cắt $x = 0$ tại $(0, -2)$, và $y = 4$ cắt nó tại $(0, 4)$. Miền là hình tam giác có ba đỉnh này.
:::

::: solution exr:hpl-empty
1. Vô nghiệm: một nghiệm sẽ cần $2x + 3 < y < 2x + 1$, nên $3 < 1$.
2. Các nghiệm là các điểm nằm hẳn giữa hai đường thẳng song song $y = 2x + 1$ và $y = 2x + 3$, một dải.
3. Các nghiệm là các điểm của đường thẳng $x + y = 2$.
:::

::: solution exr:hpl-from-corners
Cạnh từ $(6, 0)$ đến $(0, 3)$ nằm trên đường thẳng $x + 2y = 6$. Hình tam giác là miền của $x \geq 0$, $y \geq 0$ và $x + 2y \leq 6$.
:::

::: solution exr:hpl-strip
$y > x$ và $y < x + 4$. Điểm $(1, 3)$ là một nghiệm, vì $3 > 1$ và $3 < 5$. Điểm $(1, 6)$ không phải là nghiệm, vì $6 < 5$ là sai.
:::

::: solution exr:hpl-midpoint
$2 + 7 = 9 \leq 10$ và $10 + 0 = 10 \leq 10$. Trung điểm là $\left(3, \frac{7}{2}\right)$, và $6 + \frac{7}{2} = \frac{19}{2} \leq 10$.
:::

::: solution exr:hpl-tickets
$10x + 4y \leq 120$, $x \geq 2$ và $y \geq 0$. Các đỉnh là $(2, 0)$, $(12, 0)$ nơi $10x = 120$, và $(2, 25)$ nơi $20 + 4y = 120$. Với 6 người lớn và 15 trẻ em, $60 + 60 = 120 \leq 120$ và $6 \geq 2$, nên có, họ đi được, và họ dùng hết toàn bộ ngân sách.
:::

::: solution exr:hpl-workshop2
Các đỉnh vẫn như cũ: $(0, 0)$, $(10, 0)$, $(8, 4)$ và $(0, 12)$. Tiền lãi $40x + 10y$ là 0, 400, 360 và 120. Phương án tốt nhất là 10 cái bàn và không có ghế, với tiền lãi 400.
:::

::: solution exr:hpl-segment
$v_A = 0 + 12 = 12$ và $v_B = 12 + 3 = 15$. Điểm nằm ở một phần ba quãng đường từ $A$ đến $B$ là $\left(0 + \frac{1}{3} \times 6, 4 + \frac{1}{3} \times (-3)\right) = (2, 3)$, tại đó $v = 4 + 9 = 13$. Theo @prop:hpl-segment, $v = 12 + \frac{1}{3} \times (15 - 12) = 13$, giống như trên.
:::

::: solution exr:hpl-garden
Các bất phương trình là $x + y \leq 20$, $3x + y \leq 36$, $x \geq 0$ và $y \geq 0$. Các đỉnh là $(0, 0)$, $(12, 0)$ nơi $3x = 36$, $(0, 20)$ nơi $y = 20$, và giao điểm của $x + y = 20$ và $3x + y = 36$. Trừ hai phương trình cho $2x = 16$, nên $x = 8$ và $y = 12$.

Giá trị $5x + 3y$ tại các đỉnh là 0, 60, 60 và $40 + 36 = 76$. Phương án tốt nhất là 8 mét vuông cà chua và 12 mét vuông đậu, mang lại 76.
:::

::: hint exr:hpl-cross
Với phần thứ nhất, hãy xét $x = 0$. Với phần thứ hai, hãy tìm một giá trị $x$ mà tại đó $nx + c$ lớn hơn $mx + b$ đúng 1.
:::

::: solution exr:hpl-cross
Tại $x = 0$, hai bất phương trình nói $y > b$ và $y > c$. Điểm $(0, k)$, trong đó $k$ lớn hơn số lớn hơn trong hai số $b$ và $c$ đúng 1, thỏa mãn cả hai.

Với $y > mx + b$ và $y < nx + c$ khi $m \neq n$, hãy xét hiệu $(nx + c) - (mx + b) = (n - m)x + (c - b)$. Hiệu này bằng 1 tại $x_1 = \frac{1 - (c - b)}{n - m}$, vì $n - m \neq 0$. Lấy $y_1 = mx_1 + b + \frac{1}{2}$. Khi đó $y_1 > mx_1 + b$, và $y_1 < mx_1 + b + 1 = nx_1 + c$. Vậy $(x_1, y_1)$ là một điểm chung, và câu trả lời là có. Với $m = n$, câu trả lời phụ thuộc vào $b$ và $c$, như trong @exr:hpl-empty.
:::

::: hint exr:hpl-band
Với hệ thứ nhất, hãy thử $x = 0$. Với hệ thứ hai, hãy ghép hai bất phương trình lại với nhau.
:::

::: solution exr:hpl-band
Điểm $\left(0, \frac{c + d}{2}\right)$ cho $y - mx = \frac{c + d}{2}$. Vì $c < d$, ta có $c < \frac{c + d}{2} < d$, nên điểm này là nghiệm của hệ thứ nhất.

Một nghiệm của hệ thứ hai sẽ cho $d < y - mx < c$, nên $d < c$. Điều này sai, vì $c < d$. Vậy hệ thứ hai vô nghiệm.
:::

::: hint exr:hpl-whole-corner
Hãy dùng công thức nghiệm của một hệ trong Chương 8.
:::

::: solution exr:hpl-whole-corner
Vì $ae - bd \neq 0$, công thức của Chương 8 cho giao điểm duy nhất:
$$x = \frac{ce - bf}{ae - bd}, \qquad y = \frac{af - cd}{ae - bd}.$$
Các tử số là số nguyên, và mẫu số là 1 hoặc $-1$. Vậy $x$ và $y$ là các số nguyên.

Với xưởng thứ nhất, $2x + y = 20$ và $x + y = 12$ cho $ae - bd = 2 \times 1 - 1 \times 1 = 1$, nên đỉnh $(8, 4)$ có tọa độ nguyên. Với xưởng thứ hai, $3x + y = 20$ và $x + 2y = 16$ cho $3 \times 2 - 1 \times 1 = 5$. Khi đó công thức chia cho 5, và đỉnh $\left(\frac{24}{5}, \frac{28}{5}\right)$ không có tọa độ nguyên.
:::
