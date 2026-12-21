---
title: Phương trình biến phân
source: content/N4-ordinary-differential-equations/04-dependence/03-dep-variational.md
source_hash: "0e85f1fd"
translator: agent
reviewed_by: ""
---

Tính liên tục nói rằng một thay đổi nhỏ của giá trị ban đầu cho một thay đổi nhỏ của nghiệm. Câu hỏi tiếp theo là thay đổi đó lớn bao nhiêu, ở cấp một. Nếu nghiệm $\mathbf{x}(t; \boldsymbol{\xi})$ khả vi theo $\boldsymbol{\xi}$ thì $\mathbf{x}(t; \boldsymbol{\xi} + \mathbf{h}) \approx \mathbf{x}(t; \boldsymbol{\xi}) + X(t) \mathbf{h}$ với ma trận Jacobi $X(t) = D_{\boldsymbol{\xi}} \mathbf{x}(t; \boldsymbol{\xi})$. Mục này tìm một phương trình cho $X(t)$. Mục tiếp theo chứng minh rằng đạo hàm tồn tại.

## Một phép tính hình thức

Cho $\mathbf{f}$ liên tục trên $U$, và cho ma trận Jacobi $D_{\mathbf{x}} \mathbf{f}$ của nó theo biến $\mathbf{x}$ tồn tại và liên tục trên $U$. Tạm giả sử rằng nghiệm $\mathbf{x}(t; \boldsymbol{\xi})$ với $\mathbf{x}(t_0; \boldsymbol{\xi}) = \boldsymbol{\xi}$ thuộc lớp $C^2$ theo $(t, \boldsymbol{\xi})$. Lấy đạo hàm phương trình
$$ \frac{\partial}{\partial t} \mathbf{x}(t; \boldsymbol{\xi}) = \mathbf{f}\big(t, \mathbf{x}(t; \boldsymbol{\xi})\big) $$
theo $\boldsymbol{\xi}$. Theo quy tắc dây chuyền (@thm:chain-rule-rn) vế phải cho $D_{\mathbf{x}} \mathbf{f}(t, \mathbf{x}(t; \boldsymbol{\xi})) \, D_{\boldsymbol{\xi}} \mathbf{x}(t; \boldsymbol{\xi})$. Ở vế trái hai đạo hàm giao hoán, như với mọi hàm thuộc lớp $C^2$. Điều kiện ban đầu $\mathbf{x}(t_0; \boldsymbol{\xi}) = \boldsymbol{\xi}$ cho $D_{\boldsymbol{\xi}} \mathbf{x}(t_0; \boldsymbol{\xi}) = I$. Vậy $X(t) = D_{\boldsymbol{\xi}} \mathbf{x}(t; \boldsymbol{\xi})$ là nghiệm của một hệ tuyến tính với một ma trận cho trước và một giá trị ban đầu cho trước.

::: definition def:dep-variational (Phương trình biến phân)
Cho $D_{\mathbf{x}} \mathbf{f}$ liên tục trên $U$, và cho $\mathbf{x}$ là một nghiệm của $\mathbf{x}' = \mathbf{f}(t, \mathbf{x})$ trên một khoảng mở $J$ với $t_0 \in J$. Hệ tuyến tính
$$ X' = A(t) X , \qquad A(t) = D_{\mathbf{x}} \mathbf{f}\big(t, \mathbf{x}(t)\big) , \qquad X(t_0) = I , $$ {#eq:dep-variational}
với một ma trận $n \times n$ $X(t)$, là **phương trình biến phân** dọc theo $\mathbf{x}$.
:::

::: lean def:dep-variational
:::

Ma trận $A(t)$ liên tục trên $J$, vì $D_{\mathbf{x}} \mathbf{f}$ và $\mathbf{x}$ liên tục. Hệ @eq:dep-variational là một hệ tuyến tính cho $n^2$ phần tử của $X$, và nó thỏa điều kiện tăng trưởng @eq:exu-linear-growth với $a = 0$ và $b = \lVert A(t) \rVert$. Vậy theo @prop:exu-linear-growth nó có đúng một nghiệm trên toàn $J$. Cột thứ $j$ của nó $\mathbf{v}(t) = X(t) \mathbf{e}_j$ là nghiệm của hệ $\mathbf{v}' = A(t) \mathbf{v}$ với $\mathbf{v}(t_0) = \mathbf{e}_j$, và $X(t) \mathbf{h}$ là nghiệm của hệ này với giá trị ban đầu $\mathbf{h}$.

Hệ $\mathbf{v}' = A(t) \mathbf{v}$ là phần tuyến tính của phương trình dọc theo nghiệm. Nếu $\mathbf{y} = \mathbf{x} + \mathbf{v}$ là một nghiệm thứ hai thì
$$ \mathbf{v}' = \mathbf{f}(t, \mathbf{x} + \mathbf{v}) - \mathbf{f}(t, \mathbf{x}) = A(t) \mathbf{v} + \mathbf{r}(t) , $$
trong đó $\mathbf{r}$ nhỏ so với $\mathbf{v}$ theo định nghĩa của đạo hàm. Bỏ $\mathbf{r}$ ta được phương trình biến phân. Tên gọi này đến từ phép tính biến phân, nơi một thay đổi nhỏ của một đường cong được gọi là một biến phân.

Tại một điểm cân bằng $\mathbf{f}(\mathbf{x}^*) = \mathbf{0}$ của một hệ ôtônôm, nghiệm là hằng và $A = D\mathbf{f}(\mathbf{x}^*)$ cũng vậy. Khi đó phương trình biến phân là hệ tuyến tính $X' = AX$ của Chương 2, với nghiệm $X(t) = e^{(t - t_0) A}$. Chương 9 so sánh các nghiệm gần $\mathbf{x}^*$ với các nghiệm của hệ tuyến tính này. Dọc theo một nghiệm chuyển động, $A(t)$ phụ thuộc vào $t$, và nói chung ta cần lý thuyết của Chương 5 để nói thêm. Trong các ví dụ dưới đây ta giải được nó.

## Các ví dụ

::: example ex:dep-variational-linear (Một hệ tuyến tính)
Với $\mathbf{x}' = B \mathbf{x}$ với một ma trận hằng $B$, $A(t) = B$ dọc theo mọi nghiệm, và $X(t) = e^{(t - t_0) B}$. Ở đây nghiệm là $\mathbf{x}(t; \boldsymbol{\xi}) = e^{(t - t_0) B} \boldsymbol{\xi}$, một ánh xạ tuyến tính của $\boldsymbol{\xi}$, và đạo hàm của nó là chính ma trận đó. Phép xấp xỉ $\mathbf{x}(t; \boldsymbol{\xi} + \mathbf{h}) \approx \mathbf{x}(t; \boldsymbol{\xi}) + X(t) \mathbf{h}$ là chính xác với một hệ tuyến tính.
:::

::: example ex:dep-variational-logistic (Phương trình logistic)
Phương trình $x' = x(1 - x)$ có dòng
$$ \varphi_t(\xi) = \frac{\xi e^t}{1 - \xi + \xi e^t} , $$
với đạo hàm
$$ \frac{\partial \varphi_t}{\partial \xi}(\xi) = \frac{e^t (1 - \xi + \xi e^t) - \xi e^t (e^t - 1)}{(1 - \xi + \xi e^t)^2} = \frac{e^t}{(1 - \xi + \xi e^t)^2} . $$
Phương trình biến phân là $X' = (1 - 2x(t)) X$, $X(0) = 1$, với nghiệm $X(t) = \exp \int_0^t (1 - 2x(s)) \, ds$. Với $\xi = \tfrac12$ nghiệm là $x(t) = e^t/(1 + e^t)$, và $\int_0^t (1 - 2x) = t - 2 \log(1 + e^t) + 2 \log 2$. Vậy $X(t) = 4 e^t / (1 + e^t)^2$, đó là công thức trên tại $\xi = \tfrac12$.

Với $t$ lớn, $X(t) \approx 4 e^{-t}$. Hai nghiệm xuất phát gần $\tfrac12$ xích lại gần nhau với tốc độ $e^{-t}$, vì cả hai đều dần tới điểm cân bằng $1$, nơi $f'(1) = -1$. Tại điểm cân bằng $0$ phương trình biến phân là $X' = X$, và $X(t) = e^t$: các nghiệm gần đó rời xa nhau.
:::

::: example ex:dep-variational-velocity (Vận tốc là nghiệm của phương trình biến phân)
Cho $\mathbf{f}$ thuộc lớp $C^1$ trên $W$ và ôtônôm, và cho $\mathbf{x}(t) = \varphi_t(\boldsymbol{\xi})$. Theo quy tắc dây chuyền
$$ \frac{d}{dt} \mathbf{f}(\mathbf{x}(t)) = D\mathbf{f}(\mathbf{x}(t)) \, \mathbf{x}'(t) = A(t) \, \mathbf{f}(\mathbf{x}(t)) . $$
Vậy $\mathbf{v}(t) = \mathbf{f}(\mathbf{x}(t))$ là nghiệm của hệ tuyến tính với giá trị ban đầu $\mathbf{f}(\boldsymbol{\xi})$, và $X(t) \mathbf{f}(\boldsymbol{\xi}) = \mathbf{f}(\varphi_t(\boldsymbol{\xi}))$. Điều này có lý do. Dịch điểm xuất phát dọc theo quỹ đạo, từ $\boldsymbol{\xi}$ tới $\varphi_s(\boldsymbol{\xi})$, sẽ dịch nghiệm dọc theo quỹ đạo một khoảng thời gian như nhau: $\varphi_t(\varphi_s(\boldsymbol{\xi})) = \varphi_{t + s}(\boldsymbol{\xi})$. Đạo hàm theo $s$ tại $s = 0$ ở cả hai vế là vận tốc.

Nếu quỹ đạo tuần hoàn với chu kỳ $T$ thì $\varphi_T(\boldsymbol{\xi}) = \boldsymbol{\xi}$, và $X(T) \mathbf{f}(\boldsymbol{\xi}) = \mathbf{f}(\boldsymbol{\xi})$. Vậy $X(T)$ có trị riêng $1$ khi $\mathbf{f}(\boldsymbol{\xi}) \ne \mathbf{0}$. Các trị riêng khác của $X(T)$ quyết định xem các quỹ đạo gần đó có tiến tới quỹ đạo tuần hoàn không, và Chương 11 dùng chúng.
:::

::: example ex:dep-variational-pendulum (Con lắc)
Với con lắc @eq:exu-pendulum phương trình biến phân là
$$ X' = \begin{bmatrix} 0 & 1 \\ -\cos x_1(t) & 0 \end{bmatrix} X . $$
Dọc theo điểm cân bằng $(0, 0)$ nó là $X' = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix} X$, với phép quay $X(t) = \begin{bmatrix} \cos t & \sin t \\ -\sin t & \cos t \end{bmatrix}$. Dọc theo điểm cân bằng $(\pi, 0)$ nó là $X' = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} X$, với $X(t) = \begin{bmatrix} \cosh t & \sinh t \\ \sinh t & \cosh t \end{bmatrix}$, ma trận này tăng như $e^t$. Gần điểm cân bằng dưới các sai số nhỏ vẫn nhỏ, còn gần điểm cân bằng trên chúng tăng lên.

Dọc theo nghiệm với $\mathbf{x}(0) = (1, 0)$ không có công thức, nhưng một máy tính giải phương trình biến phân cùng với con lắc, như một hệ $2 + 4 = 6$ phương trình. Phương pháp Runge-Kutta cổ điển với $3000$ bước cho tại $t = 1.5$
$$ \varphi_{1.5}(1, 0) \approx (0.167, -0.944) , \qquad X(1.5) \approx \begin{bmatrix} 0.362 & 1.122 \\ -0.828 & 0.197 \end{bmatrix} . $$
Định thức của $X(1.5)$ bằng $1$ với mọi chữ số được hiển thị. @sec:dep-liouville giải thích tại sao.
:::

@fig:dep-variational cho thấy ý nghĩa của ma trận $X(1.5)$. Một hình vuông các giá trị ban đầu quanh $(1, 0)$ được dòng mang tới một miền cong. Ánh xạ $\mathbf{p} \mapsto \varphi_{1.5}(1, 0) + X(1.5)(\mathbf{p} - (1, 0))$ mang nó tới một hình bình hành gần như phủ miền cong. Hai ảnh khác nhau nhiều nhất khoảng $0.11$ trên biên, với một hình vuông cạnh $0.6$. Với một hình vuông có kích thước bằng một nửa, hiệu giảm khoảng $4$ lần, vì sai số của một xấp xỉ tuyến tính là cấp hai.

::: figure fig:dep-variational {fig=n4-dep-variational width=0.6}
Dòng của con lắc tại thời điểm $1.5$. Hình vuông xám $Q$ cạnh $0.6$ quanh $(1, 0)$ được mang tới miền xanh $\varphi_{1.5}(Q)$, dọc theo quỹ đạo của tâm (đường cong mảnh). Hình bình hành nét đứt là ảnh của $Q$ qua xấp xỉ tuyến tính từ phương trình biến phân. Hai ảnh khác nhau nhiều nhất khoảng $0.11$, và cả hai đều có diện tích $0.36$ của hình vuông.
:::

## Cách tính

Phương trình biến phân cần nghiệm $\mathbf{x}(t)$ trong ma trận $A(t)$ của nó. Vì vậy một chương trình giải cả hai cùng lúc, như một hệ cho $(\mathbf{x}, X)$ với $n + n^2$ ẩn:
$$ \mathbf{x}' = \mathbf{f}(t, \mathbf{x}) , \qquad X' = D_{\mathbf{x}} \mathbf{f}(t, \mathbf{x}) X , \qquad \mathbf{x}(t_0) = \boldsymbol{\xi} , \quad X(t_0) = I . $$
Chương trình cho @fig:dep-variational làm việc này và kiểm tra kết quả với các thương sai phân $\big( \varphi_t(\boldsymbol{\xi} + \varepsilon \mathbf{e}_j) - \varphi_t(\boldsymbol{\xi} - \varepsilon \mathbf{e}_j) \big) / (2\varepsilon)$ với $\varepsilon = 10^{-6}$. Hai kết quả khớp nhau tới $10^{-5}$. Phương trình biến phân cho cả ma trận từ một lần chạy, mà không có sai số của thương sai phân.

Với một hướng $\mathbf{h}$ duy nhất, chỉ cần giải $\mathbf{v}' = A(t) \mathbf{v}$ với $\mathbf{v}(t_0) = \mathbf{h}$, một hệ có tổng cộng $2n$ ẩn. Điều này cho đạo hàm của nghiệm theo hướng $\mathbf{h}$.

::: check chk:dep-variational
1. Hãy viết phương trình biến phân của $x' = x^2$ dọc theo nghiệm $x(t) = 1/(1 - t)$, và giải nó.
2. Cho $\mathbf{f}(\mathbf{x}^*) = \mathbf{0}$. Nghiệm của phương trình biến phân dọc theo nghiệm hằng $\mathbf{x}^*$ là gì?
3. Tại sao phương trình biến phân là tuyến tính, ngay cả khi hệ không tuyến tính?
:::
