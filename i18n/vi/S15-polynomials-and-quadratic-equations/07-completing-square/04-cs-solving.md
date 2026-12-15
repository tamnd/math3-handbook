---
title: "Giải mọi phương trình bậc hai"
source: content/S15-polynomials-and-quadratic-equations/07-completing-square/04-cs-solving.md
source_hash: "5ef719fe"
translator: agent
reviewed_by: ""
---

Chương 6 đã giải [[quadratic-equation|phương trình bậc hai]] bằng cách phân tích thành nhân tử. Phương pháp đó cần một cách phân tích thành nhân tử, và nhiều đa thức không phân tích được với các số nguyên, ví dụ $x^2 + 6x + 4$. Phương pháp hoàn thành bình phương không cần phân tích thành nhân tử. Nó giải được mọi phương trình bậc hai.

## Phương pháp

Để giải $ax^2 + bx + c = 0$ với $a \ne 0$:

1. Nếu $a \ne 1$, chia cả hai vế cho $a$.
2. Chuyển hạng tử tự do sang vế phải.
3. Cộng bình phương của một nửa hệ số của $x$ vào cả hai vế.
4. Viết vế trái thành bình phương của một biểu thức trong ngoặc, và rút gọn vế phải.
5. Giải phương trình $(x + h)^2 = k$ bằng @prop:cs-shifted-square.
6. Thử lại các nghiệm trong phương trình ban đầu.

Các bước 1 đến 4 làm thay đổi phương trình, nhưng không làm thay đổi các nghiệm của nó. Ta chứng minh điều này ở dưới. Trước hết ta dùng phương pháp.

::: example ex:cs-solve-whole
Giải $x^2 - 4x - 12 = 0$.

Bước 2: $x^2 - 4x = 12$. Bước 3: một nửa của $-4$ là $-2$, và $(-2)^2 = 4$. Vậy $x^2 - 4x + 4 = 16$. Bước 4: $(x - 2)^2 = 16$. Bước 5: $x - 2 = \pm 4$, nên $x = 6$ hoặc $x = -2$.

Bước 6: $36 - 24 - 12 = 0$ và $4 + 8 - 12 = 0$. Cách phân tích $(x - 6)(x + 2)$ cho cùng các nghiệm.
:::

::: example ex:cs-solve-surd
Giải $x^2 + 6x + 4 = 0$.

$x^2 + 6x = -4$, nên $x^2 + 6x + 9 = 5$ và $(x + 3)^2 = 5$. Vậy $x + 3 = \pm\sqrt{5}$, và $x = -3 \pm \sqrt{5}$.

Dưới dạng số thập phân, $x \approx -0.76$ hoặc $x \approx -5.24$. Thử lại với $x = -3 + \sqrt{5}$: $x^2 = 9 - 6\sqrt{5} + 5 = 14 - 6\sqrt{5}$ và $6x = -18 + 6\sqrt{5}$. Vậy $x^2 + 6x + 4 = 14 - 18 + 4 = 0$.
:::

::: example ex:cs-solve-fraction
Giải $2x^2 - 3x - 1 = 0$.

Bước 1: $x^2 - \frac{3}{2}x - \frac{1}{2} = 0$. Bước 2: $x^2 - \frac{3}{2}x = \frac{1}{2}$. Bước 3: một nửa của $-\frac{3}{2}$ là $-\frac{3}{4}$, và bình phương của nó là $\frac{9}{16}$. Bước 4: $\left(x - \frac{3}{4}\right)^2 = \frac{1}{2} + \frac{9}{16} = \frac{17}{16}$. Bước 5:
$$ x - \frac{3}{4} = \pm\frac{\sqrt{17}}{4}, \quad\text{nên}\quad x = \frac{3 \pm \sqrt{17}}{4}. $$
Dưới dạng số thập phân, $x \approx 1.78$ hoặc $x \approx -0.28$.
:::

::: example ex:cs-solve-none
Giải $x^2 - 2x + 5 = 0$.

$x^2 - 2x = -5$, nên $x^2 - 2x + 1 = -4$ và $(x - 1)^2 = -4$. Một bình phương không bao giờ là số âm, nên phương trình không có nghiệm nào.
:::

::: example ex:cs-solve-double
Giải $4x^2 - 12x + 9 = 0$.

Bước 1: $x^2 - 3x + \frac{9}{4} = 0$. Ở đây vế trái đã là một bình phương: $\left(x - \frac{3}{2}\right)^2 = 0$. Vậy có một nghiệm, $x = \frac{3}{2}$. Ta cũng có thể thấy $4x^2 - 12x + 9 = (2x - 3)^2$, một [[perfect-square-trinomial|tam thức chính phương]] của Chương 5.
:::

Năm ví dụ này cho thấy mọi kết quả có thể xảy ra. Có thể có hai nghiệm là số nguyên, hai nghiệm chứa căn thức, một nghiệm, hoặc không có nghiệm nào. Phân số ở Bước 1 không phải là một trở ngại, chỉ làm tăng khối lượng tính toán.

## Vì sao các bước giữ nguyên các nghiệm

Hai phương trình là *tương đương* khi chúng có cùng các nghiệm. Mỗi bước của phương pháp cho một phương trình tương đương, vì một trong hai lí do. Ta cộng cùng một số vào cả hai vế, hoặc ta nhân cả hai vế với cùng một số khác 0. Cả hai phép biến đổi đều có thể làm ngược lại: trừ lại số đó, hoặc chia lại cho số đó. Vậy một nghiệm của phương trình mới là một nghiệm của phương trình cũ, và ngược lại. Bước 4 chỉ viết vế trái dưới một dạng khác, theo @thm:cs-complete.

Ta tập hợp kết quả cho phương trình tổng quát.

::: proposition prop:cs-equivalent (Dạng hoàn thành bình phương của một phương trình)
Cho $a \ne 0$. Phương trình $ax^2 + bx + c = 0$ có cùng các nghiệm với
$$ \left(x + \frac{b}{2a}\right)^2 = \frac{b^2 - 4ac}{4a^2}. $$ {#eq:cs-equivalent}
:::

::: proof
| Bước | Lí do |
|---|---|
| $ax^2 + bx + c = 0$ | phương trình đã cho |
| $x^2 + \frac{b}{a}x + \frac{c}{a} = 0$ | chia cả hai vế cho $a \ne 0$ |
| $x^2 + \frac{b}{a}x = -\frac{c}{a}$ | trừ $\frac{c}{a}$ ở cả hai vế |
| $x^2 + \frac{b}{a}x + \frac{b^2}{4a^2} = \frac{b^2}{4a^2} - \frac{c}{a}$ | cộng $\left(\frac{b}{2a}\right)^2$ vào cả hai vế |
| $\left(x + \frac{b}{2a}\right)^2 = \frac{b^2 - 4ac}{4a^2}$ | @thm:cs-complete ở vế trái; $\frac{c}{a} = \frac{4ac}{4a^2}$ ở vế phải |
:::

Mẫu số $4a^2$ là số dương, vì $a \ne 0$. Vậy dấu của vế phải là dấu của $b^2 - 4ac$. Cùng với @prop:cs-shifted-square, số này quyết định phương trình có hai nghiệm, một nghiệm hay không có nghiệm nào. Chương 8 rút ra đầy đủ kết luận này, và biến @eq:cs-equivalent thành một công thức cho các nghiệm.

::: pitfall pit:cs-skip-check
Phương pháp có nhiều bước, và một lỗi ở một bước làm thay đổi đáp số. Thử lại ở cuối sẽ tìm ra hầu hết các lỗi. Với các nghiệm chứa căn thức, việc thử lại mất thời gian, nhưng thử lại bằng số thập phân thì nhanh: với @ex:cs-solve-fraction, $2 \cdot 1.78^2 - 3 \cdot 1.78 - 1 \approx 0.0$.
:::

## Một hình chữ nhật và một khung

Nhiều bài toán của Chương 6 dẫn tới các phương trình không phân tích được thành nhân tử. Phương pháp hoàn thành bình phương giải được chúng.

::: example ex:cs-rectangle
Một mảnh ruộng hình chữ nhật có chiều dài hơn chiều rộng 4 m, và diện tích của nó là $60\ \text{m}^2$. Tìm các cạnh của nó.

Gọi chiều rộng là $x$ m. Khi đó $x(x + 4) = 60$, nên $x^2 + 4x = 60$. Cộng 4: $(x + 2)^2 = 64$. Vậy $x + 2 = 8$ hoặc $x + 2 = -8$, và $x = 6$ hoặc $x = -10$. Chiều rộng là số dương, nên mảnh ruộng rộng 6 m và dài 10 m. Thử lại: $6 \cdot 10 = 60$.
:::

::: example ex:cs-garden
Một khu vườn hình vuông cạnh 10 m có thêm một lối đi cùng chiều rộng $x$ m dọc theo hai cạnh, như một chữ L. Khu vườn cùng lối đi là một hình vuông có diện tích $150\ \text{m}^2$. Lối đi rộng bao nhiêu?

Hình vuông mới có cạnh $10 + x$, nên $(10 + x)^2 = 150$. Vậy $10 + x = \pm\sqrt{150} = \pm 5\sqrt{6}$. Chỉ nghiệm dương cho một chiều rộng dương: $x = 5\sqrt{6} - 10 \approx 2.25$. Lối đi rộng khoảng 2.25 m.
:::

Phương trình của khu vườn này đã là một bình phương. Bài toán tiếp theo cần toàn bộ phương pháp.

## Hình chữ nhật vàng

Một hình chữ nhật có các cạnh $x$ và 1, với $x > 1$. Cắt đi một hình vuông cạnh 1 (@fig:cs-golden). Phần còn lại là một hình chữ nhật có các cạnh 1 và $x - 1$. Với $x$ nào thì hình chữ nhật nhỏ có cùng hình dạng với hình chữ nhật lớn? Cùng hình dạng nghĩa là cùng tỉ số giữa cạnh dài và cạnh ngắn.

::: figure fig:cs-golden {fig=s15-cs-golden width=0.65}
Một hình chữ nhật $x$ nhân 1. Một hình vuông cạnh 1 được cắt đi ở bên trái, và còn lại một hình chữ nhật $x - 1$ nhân 1. Hai hình chữ nhật có cùng hình dạng khi $\frac{x}{1} = \frac{1}{x - 1}$, nên $x^2 - x - 1 = 0$ và $x = \frac{1 + \sqrt{5}}{2} \approx 1.618$.
:::

Ở hình chữ nhật lớn, tỉ số là $\frac{x}{1} = x$. Ở hình chữ nhật nhỏ, nó là $\frac{1}{x - 1}$, vì $x - 1 < 1$ với $x$ mà ta tìm. Vậy ta cần
$$ x = \frac{1}{x - 1}. $$
Nhân cả hai vế với $x - 1$, là số khác 0: $x^2 - x = 1$. Hoàn thành bình phương: một nửa của $-1$ là $-\frac{1}{2}$, nên
$$ \left(x - \frac{1}{2}\right)^2 = 1 + \frac{1}{4} = \frac{5}{4}, \quad\text{và}\quad x = \frac{1}{2} \pm \frac{\sqrt{5}}{2}. $$
Nghiệm âm $\frac{1 - \sqrt{5}}{2} \approx -0.618$ không phải là một độ dài. Nghiệm dương là
$$ x = \frac{1 + \sqrt{5}}{2} \approx 1.618. $$
Số này là *tỉ số vàng*. Một hình chữ nhật có các cạnh theo tỉ số này là một hình chữ nhật vàng. Nếu ta cắt một hình vuông khỏi nó, phần còn lại lại là một hình chữ nhật vàng, và ta lại có thể cắt một hình vuông khỏi hình đó, mãi không dừng. @exr:cs-continued tìm cùng số này theo một cách khác.

Thử lại: $x - 1 = \frac{\sqrt{5} - 1}{2}$, và $x(x - 1) = \frac{(\sqrt{5} + 1)(\sqrt{5} - 1)}{4} = \frac{5 - 1}{4} = 1$. Vậy $x = \frac{1}{x - 1}$, đúng như ta cần.

::: check chk:cs-solving
1. Giải bằng phương pháp hoàn thành bình phương: (a) $x^2 + 2x - 8 = 0$ (b) $x^2 - 8x + 13 = 0$ (c) $3x^2 + 6x - 1 = 0$.
2. Chứng minh rằng $x^2 + 4x + 9 = 0$ không có nghiệm nào.
3. Tích của hai số lẻ liên tiếp là 143. Tìm các số đó.
4. Những bước nào của phương pháp có thể làm thêm một nghiệm sai? Hãy giải thích vì sao không bước nào làm như vậy.
:::
