---
title: Dạng bậc 1
source: content/N2-multivariable-calculus/16-differential-forms/02-df-one-forms.md
source_hash: "164bfaa9"
translator: agent
reviewed_by: ""
---

Trong chương này, $U$ là một tập mở trong $\mathbb{R}^n$, với các tọa độ $x_1, \dots, x_n$. Trong mặt phẳng và trong không gian, ta cũng viết $x, y, z$. Một trường vectơ trên $U$ cho một vectơ tại mỗi điểm. Một dạng bậc 1 cho, tại mỗi điểm, một hàm tuyến tính biến một vectơ thành một số.

## Định nghĩa

::: definition def:differential-1-form (1-dạng vi phân)
Một **1-dạng** trên $U$ là một biểu thức
$$ \omega = a_1 \, dx_1 + a_2 \, dx_2 + \dots + a_n \, dx_n , $$
trong đó các hệ số $a_1, \dots, a_n$ là các hàm trên $U$. Dạng thuộc lớp $C^k$ nếu các hệ số của nó thuộc lớp đó. Tại một điểm $\mathbf{x} \in U$, dạng biến một vectơ $\mathbf{v} \in \mathbb{R}^n$ thành số
$$ \omega(\mathbf{x})(\mathbf{v}) = a_1(\mathbf{x}) \, v_1 + a_2(\mathbf{x}) \, v_2 + \dots + a_n(\mathbf{x}) \, v_n . $$ {#eq:df-one-form-value}
:::

::: lean def:differential-1-form
:::

Đặc biệt, $dx_i(\mathbf{v}) = v_i$: dạng $dx_i$ biến một vectơ thành tọa độ thứ $i$ của nó. Tại mỗi điểm, $\omega(\mathbf{x})$ là một hàm tuyến tính trên $\mathbb{R}^n$, một vectơ hàng, trong khi một trường vectơ cho một vectơ cột.

Ví dụ đầu tiên là vi phân của một hàm. Cho $f$ thuộc lớp $C^1$ trên $U$. [Vi phân]{.idx} của nó là 1-dạng
$$ df = \frac{\partial f}{\partial x_1} \, dx_1 + \dots + \frac{\partial f}{\partial x_n} \, dx_n . $$ {#eq:df-differential}
Theo @def:total-derivative, $df(\mathbf{x})(\mathbf{v}) = Df(\mathbf{x}) \, \mathbf{v}$, tốc độ thay đổi của $f$ tại $\mathbf{x}$ theo hướng $\mathbf{v}$. Với hàm tọa độ $f(\mathbf{x}) = x_i$, công thức cho $d(x_i) = dx_i$. Vậy ký hiệu $dx_i$ là vi phân của tọa độ thứ $i$, và cách ký hiệu là nhất quán.

## Một hình ảnh

Một hàm tuyến tính $\mathbf{v} \mapsto \omega(\mathbf{x})(\mathbf{v})$ trên mặt phẳng có các đường mức song song. Vẽ các đường mà tại đó nó nhận các giá trị $0, \pm 1, \pm 2, \dots$, tại điểm $\mathbf{x}$. Khi đó giá trị trên một vectơ $\mathbf{v}$ xấp xỉ số đường mà $\mathbf{v}$ cắt qua, được đếm có dấu. @fig:df-one-form-levels cho thấy điều này với dạng $2 \, dx + dy$, và với vi phân của $f(x, y) = x^2 + y^2$. Với $df$, các chồng đường ngắn tại các điểm khớp lại với nhau thành các đường mức của $f$, và tích phân của $df$ dọc theo một đường cong đếm các đường mức mà đường cong cắt qua.

::: figure fig:df-one-form-levels {fig=n2-one-form-levels width=0.95}
(a) 1-dạng $2 \, dx + dy$ tại một điểm, được vẽ thành các đường mức của $\mathbf{v} \mapsto 2 v_1 + v_2$ tại các giá trị $-2, \dots, 3$. Vectơ $\mathbf{v} = (1, 1)$ cắt qua ba đường, và $(2 \, dx + dy)(\mathbf{v}) = 3$. (b) Vi phân của $f(x, y) = x^2 + y^2$, được vẽ thành các đường tròn mức $f = 1, 2, \dots, 8$. Đường cong từ $f = 1$ đến $f = 8$ cắt qua bảy đường tròn, và tích phân của $df$ dọc theo nó là $8 - 1 = 7$.
:::

## Tích phân đường của 1-dạng

Một 1-dạng là thứ mà ta lấy tích phân dọc theo một đường cong.

::: definition def:df-line-integral-form (Tích phân của một 1-dạng dọc theo một đường cong)
Cho $\omega = a_1 \, dx_1 + \dots + a_n \, dx_n$ là một 1-dạng liên tục trên $U$, và cho $\boldsymbol{\gamma} \colon [a, b] \to U$ là một đường cong trơn từng khúc. Tích phân của $\omega$ dọc theo $\boldsymbol{\gamma}$ là
$$ \int_{\boldsymbol{\gamma}} \omega = \int_a^b \omega(\boldsymbol{\gamma}(t))\big( \boldsymbol{\gamma}'(t) \big) \, dt = \int_a^b \sum_{i=1}^{n} a_i(\boldsymbol{\gamma}(t)) \, \gamma_i'(t) \, dt , $$ {#eq:df-line-integral}
với tổng lấy trên các khúc trơn như trong @def:line-integral-vector.
:::

::: lean def:df-line-integral-form
:::

So sánh @eq:df-line-integral với @eq:li-vector. Nếu $\mathbf{F} = (a_1, \dots, a_n)$, thì $\int_{\boldsymbol{\gamma}} \omega = \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r}$. Vậy ký hiệu $\int P \, dx + Q \, dy$ của Chương 12 chính là tích phân của một 1-dạng, và mỗi trường vectơ $\mathbf{F}$ cho 1-dạng $F_1 \, dx_1 + \dots + F_n \, dx_n$, dạng công của $\mathbf{F}$. Định lý gradient giờ được viết là
$$ \int_{\boldsymbol{\gamma}} df = f(\boldsymbol{\gamma}(b)) - f(\boldsymbol{\gamma}(a)) . $$ {#eq:df-gradient-theorem}
Nếu trường và 1-dạng mang cùng các số, vì sao cần cả hai? Trường là thứ ta vẽ bằng mũi tên, còn dạng là thứ ta lấy tích phân. Hai đối tượng này ứng xử khác nhau khi ta đổi tọa độ: các hệ số của một dạng thay đổi theo các hàng của ma trận Jacobi, như $dx_i$ trong @sec:df-pullback. Tích vô hướng của $\mathbb{R}^n$ biến cái này thành cái kia, và một dạng không cần tích vô hướng.

::: example ex:df-one-form (Một 1-dạng và tích phân của nó)
Cho $\omega = y \, dx + x \, dy$ trên $\mathbb{R}^2$. Tại điểm $(1, 2)$ và trên vectơ $\mathbf{v} = (3, -1)$, nó cho $2 \cdot 3 + 1 \cdot (-1) = 5$. Dọc theo $\boldsymbol{\gamma}(t) = (t, t^2)$ với $0 \le t \le 1$, ta có $\boldsymbol{\gamma}'(t) = (1, 2t)$, và
$$ \int_{\boldsymbol{\gamma}} \omega = \int_0^1 \big( t^2 \cdot 1 + t \cdot 2t \big) \, dt = 1 . $$
Ở đây $\omega = d(xy)$, và định lý gradient cho cùng một số: $xy$ bằng 1 tại $(1, 1)$ và bằng 0 tại $(0, 0)$. Dạng $\eta = -y \, dx + x \, dy$ không phải là vi phân của một hàm: tích phân của nó dọc theo đường tròn đơn vị $(\cos t, \sin t)$, $0 \le t \le 2\pi$, là $\int_0^{2\pi} (\sin^2 t + \cos^2 t) \, dt = 2\pi$, chứ không phải 0.
:::

::: check chk:df-one-forms
1. Tính giá trị của $\omega = x \, dy - y \, dx$ tại điểm $(1, 1)$ trên vectơ $(2, 3)$.
2. Tính $df$ với $f(x, y, z) = x e^{yz}$.
3. Tính $\int_{\boldsymbol{\gamma}} z \, dx + x \, dy + y \, dz$ dọc theo đường xoắn ốc $\boldsymbol{\gamma}(t) = (\cos t, \sin t, t)$, $0 \le t \le 2\pi$.
:::
