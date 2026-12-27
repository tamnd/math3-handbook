---
title: Đạo hàm của hàm ngược
source: content/N1-calculus/07-derivative/05-der-inverse.md
source_hash: "75dae06e"
translator: agent
reviewed_by: ""
---

Đồ thị của một hàm ngược là ảnh đối xứng của đồ thị hàm ban đầu qua đường thẳng $y = x$. Phép đối xứng này đổi chỗ hai tọa độ, nên nó đổi chỗ độ tăng và độ dời của mỗi cát tuyến. Một cát tuyến có hệ số góc $m \ne 0$ trở thành một cát tuyến có hệ số góc $1/m$, và điều tương tự đúng với các tiếp tuyến. @fig:der-inverse-derivative minh họa điều này cho $x^2$ và $\sqrt x$.

::: figure fig:der-inverse-derivative {fig=n1-inverse-derivative width=0.7}
Đồ thị của $f(x) = x^2$ trên $[0, 2]$ và của hàm ngược $\sqrt x$ trên $[0, 4]$, đối xứng với nhau qua đường chấm chấm $y = x$. Tiếp tuyến của $f$ tại $(1.5, 2.25)$ có hệ số góc 3. Ảnh đối xứng của nó là tiếp tuyến của $\sqrt x$ tại $(2.25, 1.5)$, với hệ số góc $\tfrac13$.
:::

::: theorem thm:inverse-derivative (Đạo hàm của hàm ngược)
Cho $f$ liên tục và đơn điệu ngặt trên một khoảng mở $I$, và cho $g : f(I) \to I$ là hàm ngược của nó. Cho $f$ khả vi tại $a \in I$ với $f'(a) \ne 0$. Khi đó $g$ khả vi tại $b = f(a)$, và
$$ g'(b) = \frac{1}{f'(a)} = \frac{1}{f'(g(b))} . $$
:::

::: proof
Giả sử $f$ tăng; với $f$ giảm, chứng minh tương tự. Theo @thm:continuous-inverse, $J = f(I)$ là một khoảng và $g$ liên tục trên $J$. Khoảng $J$ không có phần tử lớn nhất: nếu $f(x)$ là phần tử lớn nhất, thì một điểm $x' > x$ của khoảng mở $I$ sẽ cho $f(x') > f(x)$. Tương tự, $J$ không có phần tử nhỏ nhất, nên $J$ là một khoảng mở, và $g$ xác định gần $b$.

Đặt $Q(h) = \big(f(a + h) - f(a)\big)/h$ với $h \ne 0$ và $a + h \in I$, để $Q(h) \to f'(a)$ khi $h \to 0$. Cho $(k_n)$ là một dãy với $k_n \ne 0$, $b + k_n \in J$ và $k_n \to 0$. Đặt $h_n = g(b + k_n) - a$. Khi đó $h_n \ne 0$ vì $g$ là đơn ánh và $g(b) = a$, và $h_n \to 0$ vì $g$ liên tục tại $b$. Ngoài ra $f(a + h_n) = b + k_n$, nên
$$ \frac{g(b + k_n) - g(b)}{k_n} = \frac{h_n}{f(a + h_n) - f(a)} = \frac{1}{Q(h_n)} . $$
Theo @thm:sequential-criterion, $Q(h_n) \to f'(a)$, và vì $f'(a) \ne 0$, các quy tắc tính giới hạn cho $1/Q(h_n) \to 1/f'(a)$. Điều này đúng với mọi dãy $(k_n)$ như vậy, nên @thm:sequential-criterion cho $g'(b) = 1/f'(a)$.
:::

::: lean thm:inverse-derivative
:::

Điều kiện $f'(a) \ne 0$ là cần thiết. Hàm $x^3$ liên tục và tăng ngặt trên $\mathbb{R}$, với đạo hàm bằng 0 tại 0. Hàm ngược $\sqrt[3]{x}$ của nó có tiếp tuyến thẳng đứng tại 0 và không có đạo hàm tại đó (@sec:der-continuity). Qua phép đối xứng, một tiếp tuyến nằm ngang trở thành một tiếp tuyến thẳng đứng.

::: example ex:der-roots (Căn bậc n)
Cho $n \ge 2$. Hàm $f(x) = x^n$ liên tục và tăng ngặt trên khoảng mở $(0, \infty)$, và hàm ngược của nó là $g(y) = \sqrt[n]{y}$ trên $(0, \infty)$. Tại $a > 0$ ta có $f'(a) = n a^{n - 1} > 0$. Với $a = \sqrt[n]{b}$, định lý cho
$$ \big(\sqrt[n]{b}\big)' = \frac{1}{n \big(\sqrt[n]{b}\big)^{n - 1}} = \frac1n \, b^{\frac1n - 1} \quad \text{với } b > 0 , $$
trong đó $b^{1/n - 1} = \sqrt[n]{b} / b$. Với $n = 2$, đây là $1/(2\sqrt b)$, như trong @ex:der-from-definition. Với $n$ lẻ, công thức này cũng đúng với $b < 0$, còn tại $b = 0$ thì không có đạo hàm.
:::

Với $x > 0$ và các số nguyên $p$ và $q \ge 1$, đặt $x^{p/q} = \big(\sqrt[q]{x}\big)^p$. Các quy tắc về lũy thừa cho thấy số này chỉ phụ thuộc vào phân số $p/q$ chứ không phụ thuộc vào cách ta viết phân số đó, nên $x^r$ xác định với mọi số hữu tỉ $r$.

::: corollary cor:der-rational-power (Lũy thừa hữu tỉ)
Với mỗi số hữu tỉ $r$, hàm $x^r$ khả vi trên $(0, \infty)$, với $(x^r)' = r x^{r - 1}$.
:::

::: proof
Viết $r = p/q$ với các số nguyên $p$ và $q \ge 1$. Với $p \ge 1$, quy tắc dây chuyền với $f(u) = u^p$ và $u = \sqrt[q]{x}$ cho
$$ (x^{p/q})' = p \big(\sqrt[q]{x}\big)^{p - 1} \cdot \frac1q \, x^{\frac1q - 1} = \frac pq \, x^{\frac{p - 1}{q} + \frac1q - 1} = \frac pq \, x^{\frac pq - 1} . $$
Với $p = 0$, cả hai vế đều bằng 0. Với $p < 0$, quy tắc thương áp dụng cho $1/x^{-r}$ cho $-(-r)x^{-r - 1}/x^{-2r} = r x^{r - 1}$.
:::

::: lean cor:der-rational-power
:::

Vậy quy tắc lũy thừa $(x^r)' = r x^{r - 1}$ đúng với mọi số hữu tỉ $r$ trên $(0, \infty)$. Chương 16 định nghĩa $x^r$ với mọi số thực $r$ và chứng minh cùng quy tắc đó.

::: example ex:der-inverse (Hàm ngược không có công thức)
1. Hàm $f(x) = x^3 + x$ tăng ngặt trên $\mathbb{R}$, và hàm ngược $g$ của nó không có công thức đơn giản. Tuy vậy, $f(1) = 2$ và $f'(1) = 3 + 1 = 4$, nên $g'(2) = \tfrac14$.
2. Với $\exp$ của Chương 16, hàm thỏa mãn $\exp' = \exp$: hàm ngược $\ln$ của nó có $\ln'(y) = 1/\exp(\ln y) = 1/y$ với $y > 0$.
3. Với $\tan$ của Chương 16, hàm thỏa mãn $\tan' = 1 + \tan^2$ trên $(-\pi/2, \pi/2)$: hàm ngược $\arctan$ của nó có $\arctan'(y) = 1/(1 + y^2)$ với mọi $y$.
:::

::: pitfall pit:der-inverse-point
Trong $g'(b) = 1/f'(g(b))$, đạo hàm của $f$ được lấy tại điểm $a = g(b)$, không phải tại $b$. Trong @ex:der-inverse (1), $g'(2) = 1/f'(1) = \tfrac14$, còn $1/f'(2) = \tfrac1{13}$ là sai. Điểm $(2, 1)$ trên đồ thị của $g$ là ảnh đối xứng của điểm $(1, 2)$ trên đồ thị của $f$.
:::

::: check chk:der-inverse
1. Cho $f(x) = x^5 + 2x - 1$ và $g = f^{-1}$. Tính $g'(2)$.
2. Tính đạo hàm của $x^{2/3}$ trên $(0, \infty)$ và của $\sqrt[3]{x^2 + 1}$ trên $\mathbb{R}$.
3. Vì sao @thm:inverse-derivative không áp dụng được cho $f(x) = x^2$ trên $(-1, 1)$?
:::
