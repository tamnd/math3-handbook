---
title: "Đồ thị của hàm số ngược"
source: content/S17-functions-and-graphs/06-inverse/03-finv-mirror.md
source_hash: "a9333dfb"
translator: agent
reviewed_by: ""
---

Hàm số ngược đổi chỗ đầu vào và đầu ra. Trên đồ thị, nó đổi chỗ hai tọa độ của mỗi điểm. Trong mục này ta thấy rằng việc đổi chỗ này là một phép đối xứng qua đường thẳng $y = x$, và ta dùng nó để vẽ đồ thị của $f^{-1}$ mà không cần công thức.

## Đổi chỗ các tọa độ

::: proposition prop:finv-swap (Các điểm của hàm số ngược)
Cho $f$ là đơn ánh. Một điểm $(a, b)$ nằm trên đồ thị của $f$ khi và chỉ khi điểm $(b, a)$ nằm trên đồ thị của $f^{-1}$.
:::

::: proof
Điểm $(a, b)$ nằm trên đồ thị của $f$ khi và chỉ khi $a$ thuộc tập xác định của $f$ và $f(a) = b$. Theo @def:finv-inverse, điều này đúng khi và chỉ khi $b$ thuộc tập xác định của $f^{-1}$ và $f^{-1}(b) = a$, tức là khi $(b, a)$ nằm trên đồ thị của $f^{-1}$.
:::

Chẳng hạn, $f(x) = 2x + 3$ có $f(1) = 5$, nên $(1, 5)$ nằm trên đồ thị của nó. Khi đó $(5, 1)$ nằm trên đồ thị của $f^{-1}(x) = \frac{x - 3}{2}$, và quả thật $\frac{5 - 3}{2} = 1$.

Ảnh đối xứng của một điểm $P$ qua một đường thẳng $\ell$ là điểm $P'$ sao cho $\ell$ là đường trung trực của đoạn thẳng $PP'$. Nếu $P$ nằm trên $\ell$ thì $P' = P$. Chương 2 đã dùng phép đối xứng qua các trục, ở đó $(a, b)$ đi tới $(a, -b)$ hay $(-a, b)$. Bây giờ ta cần phép đối xứng qua đường chéo $y = x$.

::: theorem thm:finv-mirror (Phép đối xứng qua đường thẳng y = x)
Ảnh đối xứng của điểm $(a, b)$ qua đường thẳng $y = x$ là điểm $(b, a)$. Vậy đồ thị của $f^{-1}$ là ảnh đối xứng của đồ thị của $f$ qua đường thẳng $y = x$.
:::

::: proof
Nếu $a = b$, điểm đó nằm trên đường thẳng, và $(b, a) = (a, b)$ là ảnh đối xứng của chính nó. Giả sử $a \ne b$. Trung điểm của đoạn thẳng từ $(a, b)$ tới $(b, a)$ là $\left(\frac{a + b}{2}, \frac{a + b}{2}\right)$, và nó nằm trên đường thẳng $y = x$. Hệ số góc của đoạn thẳng là $\frac{a - b}{b - a} = -1$, và hệ số góc của đường thẳng $y = x$ là 1. Tích của hai hệ số góc là $-1$, nên đoạn thẳng vuông góc với đường thẳng, theo S14, Chương 5. Vậy đường thẳng $y = x$ là đường trung trực của đoạn thẳng, và $(b, a)$ là ảnh đối xứng của $(a, b)$. Câu thứ hai của định lí suy ra từ @prop:finv-swap.
:::

@fig:finv-mirror cho thấy các đường thẳng $y = 2x + 3$ và $y = \frac{x - 3}{2}$. Các điểm $(1, 5)$ và $(5, 1)$ đối xứng với nhau, và $(-1, 1)$ và $(1, -1)$ cũng vậy. Hai đường thẳng cắt nhau tại $(-3, -3)$, trên trục đối xứng.

::: figure fig:finv-mirror {fig=s17-finv-mirror width=0.7}
Đồ thị của $f(x) = 2x + 3$ (nét liền) và $f^{-1}(x) = \frac{x - 3}{2}$ (nét đứt) đối xứng với nhau qua đường thẳng $y = x$ (nét chấm). Điểm $(1, 5)$ đi tới $(5, 1)$, và điểm chung $(-3, -3)$ nằm trên trục đối xứng.
:::

Để vẽ đồ thị của $f^{-1}$, hãy đánh dấu vài điểm $(a, b)$ của đồ thị của $f$, đổi chỗ các tọa độ của chúng, và nối các điểm mới theo cùng thứ tự. Một phần dốc của đồ thị của $f$ trở thành một phần thoải của đồ thị của $f^{-1}$. Một đường thẳng có hệ số góc $m \ne 0$ trở thành một đường thẳng có hệ số góc $\frac1m$: trong @fig:finv-mirror các hệ số góc là 2 và $\frac12$.

::: example ex:finv-cube-graph (Căn bậc ba)
Đồ thị của $y = \sqrt[3]{x}$ là ảnh đối xứng của đồ thị của $y = x^3$, như trong @fig:finv-cube. Các điểm $(2, 8)$ và $\left(\frac12, \frac18\right)$ của hàm lập phương cho các điểm $(8, 2)$ và $\left(\frac18, \frac12\right)$ của hàm căn bậc ba. Gần gốc tọa độ, hàm lập phương thoải, nên hàm căn bậc ba dốc ở đó. Hai đồ thị cắt nhau tại $(-1, -1)$, $(0, 0)$ và $(1, 1)$, ở đó $x^3 = x$.
:::

::: figure fig:finv-cube {fig=s17-finv-cube width=0.6}
Đồ thị của $y = x^3$ (nét liền) và $y = \sqrt[3]{x}$ (nét đứt), đối xứng với nhau qua đường thẳng $y = x$ (nét chấm). Chúng cắt nhau tại $(-1, -1)$, $(0, 0)$ và $(1, 1)$.
:::

## Những tính chất mà phép đối xứng giữ lại

Phép đối xứng chuyển một số tính chất từ $f$ sang $f^{-1}$.

::: proposition prop:finv-increasing (Hàm số ngược của một hàm số đồng biến)
Nếu $f$ đồng biến thì $f^{-1}$ đồng biến. Nếu $f$ nghịch biến thì $f^{-1}$ nghịch biến.
:::

::: proof
Cho $f$ đồng biến, và cho $y_1 < y_2$ thuộc tập xác định của $f^{-1}$. Đặt $x_1 = f^{-1}(y_1)$ và $x_2 = f^{-1}(y_2)$, nên $f(x_1) = y_1$ và $f(x_2) = y_2$. Nếu $x_1 \ge x_2$ thì $f(x_1) \ge f(x_2)$: với $x_1 = x_2$ các giá trị bằng nhau, và với $x_1 > x_2$ hàm số đồng biến. Điều này cho $y_1 \ge y_2$, là sai. Vậy $x_1 < x_2$. Chứng minh cho hàm số nghịch biến cũng vậy, với các bất đẳng thức giữa các giá trị được đảo chiều.
:::

Đồ thị của $f$ và $f^{-1}$ trong @fig:finv-mirror và @fig:finv-cube chỉ cắt nhau trên đường thẳng $y = x$. Với các hàm số đồng biến thì điều này luôn đúng.

::: proposition prop:finv-meet (Nơi hai đồ thị cắt nhau)
Cho $f$ đồng biến. Khi đó $f(a) = f^{-1}(a)$ khi và chỉ khi $f(a) = a$. Vậy đồ thị của $f$ và $f^{-1}$ chỉ cắt nhau tại các điểm của đường thẳng $y = x$.
:::

::: proof
Nếu $f(a) = a$ thì $f^{-1}(a) = a$ theo @def:finv-inverse, nên $f(a) = f^{-1}(a)$. Ngược lại, giả sử $f(a) = f^{-1}(a) = b$. Khi đó $f(b) = a$. Nếu $a < b$ thì $f(a) < f(b)$ vì $f$ đồng biến, tức là $b < a$, là sai. Nếu $b < a$ thì $f(b) < f(a)$, tức là $a < b$, cũng sai. Vậy $a = b$, và $f(a) = a$.
:::

Vậy với một hàm số đồng biến $f$, phương trình $f(x) = f^{-1}(x)$ cũng chính là phương trình dễ hơn $f(x) = x$. Đó là các điểm bất động của Chương 5.

::: pitfall pit:finv-meet-off (Hàm số nghịch biến có thể cắt nhau ngoài đường thẳng)
@prop:finv-meet cần một hàm số đồng biến. Cho $f(x) = -x^3$. Nó nghịch biến, và $f^{-1}(x) = -\sqrt[3]{x}$. Ở đây $f(1) = -1$ và $f^{-1}(1) = -1$, nên hai đồ thị cắt nhau tại $(1, -1)$, một điểm không nằm trên đường thẳng $y = x$. Tương tự, chúng cắt nhau tại $(-1, 1)$, và cả tại $(0, 0)$ trên đường thẳng. @fig:finv-meet cho thấy ba điểm chung đó.
:::

::: figure fig:finv-meet {fig=s17-finv-meet width=0.6}
Đồ thị của $y = -x^3$ (nét liền) và $y = -\sqrt[3]{x}$ (nét đứt) cắt nhau tại $(-1, 1)$, $(0, 0)$ và $(1, -1)$. Hai trong ba điểm này nằm ngoài đường thẳng $y = x$ (nét chấm).
:::

::: check chk:finv-mirror
1. Các điểm $(0, 2)$, $(1, 3)$ và $(3, 11)$ nằm trên đồ thị của một hàm số đơn ánh $f$. Hãy cho ba điểm của đồ thị của $f^{-1}$.
2. Đồ thị của $f$ là đường thẳng đi qua $(0, -2)$ với hệ số góc 4. Tìm hệ số góc và một điểm của đồ thị của $f^{-1}$, và một công thức cho $f^{-1}$.
3. Cho $f(x) = x^3 + x - 8$. Không cần công thức cho $f^{-1}$, hãy tìm điểm mà đồ thị của $f$ và $f^{-1}$ cắt nhau.
:::
