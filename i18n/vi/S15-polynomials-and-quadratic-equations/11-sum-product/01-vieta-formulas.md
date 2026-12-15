---
title: "Hệ thức Vi-ét"
source: content/S15-polynomials-and-quadratic-equations/11-sum-product/01-vieta-formulas.md
source_hash: "4eec0100"
translator: agent
reviewed_by: ""
---

Phương trình $x^2 - 10x + 21 = 0$ có các nghiệm 3 và 7, vì $x^2 - 10x + 21 = (x - 3)(x - 7)$. Tổng các nghiệm là $10$, là hệ số của $x$ với dấu ngược lại. Tích của chúng là $21$, là hạng tử tự do. Trong mục này ta chứng minh rằng mọi phương trình bậc hai có nghiệm thực đều có tính chất này.

## Hai nghiệm, đếm cho đúng

Theo @thm:qf-discriminant, một phương trình $ax^2 + bx + c = 0$ với $a \ne 0$ và $D = b^2 - 4ac$ có hai nghiệm phân biệt khi $D > 0$, một nghiệm khi $D = 0$, và không có nghiệm khi $D < 0$. Với tổng và tích, ta muốn có hai số trong mọi trường hợp có nghiệm. Vì vậy ta đưa ra một quy ước. Khi $D = 0$, nghiệm duy nhất $-\frac{b}{2a}$ là một nghiệm kép (@def:qf-double-root), và ta đếm nó hai lần: ta nói rằng các nghiệm là $r = s = -\frac{b}{2a}$.

Với quy ước này, một phương trình có $D \ge 0$ luôn có hai nghiệm $r$ và $s$, và công thức nghiệm cho cả hai:
$$ r = \frac{-b + \sqrt{D}}{2a}, \qquad s = \frac{-b - \sqrt{D}}{2a}. $$
Khi $D = 0$ hai công thức cho cùng một số.

## Các hệ thức

::: theorem thm:vieta-formulas (Hệ thức Vi-ét)
Cho $a \ne 0$, và cho phương trình $ax^2 + bx + c = 0$ có biệt thức $D = b^2 - 4ac \ge 0$ và các nghiệm $r$ và $s$ (nghiệm kép được đếm hai lần). Khi đó
$$ r + s = -\frac{b}{a}, \qquad rs = \frac{c}{a}. $$
:::

Đây là **hệ thức Vi-ét**, mang tên François Viète, một luật sư người Pháp ở thế kỷ mười sáu. Với một phương trình $x^2 + px + q = 0$ có hệ số cao nhất bằng 1, các hệ thức nói rằng: tổng các nghiệm là $-p$, và tích các nghiệm là $q$.

::: proof
Đặt $d = \sqrt{D}$. Theo công thức nghiệm, $r = \frac{-b + d}{2a}$ và $s = \frac{-b - d}{2a}$. Khi đó
$$ r + s = \frac{(-b + d) + (-b - d)}{2a} = \frac{-2b}{2a} = -\frac{b}{a}. $$
Với tích, ta dùng hiệu hai bình phương (@thm:sp-difference-squares):
$$ rs = \frac{(-b + d)(-b - d)}{4a^2} = \frac{b^2 - d^2}{4a^2} = \frac{b^2 - (b^2 - 4ac)}{4a^2} = \frac{4ac}{4a^2} = \frac{c}{a}. $$
Ở đây $d^2 = D$ vì $D \ge 0$.
:::

Cách chứng minh này dùng công thức nghiệm. Cách chứng minh thứ hai chỉ dùng sự kiện $r$ và $s$ là các nghiệm. Nó dùng được khi hai nghiệm phân biệt.

::: proof (Cách chứng minh thứ hai, cho hai nghiệm phân biệt)
Cho $r \ne s$. Cả hai đều là nghiệm, nên
$$ ar^2 + br + c = 0 \quad \text{và} \quad as^2 + bs + c = 0. $$
Trừ phương trình thứ hai khỏi phương trình thứ nhất: $a(r^2 - s^2) + b(r - s) = 0$, nên $(r - s)\big(a(r + s) + b\big) = 0$. Nhân tử $r - s$ khác 0, nên $a(r + s) + b = 0$ theo tính chất tích bằng không (@thm:zp-zero-product). Điều này cho $r + s = -\frac{b}{a}$. Bây giờ $b = -a(r + s)$, và phương trình thứ nhất trở thành
$$ c = -ar^2 - br = -ar^2 + a(r + s)r = ars. $$
Vậy $rs = \frac{c}{a}$.
:::

::: example ex:vieta-check
Phương trình $2x^2 - 7x + 3 = 0$ có $D = 49 - 24 = 25$, và các nghiệm của nó là $\frac{7 \pm 5}{4}$, tức là $3$ và $\frac12$. Hệ thức Vi-ét dự đoán tổng là $-\frac{-7}{2} = \frac72$ và tích là $\frac32$. Quả thật $3 + \frac12 = \frac72$ và $3 \cdot \frac12 = \frac32$.
:::

Các nghiệm của $x^2 - 10x + 21 = 0$ cho thấy các hệ thức trên đồ thị (@fig:vieta-parabola). Trục đối xứng của parabol $y = x^2 - 10x + 21$ nằm chính giữa hai nghiệm (@prop:par-factored-axis), tại $x = \frac{r + s}{2} = 5$, bằng một nửa tổng. Đỉnh ở độ cao $21 - 25 = -4$.

::: figure fig:vieta-parabola {fig=s15-vieta-parabola width=0.8}
Parabol $y = x^2 - 10x + 21$ cắt trục $x$ tại các nghiệm 3 và 7. Trục đối xứng $x = 5$ của nó nằm tại một nửa tổng các nghiệm, và mỗi nghiệm cách trục 2 đơn vị.
:::

::: pitfall pit:vieta-no-roots (Hệ thức khi không có nghiệm)
Hệ thức Vi-ét cần các nghiệm thực. Phương trình $x^2 + x + 1 = 0$ có $D = 1 - 4 = -3 < 0$, nên nó không có nghiệm. Các số $-1$ và $1$ không phải là “tổng và tích các nghiệm của nó”. Hãy tính biệt thức trước khi bạn dùng các hệ thức.
:::

## Dạng tích

Chương 6 đã lập một phương trình từ các nghiệm cho trước (@prop:zp-given-roots). Bây giờ ta đi theo chiều ngược lại và phân tích một đa thức thành nhân tử từ các nghiệm của nó.

::: theorem thm:vieta-factor (Phân tích thành nhân tử bằng các nghiệm)
Cho $a \ne 0$ và $D = b^2 - 4ac \ge 0$, và cho $r$ và $s$ là các nghiệm của $ax^2 + bx + c = 0$ (nghiệm kép được đếm hai lần). Khi đó với mọi số $x$
$$ ax^2 + bx + c = a(x - r)(x - s). $$
:::

::: proof
Theo @thm:vieta-formulas, $b = -a(r + s)$ và $c = ars$. Vậy
$$ ax^2 + bx + c = ax^2 - a(r + s)x + ars = a\big(x^2 - (r + s)x + rs\big) = a(x - r)(x - s). $$
Bước cuối là phép khai triển $(x - r)(x - s) = x^2 - rx - sx + rs$.
:::

Định lý biến mọi đa thức bậc hai có $D \ge 0$ thành một tích các nhân tử bậc nhất, kể cả khi các nghiệm không phải là số nguyên.

::: example ex:vieta-factor
(a) Phân tích $6x^2 - x - 15$ thành nhân tử. Ở đây $D = 1 + 360 = 361 = 19^2$, và các nghiệm là $\frac{1 \pm 19}{12}$, tức là $\frac53$ và $-\frac32$. Theo @thm:vieta-factor,
$$ 6x^2 - x - 15 = 6\left(x - \frac53\right)\left(x + \frac32\right) = 3\left(x - \frac53\right) \cdot 2\left(x + \frac32\right) = (3x - 5)(2x + 3). $$
(b) Phân tích $x^2 - 4x + 1$ thành nhân tử. Biệt thức thu gọn là $D' = 4 - 1 = 3$, và các nghiệm là $2 \pm \sqrt3$. Vậy $x^2 - 4x + 1 = (x - 2 - \sqrt3)(x - 2 + \sqrt3)$.
:::

Khi $D < 0$, không thể có dạng tích với các số thực. Giả sử $ax^2 + bx + c = a(x - r)(x - s)$ với các số thực $r$ và $s$. Khi đó $x = r$ làm vế phải bằng 0, nên $r$ là một nghiệm. Nhưng khi $D < 0$ không có nghiệm nào. Vậy, chẳng hạn, $x^2 + x + 1$ không phải là tích của hai nhân tử bậc nhất với hệ số thực.

::: example ex:vieta-other-root
Số $-2$ là một nghiệm của $3x^2 + 5x - 2 = 0$, vì $12 - 10 - 2 = 0$. Tìm nghiệm còn lại mà không dùng công thức nghiệm.

Tích các nghiệm là $\frac{c}{a} = -\frac23$. Vậy nghiệm còn lại là $s = -\frac23 \div (-2) = \frac13$. Kiểm tra bằng tổng: $-2 + \frac13 = -\frac53 = -\frac{b}{a}$.
:::

::: check chk:vieta-formulas
1. Tìm tổng và tích các nghiệm, sau khi bạn kiểm tra biệt thức: (a) $x^2 - 9x + 14 = 0$ (b) $4x^2 + 4x - 3 = 0$ (c) $x^2 - 2x + 5 = 0$.
2. Số 5 là một nghiệm của $x^2 - 3x - 10 = 0$. Tìm nghiệm còn lại bằng hệ thức Vi-ét.
3. Phân tích $2x^2 - 3x - 2$ thành nhân tử bằng các nghiệm của nó.
4. Chứng tỏ rằng $x^2 - 6x + 7 = (x - 3 - \sqrt2)(x - 3 + \sqrt2)$.
:::
