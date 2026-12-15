---
title: "Phương pháp thế"
source: content/S15-polynomials-and-quadratic-equations/12-line-meets-parabola/01-sys-substitution.md
source_hash: "0d8a9ead"
translator: agent
reviewed_by: ""
---

Trong S14 bạn đã giải các hệ như $y = 2x + 1$ và $x + y = 7$. Mỗi phương trình là bậc nhất, và đồ thị của nó là một đường thẳng. Bây giờ ta giữ một phương trình bậc nhất và để phương trình kia là phương trình bậc hai.

## Hệ có một phương trình bậc hai

::: definition def:sys-linear-quadratic (Hệ gồm một phương trình bậc nhất và một phương trình bậc hai)
Một **hệ gồm một phương trình bậc nhất và một phương trình bậc hai** là một hệ hai phương trình với các ẩn $x$ và $y$, trong đó một phương trình là bậc nhất và phương trình kia là bậc hai. Một nghiệm của hệ là một cặp $(x, y)$ thỏa mãn cả hai phương trình.
:::

Ở đây một phương trình bậc nhất có dạng $px + qy = r$ với $p$ và $q$ không đồng thời bằng 0. Một phương trình bậc hai theo $x$ và $y$ chứa các hạng tử như $x^2$, $xy$ hoặc $y^2$, và không có hạng tử bậc cao hơn. Ví dụ là $y = x^2 - 3$, $xy = 8$ và $x^2 + y^2 = 13$.

Mỗi nghiệm $(x, y)$ là một điểm của mặt phẳng. Một điểm là một nghiệm khi và chỉ khi nó nằm trên cả hai đồ thị. Vậy một hệ $y = mx + n$, $y = ax^2 + bx + c$ hỏi các điểm chung của một đường thẳng và một parabol.

## Phương pháp

Phương pháp này là phương pháp thế của S14, Chương 7.

1. Từ phương trình bậc nhất, viết một ẩn theo ẩn kia, ví dụ $y = mx + n$.
2. Thay biểu thức này vào phương trình bậc hai. Kết quả là một phương trình một ẩn, có bậc nhiều nhất là 2.
3. Giải phương trình này.
4. Với mỗi nghiệm, tính ẩn kia từ phương trình bậc nhất của bước 1.
5. Kiểm tra mỗi cặp trong cả hai phương trình của hệ.

Bước 2 đúng theo cả hai chiều. Giả sử $(x, y)$ thỏa mãn hệ. Khi đó $y = mx + n$, nên phương trình của bước 2 đúng với $x$. Ngược lại, giả sử $x$ thỏa mãn phương trình của bước 2, và đặt $y = mx + n$. Khi đó cặp $(x, y)$ thỏa mãn phương trình bậc nhất, và phương trình bậc hai đúng vì nó chính là phương trình của bước 2. Vậy các nghiệm của hệ đúng là các cặp của bước 4. Phép kiểm tra của bước 5 tìm ra các lỗi tính toán; nó không loại bỏ nghiệm nào.

::: example ex:sys-first
Giải hệ $y = x^2$, $y = x + 2$.

Thay $y = x + 2$ vào phương trình thứ nhất: $x + 2 = x^2$, tức là $x^2 - x - 2 = 0$. Phân tích thành $(x - 2)(x + 1) = 0$, nên $x = 2$ hoặc $x = -1$. Từ $y = x + 2$ ta được $y = 4$ và $y = 1$. Các nghiệm là $(2, 4)$ và $(-1, 1)$.

Kiểm tra: $4 = 2^2$ và $4 = 2 + 2$; $1 = (-1)^2$ và $1 = -1 + 2$. @fig:sys-substitution cho thấy hai điểm chung của đường thẳng và parabol.
:::

::: figure fig:sys-substitution {fig=s15-sys-substitution width=0.8}
Parabol $y = x^2$ và đường thẳng $y = x + 2$ gặp nhau tại $(-1, 1)$ và $(2, 4)$. Các nghiệm $-1$ và $2$ của $x^2 - x - 2 = 0$ là hoành độ của các điểm chung.
:::

Các nghiệm của phương trình ở bước 3 là hoành độ của các điểm chung. Biểu thức $x^2 - x - 2$ là hiệu $x^2 - (x + 2)$, độ cao của parabol so với đường thẳng. Nó dương ở chỗ parabol nằm trên đường thẳng, âm ở chỗ parabol nằm dưới, và bằng 0 tại các điểm chung.

::: example ex:sys-circle
Giải hệ $x - y = 1$, $x^2 + y^2 = 13$.

Từ phương trình thứ nhất, $y = x - 1$. Khi đó
$$ x^2 + (x - 1)^2 = 13, \qquad 2x^2 - 2x + 1 = 13, \qquad x^2 - x - 6 = 0. $$
Vậy $(x - 3)(x + 2) = 0$, và $x = 3$ hoặc $x = -2$. Khi đó $y = x - 1$ cho $y = 2$ và $y = -3$. Các nghiệm là $(3, 2)$ và $(-2, -3)$. Kiểm tra: $9 + 4 = 13$ và $4 + 9 = 13$.
:::

Đồ thị của $x^2 + y^2 = 13$ không phải là một parabol. Theo định lý Pythagoras (S12, Chương 9), khoảng cách từ gốc tọa độ tới điểm $(x, y)$ là $\sqrt{x^2 + y^2}$. Vậy phương trình nói rằng khoảng cách này bằng $\sqrt{13}$, và đồ thị của nó là đường tròn có tâm $(0, 0)$ và bán kính $\sqrt{13}$. Mục 4 sẽ gặp lại những đường tròn như vậy.

::: example ex:sys-product
Giải hệ $x + 2y = 11$, $xy = 15$.

Ở đây viết $x$ theo $y$ thì dễ hơn: $x = 11 - 2y$. Khi đó $(11 - 2y)y = 15$, tức là $2y^2 - 11y + 15 = 0$. Biệt thức là $121 - 120 = 1$, nên $y = \frac{11 \pm 1}{4}$, tức là $y = 3$ hoặc $y = \frac52$. Khi đó $x = 11 - 2y$ cho $x = 5$ và $x = 6$. Các nghiệm là $(5, 3)$ và $\left(6, \frac52\right)$. Kiểm tra: $5 \cdot 3 = 15$ và $6 \cdot \frac52 = 15$.
:::

::: pitfall pit:sys-wrong-equation (Tính ẩn kia từ phương trình sai)
Trong @ex:sys-circle, một học sinh tìm được $x = 3$ rồi tính $y$ từ $x^2 + y^2 = 13$. Điều này cho $y^2 = 4$, nên $y = 2$ hoặc $y = -2$. Nhưng $(3, -2)$ không phải là một nghiệm, vì $3 - (-2) = 5 \ne 1$. Luôn tính ẩn kia từ phương trình bậc nhất. Khi đó mỗi nghiệm cho đúng một cặp.
:::

## Một bài toán có điều kiện

Trong một bài toán thực tế, các phương trình thường đi kèm các điều kiện như $x \ge 0$. Khi đó một nghiệm của hệ có thể là một câu trả lời sai cho bài toán.

::: example ex:sys-ball
Trong phần mở đầu của chương, quả bóng bay theo $y = 2 + x - 0.1x^2$, và mặt dốc là $y = 0.4x + 0.4$ với $x \ge 0$. Phép thế cho $x^2 - 6x - 16 = 0$, với các nghiệm $8$ và $-2$. Hệ có hai nghiệm $(8, 3.6)$ và $(-2, -0.4)$. Chỉ nghiệm thứ nhất thỏa mãn điều kiện $x \ge 0$. Vậy quả bóng chạm mặt dốc tại điểm $(8, 3.6)$.
:::

::: example ex:sys-two-unknowns
Tổng của hai số là 3, và tích của chúng là $-10$. Tìm hai số đó.

Gọi hai số là $x$ và $y$. Khi đó $x + y = 3$ và $xy = -10$. Từ phương trình thứ nhất, $y = 3 - x$. Khi đó $x(3 - x) = -10$, tức là $x^2 - 3x - 10 = 0$, nên $(x - 5)(x + 2) = 0$. Với $x = 5$ ta được $y = -2$, và với $x = -2$ ta được $y = 5$. Hệ có hai nghiệm, $(5, -2)$ và $(-2, 5)$, nhưng bài toán có một câu trả lời: hai số đó là 5 và $-2$.
:::

Hệ này không thay đổi khi đổi chỗ $x$ và $y$. Mục 4 giải những hệ như vậy nhanh hơn bằng hệ thức Vi-ét.

::: check chk:sys-substitution
1. Giải hệ $y = x^2 - 2x$, $y = x + 4$, và kiểm tra các nghiệm.
2. Giải hệ $x + y = 3$, $x^2 + y^2 = 29$.
3. Giải hệ $y - 2x = 1$, $xy = 3$.
4. Một học sinh giải $y = x + 1$, $x^2 + y^2 = 25$ và tìm được các nghiệm $x = 3$ và $x = -4$. Sau đó học sinh viết bốn nghiệm $(3, \pm 4)$ và $(-4, \pm 3)$. Hãy tìm lỗi.
:::
