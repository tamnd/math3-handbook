---
title: Lời giải
source: content/N2-multivariable-calculus/01-rn/solutions.md
source_hash: "2453efed"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rn-points
1. Vectơ là $(3 - 1, 1 - 0, 0 - 2, 1 + 1) = (2, 1, -2, 2)$, và trung điểm là $\tfrac12\big((1, 0, 2, -1) + (3, 1, 0, 1)\big) = (2, \tfrac12, 1, 0)$.
2. $(4, -1, 2) = 4\mathbf{e}_1 - \mathbf{e}_2 + 2\mathbf{e}_3$.
3. Các thành phần là $f_1(x, y) = x^2 - y^2$ và $f_2(x, y) = 2xy$, và $\mathbf{f}(1, 2) = (1 - 4, 4) = (-3, 4)$.
:::

::: answer chk:rn-norm
1. $\lVert (1, -2, 2, 4) \rVert = \sqrt{1 + 4 + 4 + 16} = 5$. Hiệu của hai điểm là $(-2, 2, 1)$, nên khoảng cách giữa chúng là $\sqrt{4 + 4 + 1} = 3$.
2. $\mathbf{x} \cdot \mathbf{y} = 4 + 10 + 18 = 32$, trong khi $\lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert = \sqrt{14} \sqrt{77} = \sqrt{1078} \approx 32.83$. Dấu bằng xảy ra đúng với các bội $\mathbf{y} = c\mathbf{x}$.
3. Điều kiện $x^2 + y^2 = (x - 2)^2 + y^2$ trở thành $0 = -4x + 4$, nên các điểm tạo thành đường thẳng $x = 1$.
:::

::: answer chk:rn-other-norms
1. $\lVert \mathbf{x} \rVert_\infty = 2$, $\lVert \mathbf{x} \rVert = \sqrt{4 + 1 + 0 + 4} = 3$ và $\lVert \mathbf{x} \rVert_1 = 5$. Với $n = 4$, chuỗi bất đẳng thức là $2 \le 3 \le 5 \le 2 \cdot 3 \le 4 \cdot 2$.
2. Không. $\nu(0, 1) = 0$ mặc dù $(0, 1) \ne \mathbf{0}$, nên quy tắc 1 không thỏa mãn. Quy tắc 2 và 3 thỏa mãn.
3. $|x| + |y| = \max(|x|, |y|)$ đúng khi và chỉ khi số nhỏ hơn trong hai số $|x|$ và $|y|$ bằng 0, tức là trên hai trục tọa độ.
:::

::: answer chk:rn-linear-maps
1. $\lVert A\mathbf{x} \rVert^2 = 9x^2 + 25y^2 \le 25(x^2 + y^2)$, với dấu bằng tại $\mathbf{e}_2$, nên $\lVert A \rVert = 5$. Một phép quay giữ nguyên mọi độ dài, nên chuẩn của nó là 1.
2. Phần tử lớn nhất là 2 và chuẩn Frobenius là $\sqrt{1 + 4 + 4 + 1} = \sqrt{10} \approx 3.16$, nên $2 \le \lVert A \rVert \le 3.16$. Giá trị đúng 3 nằm giữa hai số đó.
3. Theo @prop:linear-maps-continuous, $\lVert T\mathbf{x} - T\mathbf{y} \rVert \le 2 \cdot 0.01 = 0.02$.
:::

::: answer chk:rn-hyperplanes
1. Một vectơ pháp tuyến là $(2, 0, -1, 1)$, và $(2, 0, 0, 0)$ là một điểm của siêu phẳng, vì $2 \cdot 2 = 4$.
2. Phương trình pháp tuyến là $x + y + z = 1$, với vectơ pháp tuyến $(1, 1, 1)$. Với hai hướng, mặt phẳng là tập các điểm $(1, 0, 0) + s(-1, 1, 0) + t(-1, 0, 1)$.
3. Ở đây $\mathbf{a} = (1, 2, 2)$ với $\lVert \mathbf{a} \rVert = 3$, và $\mathbf{a} \cdot \mathbf{q} - 6 = -1$. Khoảng cách là $\tfrac13$, và chân đường vuông góc là $(1, 1, 1) + \tfrac19(1, 2, 2) = (\tfrac{10}{9}, \tfrac{11}{9}, \tfrac{11}{9})$.
:::

## Bài tập

::: solution exr:rn-norms-practice
1. $\lVert \mathbf{x} \rVert = \sqrt{1 + 4 + 0 + 4} = 3$, $\lVert \mathbf{x} \rVert_1 = 5$ và $\lVert \mathbf{x} \rVert_\infty = 2$. $\lVert \mathbf{y} \rVert = \sqrt{9 + 0 + 1 + 1} = \sqrt{11}$, $\lVert \mathbf{y} \rVert_1 = 5$ và $\lVert \mathbf{y} \rVert_\infty = 3$.
2. $\mathbf{x} - \mathbf{y} = (-2, -2, 1, 1)$, nên $d(\mathbf{x}, \mathbf{y}) = \sqrt{10}$. Khoảng cách theo chuẩn 1 là 6, và theo chuẩn max là 2.
3. $\mathbf{x} \cdot \mathbf{y} = 3 + 0 + 0 + 2 = 5$. Góc $\theta$ có $\cos\theta = 5/(3\sqrt{11}) \approx 0.5025$, nên $\theta \approx 1.044$, khoảng $59.8$ độ.
:::

::: solution exr:rn-cauchy-schwarz-practice
1. $\mathbf{x} \cdot \mathbf{y} = 2 + 3 - 2 = 3$, và $\lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert = 3\sqrt{11} \approx 9.95$, nên $|3| \le 9.95$.
2. Với $\mathbf{a} = (1, 2, 2)$, hàm là $\mathbf{a} \cdot \mathbf{x}$, và bất đẳng thức Cauchy-Schwarz cho $\mathbf{a} \cdot \mathbf{x} \le \lVert \mathbf{a} \rVert \, \lVert \mathbf{x} \rVert = 3$ trên mặt cầu. Dấu bằng xảy ra với $\mathbf{x} = \mathbf{a}/3 = (\tfrac13, \tfrac23, \tfrac23)$, tại đó giá trị là $\tfrac13 + \tfrac43 + \tfrac43 = 3$. Vậy giá trị lớn nhất là 3.
3. Áp dụng @eq:rn-cauchy-schwarz cho $(a, b, c)$ và $(1, 1, 1)$: $|a + b + c| \le \sqrt{a^2 + b^2 + c^2} \, \sqrt 3$. Bình phương hai vế.
:::

::: solution exr:rn-lines-planes
1. Hướng là $(2, 0, 4) - (1, 2, 3) = (1, -2, 1)$, nên đường thẳng là tập các điểm $(1 + t, 2 - 2t, 3 + t)$. Với mặt phẳng thứ nhất, $(1 + t) + (2 - 2t) + (3 + t) = 6$ với mọi $t$, không bao giờ bằng 3. Vậy đường thẳng không cắt mặt phẳng này: hướng của nó trực giao với vectơ pháp tuyến $(1, 1, 1)$, và đường thẳng nằm song song trong mặt phẳng $x + y + z = 6$. Với mặt phẳng thứ hai, $2(1 + t) + (2 - 2t) + (3 + t) = 7 + t$, bằng 3 khi $t = -4$. Vậy đường thẳng cắt nó tại $(-3, 10, -1)$.
2. Hai hướng trong mặt phẳng là $(0, 1, 1) - (1, 1, 0) = (-1, 0, 1)$ và $(1, 0, 1) - (1, 1, 0) = (0, -1, 1)$. Tích có hướng của chúng là $(1, 1, 1)$, và $(1, 1, 0)$ cho $1 + 1 + 0 = 2$. Vậy mặt phẳng là $x + y + z = 2$, và ba điểm thỏa mãn phương trình này.
3. Ở đây $\mathbf{a} = (1, -1, 2, -3, 1)$ với $\lVert \mathbf{a} \rVert^2 = 16$. Khoảng cách là $|0 - 8|/4 = 2$, và chân đường vuông góc là $\mathbf{0} + \tfrac{8}{16}\mathbf{a} = (\tfrac12, -\tfrac12, 1, -\tfrac32, \tfrac12)$.
:::

::: solution exr:rn-unit-spheres
1. Tập thứ nhất là hình vuông có các đỉnh $(\pm 2, 0)$ và $(0, \pm 2)$, tập thứ hai là đường tròn bán kính 2 tâm tại gốc tọa độ, và tập thứ ba là hình vuông có các đỉnh $(\pm 2, \pm 2)$. Mỗi tập nằm trong tập tiếp theo, và cả ba đi qua bốn điểm $(\pm 2, 0)$ và $(0, \pm 2)$.
2. Điều kiện là $|x - 1| \le \tfrac12$ và $|y - 1| \le \tfrac12$: hình vuông $[\tfrac12, \tfrac32] \times [\tfrac12, \tfrac32]$.
3. $\max(|x|, |y|)^2 = x^2 + y^2$ đúng khi và chỉ khi số nhỏ hơn trong hai số $|x|$ và $|y|$ bằng 0: các điểm của hai trục tọa độ.
:::

::: solution exr:rn-operator-practice
1. Ánh xạ biến $\mathbf{e}_1$ thành $(0, -3)$ và $\mathbf{e}_2$ thành $(2, 0)$. Các chặn là $3 \le \lVert A \rVert \le \sqrt{13}$. Vì $\lVert A\mathbf{x} \rVert^2 = 4y^2 + 9x^2 \le 9(x^2 + y^2)$, với dấu bằng tại $\mathbf{e}_1$, chuẩn bằng 3.
2. Các chặn là $1 \le \lVert A \rVert \le 2$. Ở đây $A\mathbf{x} = (x + y, x + y)$, nên $\lVert A\mathbf{x} \rVert = \sqrt 2 \, |x + y| \le \sqrt 2 \cdot \sqrt 2 \, \lVert \mathbf{x} \rVert$ theo bất đẳng thức Cauchy-Schwarz. Dấu bằng xảy ra tại $(1, 1)/\sqrt 2$, nên $\lVert A \rVert = 2$, bằng chặn trên.
3. Ánh xạ là $\mathbf{x} \mapsto (1, 2, 2) \cdot \mathbf{x}$, và các chặn là $2 \le \lVert A \rVert \le 3$. Theo bất đẳng thức Cauchy-Schwarz $|(1, 2, 2) \cdot \mathbf{x}| \le 3 \lVert \mathbf{x} \rVert$, với dấu bằng tại $\mathbf{x} = (1, 2, 2)/3$. Vậy $\lVert A \rVert = 3$.
:::

::: solution exr:rn-reverse-triangle
1. Theo quy tắc 3, $\nu(\mathbf{x}) = \nu\big((\mathbf{x} - \mathbf{y}) + \mathbf{y}\big) \le \nu(\mathbf{x} - \mathbf{y}) + \nu(\mathbf{y})$, nên $\nu(\mathbf{x}) - \nu(\mathbf{y}) \le \nu(\mathbf{x} - \mathbf{y})$. Đổi vai trò $\mathbf{x}$ và $\mathbf{y}$ ta được $\nu(\mathbf{y}) - \nu(\mathbf{x}) \le \nu(\mathbf{y} - \mathbf{x})$, và $\nu(\mathbf{y} - \mathbf{x}) = \nu(\mathbf{x} - \mathbf{y})$ theo quy tắc 2 với $c = -1$. Hai bất đẳng thức gộp lại là khẳng định.
2. Theo phần 1, $0 \le |\nu(\mathbf{x}_k) - \nu(\mathbf{a})| \le \nu(\mathbf{x}_k - \mathbf{a})$, và định lý kẹp cho $\nu(\mathbf{x}_k) \to \nu(\mathbf{a})$.
3. Giả sử $\lVert \mathbf{x} \rVert \ge \lVert \mathbf{y} \rVert$. Đẳng thức nói rằng $\lVert \mathbf{x} \rVert = \lVert \mathbf{x} - \mathbf{y} \rVert + \lVert \mathbf{y} \rVert$, đó là dấu bằng trong bất đẳng thức tam giác cho $\mathbf{u} = \mathbf{x} - \mathbf{y}$ và $\mathbf{v} = \mathbf{y}$. Bình phương lên, như trong chứng minh bất đẳng thức tam giác, điều này có nghĩa là $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert$. Theo trường hợp dấu bằng của bất đẳng thức Cauchy-Schwarz, một trong hai vectơ $\mathbf{u}$ và $\mathbf{v}$ là một bội của vectơ kia, với hệ số $\ge 0$ vì tích vô hướng không âm. Theo $\mathbf{x}$ và $\mathbf{y}$: dấu bằng xảy ra khi và chỉ khi một trong hai vectơ là một bội không âm của vectơ kia, để cả hai nằm trên cùng một tia xuất phát từ gốc tọa độ.
:::

::: solution exr:rn-diagonal-norm
1. Gọi $|d_j|$ là số lớn nhất trong các $|d_i|$. Khi đó $\lVert D\mathbf{x} \rVert^2 = \sum_i d_i^2 x_i^2 \le d_j^2 \sum_i x_i^2$, nên $\lVert D \rVert \le |d_j|$. Và $\lVert D\mathbf{e}_j \rVert = |d_j|$ với $\lVert \mathbf{e}_j \rVert = 1$, nên $\lVert D \rVert = |d_j|$.
2. Với một ma trận trực giao $Q$, $\lVert Q\mathbf{x} \rVert^2 = \mathbf{x}^{\mathsf T} Q^{\mathsf T} Q \mathbf{x} = \mathbf{x}^{\mathsf T}\mathbf{x} = \lVert \mathbf{x} \rVert^2$. Vậy $\lVert Q\mathbf{x} \rVert = 1$ với mọi vectơ đơn vị, và $\lVert Q \rVert = 1$. Tương tự, $\lVert QA\mathbf{x} \rVert = \lVert A\mathbf{x} \rVert$ với mọi $\mathbf{x}$, nên hai tập trong định nghĩa của chuẩn bằng nhau, và $\lVert QA \rVert = \lVert A \rVert$.
3. Theo phần 1 và 2, $\lVert QD \rVert = \lVert D \rVert = \max_i |d_i|$.
:::

::: solution exr:rn-is-it-a-norm
1. Là một chuẩn. Nó bằng 0 chỉ khi $x = y = 0$, nó thỏa mãn quy tắc 2, và quy tắc 3 suy ra từ $|x + x'| \le |x| + |x'|$ và $|y + y'| \le |y| + |y'|$.
2. Là một chuẩn. $\nu(x, y) = \lVert (x, 2y) \rVert = \lVert B\mathbf{v} \rVert$ với $\mathbf{v} = (x, y)$ và $B = \operatorname{diag}(1, 2)$. Vì $B$ khả nghịch, $B\mathbf{v} = \mathbf{0}$ chỉ khi $\mathbf{v} = \mathbf{0}$. Quy tắc 2 là hiển nhiên, và $\lVert B(\mathbf{v} + \mathbf{w}) \rVert \le \lVert B\mathbf{v} \rVert + \lVert B\mathbf{w} \rVert$ cho quy tắc 3.
3. Không phải là chuẩn: $\nu(1, 1) = 0$, nên quy tắc 1 không thỏa mãn.
4. Không phải là chuẩn: $\nu(1, 0) = \nu(0, 1) = 1$, nhưng $\nu(1, 1) = 4 > 1 + 1$, nên quy tắc 3 không thỏa mãn.
5. Là một chuẩn. Nếu $\nu(x, y) = 0$ thì $x = 0$ và $x + y = 0$, nên $y = 0$. Quy tắc 2 là hiển nhiên. Với quy tắc 3, $|x + x'| \le |x| + |x'| \le \nu(\mathbf{v}) + \nu(\mathbf{v}')$, và $|(x + x') + (y + y')| \le |x + y| + |x' + y'| \le \nu(\mathbf{v}) + \nu(\mathbf{v}')$. Vậy số lớn hơn trong hai số không vượt quá $\nu(\mathbf{v}) + \nu(\mathbf{v}')$.
:::

::: solution exr:rn-norm-constants
1. Từ $x^2 + y^2 \le x^2 + 4y^2 \le 4(x^2 + y^2)$ ta được $\lVert \mathbf{x} \rVert \le \nu(\mathbf{x}) \le 2 \lVert \mathbf{x} \rVert$. Các hằng số $c = 1$ và $C = 2$ là tốt nhất, vì $\mathbf{e}_1$ cho dấu bằng ở bên trái và $\mathbf{e}_2$ cho dấu bằng ở bên phải. Hình cầu đơn vị của $\nu$ là elip $x^2 + 4y^2 \le 1$ với các bán trục 1 và $\tfrac12$. Nó nằm trong hình tròn đơn vị và tiếp xúc với hình tròn đó tại $(\pm 1, 0)$.
2. Mỗi $|x_i| \le \lVert \mathbf{x} \rVert_\infty$, và cộng $n$ bất đẳng thức như vậy cho khẳng định. Với $\mathbf{x} = (1, \dots, 1)$ cả hai vế bằng $n$, nên không có hằng số nhỏ hơn nào dùng được.
3. Bất đẳng thức là @eq:rn-cauchy-schwarz cho $(|x_1|, \dots, |x_n|)$ và $(1, \dots, 1)$. Nó là một đẳng thức khi và chỉ khi $(|x_1|, \dots, |x_n|)$ là một bội của $(1, \dots, 1)$, tức là khi $|x_1| = |x_2| = \dots = |x_n|$.
:::

::: solution exr:rn-distance-sets
1. Bình phương điều kiện: $\lVert \mathbf{x} - \mathbf{p} \rVert^2 = \lVert \mathbf{x} - \mathbf{q} \rVert^2$ trở thành $-2\mathbf{p} \cdot \mathbf{x} + \lVert \mathbf{p} \rVert^2 = -2\mathbf{q} \cdot \mathbf{x} + \lVert \mathbf{q} \rVert^2$, tức là
$$ 2(\mathbf{q} - \mathbf{p}) \cdot \mathbf{x} = \lVert \mathbf{q} \rVert^2 - \lVert \mathbf{p} \rVert^2 . $$
Vì $\mathbf{q} - \mathbf{p} \ne \mathbf{0}$, đây là một siêu phẳng với vectơ pháp tuyến $\mathbf{q} - \mathbf{p}$. Trung điểm $\tfrac12(\mathbf{p} + \mathbf{q})$ nằm trên nó, vì $(\mathbf{q} - \mathbf{p}) \cdot (\mathbf{p} + \mathbf{q}) = \lVert \mathbf{q} \rVert^2 - \lVert \mathbf{p} \rVert^2$.
2. Cho $\mathbf{x}$ nằm trên siêu phẳng thứ nhất. Theo @prop:rn-distance-hyperplane, khoảng cách từ nó tới siêu phẳng thứ hai là $|\mathbf{a} \cdot \mathbf{x} - b_2| / \lVert \mathbf{a} \rVert = |b_1 - b_2| / \lVert \mathbf{a} \rVert$, cùng một số với mọi $\mathbf{x}$. Vậy khoảng cách nhỏ nhất giữa hai siêu phẳng là $|b_1 - b_2| / \lVert \mathbf{a} \rVert$.
:::

::: solution exr:rn-operator-compute
1. Các trị riêng của ma trận đối xứng $A$ là $(5 \pm \sqrt 5)/2$, nên $\lVert A \rVert = (5 + \sqrt 5)/2 \approx 3.6180339887$. Một chương trình dùng `float64` in ra:

| $m$ | ước lượng | sai số |
| --- | --- | --- |
| 4 | 3.5355339059 | $8.3 \cdot 10^{-2}$ |
| 16 | 3.6160899109 | $1.9 \cdot 10^{-3}$ |
| 64 | 3.6177476645 | $2.9 \cdot 10^{-4}$ |
| 256 | 3.6180312091 | $2.8 \cdot 10^{-6}$ |

2. $A(-\mathbf{u}) = -A\mathbf{u}$ có cùng chuẩn với $A\mathbf{u}$, và các góc từ $\pi$ tới $2\pi$ cho các vectơ $-\mathbf{u}$ ứng với các góc từ 0 tới $\pi$.
3. Hàm $g(t) = \lVert A\mathbf{u}(t) \rVert^2$ là một tổ hợp của $\cos^2 t$, $\sin^2 t$ và $\sin t \cos t$, nên nó trơn, và đạo hàm của nó bằng 0 tại góc tốt nhất $t^*$, ở đây là $\arctan\big((1 + \sqrt 5)/2\big) \approx 58.3$ độ. Gần $t^*$, $g(t) = g(t^*) - c(t - t^*)^2$ sai khác các số hạng nhỏ hơn, như ở đỉnh của một parabol. Góc gần nhất của lưới cách $t^*$ không quá $\pi/(2m)$, nên sai số không vượt quá khoảng $c\pi^2/(4m^2)$. Bảng giảm ít nhất nhanh như vậy; các bước chính xác của nó phụ thuộc vào việc một góc của lưới nằm gần $t^*$ đến mức nào.
:::

::: solution exr:rn-triangle-lean
Mathlib chứng minh cả hai bất đẳng thức cho mọi nhóm định chuẩn, nên chúng đúng trong `EuclideanSpace ℝ (Fin 3)`:

```lean
example (x y : EuclideanSpace ℝ (Fin 3)) : ‖x + y‖ ≤ ‖x‖ + ‖y‖ :=
  norm_add_le x y

example (x y : EuclideanSpace ℝ (Fin 3)) : |‖x‖ - ‖y‖| ≤ ‖x - y‖ :=
  abs_norm_sub_norm_le x y
```

Các chứng minh trong Mathlib đi theo văn bản. Chuẩn của `EuclideanSpace` sinh ra từ tích trong của nó, bất đẳng thức tam giác suy ra từ bất đẳng thức Cauchy-Schwarz `real_inner_le_norm`, và bất đẳng thức đảo suy ra từ bất đẳng thức tam giác như trong @exr:rn-reverse-triangle. Công thức $\lVert \mathbf{x} \rVert = \sqrt{x_1^2 + x_2^2 + x_3^2}$ là định lý `EuclideanSpace.norm_eq`.
:::

::: hint exr:rn-max-row-sum
1. Với $\lVert \mathbf{x} \rVert_\infty \le 1$, $|(A\mathbf{x})_i| \le \sum_j |a_{ij}| \, |x_j| \le \sum_j |a_{ij}|$. Để có dấu bằng, lấy hàng $i$ có tổng lớn nhất và đặt $x_j = 1$ khi $a_{ij} \ge 0$ và $x_j = -1$ khi $a_{ij} < 0$.
2. $\lVert A\mathbf{x} \rVert_1 \le \sum_i \sum_j |a_{ij}| \, |x_j| = \sum_j |x_j| \sum_i |a_{ij}|$, không vượt quá tổng cột lớn nhất nhân với $\lVert \mathbf{x} \rVert_1$. Để có dấu bằng, lấy $\mathbf{x} = \mathbf{e}_j$ với cột tốt nhất.
3. Với $S$ cả hai đều bằng 2, lớn hơn $\lVert S \rVert \approx 1.618$.
:::

::: hint exr:rn-two-by-two
Vết của $A^{\mathsf T} A$ là tổng bình phương các phần tử của $A$, tức là $s$, và định thức của nó là $\Delta^2$. Vậy các trị riêng của nó là nghiệm của $\lambda^2 - s\lambda + \Delta^2 = 0$, và $\lVert A \rVert^2$ là nghiệm lớn hơn theo @thm:norm-sigma. Với $S$, $s = 3$ và $\Delta = 1$ cho $(3 + \sqrt 5)/2$. Với phần 3, dấu bằng có nghĩa là $s = 2|\Delta|$, và $s - 2\Delta = (a - d)^2 + (b + c)^2$, $s + 2\Delta = (a + d)^2 + (b - c)^2$.
:::

::: hint exr:rn-norms-compact
Theo @exr:rn-reverse-triangle và chặn trên của chứng minh, $|\nu(\mathbf{x}) - \nu(\mathbf{y})| \le \nu(\mathbf{x} - \mathbf{y}) \le C \lVert \mathbf{x} - \mathbf{y} \rVert$, nên $\nu$ liên tục. Mặt cầu đơn vị đóng và bị chặn, nên $\nu$ có giá trị nhỏ nhất $c = \nu(\mathbf{a})$ trên đó, và $c > 0$ vì $\mathbf{a} \ne \mathbf{0}$. Với $\mathbf{x} \ne \mathbf{0}$, $\nu(\mathbf{x}) = \lVert \mathbf{x} \rVert \, \nu(\mathbf{x} / \lVert \mathbf{x} \rVert) \ge c \lVert \mathbf{x} \rVert$.
:::

::: hint exr:rn-equality-triangle
1. Bình phương như trong chứng minh bất đẳng thức tam giác, dấu bằng có nghĩa là $\mathbf{x} \cdot \mathbf{y} = \lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert$. Dùng trường hợp dấu bằng của bất đẳng thức Cauchy-Schwarz và xét dấu của hệ số.
2. Với chuẩn max lấy $(1, 0)$ và $(1, 1)$; với chuẩn 1 lấy $(1, 0)$ và $(0, 1)$.
3. Nếu có một $B$ như vậy, áp dụng phần 1 cho $B\mathbf{x}$ và $B\mathbf{y}$ với các vectơ của phần 2 cho chuẩn max. Vì $B$ khả nghịch, $B\mathbf{x}$ và $B\mathbf{y}$ không là bội của nhau.
:::

::: hint exr:rn-minkowski
Với một chuẩn, hình cầu đơn vị bị chặn và chứa một hình cầu theo @thm:norms-equivalent, nó đối xứng theo quy tắc 2, lồi theo quy tắc 2 và 3, và $\nu(t\mathbf{x}) = t\nu(\mathbf{x}) \le 1$ với mọi $t < 1$ cho $\nu(\mathbf{x}) \le 1$. Với chiều ngược lại, hàm cỡ hữu hạn vì $K$ chứa một hình cầu, và nó bằng 0 chỉ tại $\mathbf{0}$ vì $K$ bị chặn. Tính đối xứng cho quy tắc 2. Với quy tắc 3, nếu $\mathbf{x}/s$ và $\mathbf{y}/t$ nằm trong $K$ thì $(\mathbf{x} + \mathbf{y})/(s + t)$ là một điểm của đoạn thẳng nối chúng. Tính chất cuối cùng cho $\{\nu \le 1\} = K$. Minkowski đã dùng sự tương ứng này giữa chuẩn và vật lồi trong hình học các số của ông [@minkowski1896].
:::
