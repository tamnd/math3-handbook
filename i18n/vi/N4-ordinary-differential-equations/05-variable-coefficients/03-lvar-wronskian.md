---
title: Định thức Wronski và công thức Abel
source: content/N4-ordinary-differential-equations/05-variable-coefficients/03-lvar-wronskian.md
source_hash: "00ad61be"
translator: agent
reviewed_by: ""
---

Theo @thm:lvar-dimension, $n$ nghiệm tạo thành một hệ nghiệm cơ bản đúng khi các giá trị của chúng tại một điểm độc lập, và đây là một phép thử bằng định thức. Công thức Abel cho biết định thức này thay đổi thế nào theo thời gian. Nó không cần biết gì về các nghiệm, chỉ cần vết của $A$.

## Định thức Wronski

::: definition def:lvar-wronskian (Định thức Wronski)
**Định thức Wronski** của $n$ hàm $\mathbf{x}_1, \dots, \mathbf{x}_n \colon J \to \mathbb{R}^n$ là hàm
$$ W(t) = \det \big[ \mathbf{x}_1(t) \; \cdots \; \mathbf{x}_n(t) \big] . $$
Định thức Wronski của $n$ hàm $y_1, \dots, y_n \colon J \to \mathbb{R}$ thuộc lớp $C^{n-1}$ là
$$ W(y_1, \dots, y_n)(t) = \det \begin{bmatrix} y_1(t) & \cdots & y_n(t) \\ y_1'(t) & \cdots & y_n'(t) \\ \vdots & & \vdots \\ y_1^{(n-1)}(t) & \cdots & y_n^{(n-1)}(t) \end{bmatrix} . $$ {#eq:lvar-wronskian-scalar}
:::

::: lean def:lvar-wronskian
:::

Dạng thứ hai là dạng thứ nhất áp dụng cho các vectơ $(y_k, y_k', \dots, y_k^{(n-1)})$, chính là các trạng thái của hệ đồng hành. Với hai hàm, $W(y_1, y_2) = y_1 y_2' - y_1' y_2$. Với $n$ vectơ trong $\mathbb{R}^n$, định thức là thể tích có dấu của hình hộp mà chúng căng nên, nên $W(t)$ là thể tích có dấu của hình hộp căng bởi các vectơ nghiệm tại thời điểm $t$.

## Công thức Abel

::: theorem thm:lvar-abel (Công thức Abel) {lean="none: thư viện này chỉ có công thức cho hai nghiệm của phương trình cấp hai, chưa có công thức cho hệ tuyến tính"}
Cho $X$ là một nghiệm của $X' = A(t) X$ trên $J$, và cho $W = \det X$. Với $s, t \in J$,
$$ W(t) = W(s) \exp \int_s^t \operatorname{tr} A(r) \, dr . $$ {#eq:lvar-abel}
Với $n$ nghiệm $y_1, \dots, y_n$ của @eq:lvar-order-n với $g = 0$,
$$ W(y_1, \dots, y_n)(t) = W(y_1, \dots, y_n)(s) \exp \Big( -\int_s^t p_{n-1}(r) \, dr \Big) . $$ {#eq:lvar-abel-order-n}
:::

::: proof
Khẳng định thứ nhất là @lem:dep-det của Chương 4, bổ đề lấy đạo hàm định thức theo từng hàng. Với khẳng định thứ hai, các vectơ $(y_k, \dots, y_k^{(n-1)})$ là nghiệm của hệ đồng hành. Ma trận đồng hành có các phần tử $1$ ở trên đường chéo và hàng cuối $(-p_0, \dots, -p_{n-1})$, nên phần tử khác không duy nhất trên đường chéo của nó là $-p_{n-1}$ và vết của nó là $-p_{n-1}$.
:::

Với một phương trình cấp hai $y'' + p(t) y' + q(t) y = 0$, công thức có dạng
$$ y_1 y_2' - y_1' y_2 = C \exp\Big( -\int p \Big) , $$ {#eq:lvar-abel-two}
và đây là dạng mà Abel đã tìm ra (@exr:lvar-abel-direct). Hệ số $q$ không xuất hiện. Nói riêng, nếu $p = 0$, như với $y'' + q(t) y = 0$, thì định thức Wronski của hai nghiệm là hằng.

::: proposition prop:lvar-wronskian-zero (Định thức Wronski của các nghiệm hoặc không có không điểm, hoặc bằng không) {lean="none: thư viện này chỉ có trường hợp hai nghiệm của một phương trình cấp hai, chưa có trường hợp tổng quát"}
Cho $\mathbf{x}_1, \dots, \mathbf{x}_n$ là các nghiệm của @eq:lvar-homogeneous trên $J$ với định thức Wronski $W$. Hoặc $W(t) = 0$ với mọi $t \in J$, hoặc $W(t) \ne 0$ với mọi $t \in J$. Trường hợp thứ hai xảy ra đúng khi $\mathbf{x}_1, \dots, \mathbf{x}_n$ là một hệ nghiệm cơ bản. Điều tương tự đúng với $n$ nghiệm của một phương trình thuần nhất cấp $n$.
:::

::: proof
Hàm mũ trong @eq:lvar-abel không có không điểm, nên $W(t) = 0$ tại một $t$ kéo theo $W = 0$ ở mọi nơi. Theo @thm:lvar-dimension, các nghiệm là một cơ sở đúng khi các giá trị của chúng tại một điểm là một cơ sở của $\mathbb{R}^n$, tức là khi $W$ không triệt tiêu tại đó. Với một phương trình cấp $n$, áp dụng điều này cho hệ đồng hành.
:::

::: example ex:lvar-airy-wronskian (Định thức Wronski của các hàm Airy)
Phương trình Airy $y'' - ty = 0$ có $p_1 = 0$, nên $W(\mathrm{Ai}, \mathrm{Bi})$ là hằng. Tại $t = 0$, nó bằng
$$ \mathrm{Ai}(0) \, \mathrm{Bi}'(0) - \mathrm{Ai}'(0) \, \mathrm{Bi}(0) = 0.35503 \cdot 0.44829 + 0.25882 \cdot 0.61493 = 0.31831 , $$
tức là $1/\pi$ chính xác tới năm chữ số. Chương 6 chứng minh $W(\mathrm{Ai}, \mathrm{Bi}) = 1/\pi$ từ các giá trị chính xác. Đây là định thức của hệ cho $c_1, c_2$ trong @sec:lvar-solution-space. Với $t > 0$ lớn, đẳng thức này nói rằng $\mathrm{Bi}$ phải tăng với cùng tốc độ mà $\mathrm{Ai}$ giảm, vì $\mathrm{Ai}\,\mathrm{Bi}' - \mathrm{Ai}'\,\mathrm{Bi}$ luôn bằng $1/\pi$.
:::

@fig:lvar-wronskian cho thấy ý nghĩa của công thức với $y'' + \frac{t}{4} y' + y = 0$. Ở đây $p = t/4$, nên $W(t) = W(0) e^{-t^2/8}$. Hình bình hành căng bởi hai vectơ nghiệm quay và thay đổi hình dạng, và diện tích của nó co lại đúng theo thừa số này.

::: figure fig:lvar-wronskian {fig=n4-lvar-wronskian width=0.95}
Các nghiệm $y_1$, $y_2$ của $y'' + \frac{t}{4} y' + y = 0$ với $(y_1, y_1')(0) = (1, 0)$ và $(y_2, y_2')(0) = (0, 1)$. Mỗi khung vẽ các vectơ $(y_1, y_1')$ và $(y_2, y_2')$ trong mặt phẳng $(y, y')$ và hình bình hành mà chúng căng nên, tại $t = 0$, $1.5$ và $3$. Các diện tích là $1$, $0.755$ và $0.325$, các giá trị của $e^{-t^2/8}$, đúng như công thức Abel dự đoán.
:::

## Các hàm không phải là nghiệm

Với các hàm tùy ý, chỉ còn lại một chiều. Nếu $W(y_1, \dots, y_n)(t_0) \ne 0$ tại một điểm thì các hàm độc lập. Có thể lấy đạo hàm một hệ thức $\sum c_k y_k = 0$ trên $J$ thêm $n - 1$ lần. Việc này cho một hệ tuyến tính đối với các $c_k$ với ma trận của @eq:lvar-wronskian-scalar tại $t_0$, nên mọi $c_k = 0$. Chiều ngược lại sai.

::: example ex:lvar-wronskian-counter (Các hàm độc lập có định thức Wronski bằng không)
Cho $y_1(t) = t^3$ và $y_2(t) = t^2 |t|$ trên $\mathbb{R}$. Cả hai đều thuộc lớp $C^2$, với $y_2' = 3t|t|$ và $y_2'' = 6|t|$. Định thức Wronski của chúng là
$$ t^3 \cdot 3t|t| - 3t^2 \cdot t^2 |t| = 0 \qquad \text{với mọi } t . $$
Nhưng chúng độc lập trên $\mathbb{R}$: $y_2 = y_1$ với $t > 0$ và $y_2 = -y_1$ với $t < 0$, nên không có hằng số $c$ nào cho $y_2 = c y_1$. Theo @prop:lvar-wronskian-zero, chúng không phải là hai nghiệm của cùng một phương trình $y'' + p y' + q y = 0$ với $p$ và $q$ liên tục trên $\mathbb{R}$.
:::

::: check chk:lvar-wronskian
1. Tính $W(1, t, t^2)$.
2. Hai nghiệm của $y'' + \frac{1}{t} y' + q(t) y = 0$ trên $(0, \infty)$ có $W(1) = 2$. Tìm $W(t)$.
3. $\sin t$ và $t \sin t$ có thể là nghiệm của cùng một phương trình $y'' + p(t) y' + q(t) y = 0$ trên $\mathbb{R}$ với $p$ và $q$ liên tục không?
:::
