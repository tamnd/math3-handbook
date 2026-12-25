---
title: "Toán tử gần kề"
source: content/C4-optimization/10-proximal-methods/02-prox-operator.md
source_hash: "daa3136d"
translator: agent
reviewed_by: ""
---

Phương pháp hạ gradient với bước $t$ đi từ $v$ tới $v - t \nabla f(v)$, điểm cực tiểu của mô hình $f(v) + \langle \nabla f(v), x - v \rangle + \frac{1}{2t} \lVert x - v \rVert^2$. Toán tử gần kề giữ nguyên chính $f$ thay cho mặt phẳng tiếp xúc của nó. Trong mục này $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ là chính thường, lồi và đóng: miền xác định của nó khác rỗng và trên đồ thị của nó là một tập đóng (@sec:cvxf-conjugate). Giá trị $+\infty$ cho phép $f$ mang theo một ràng buộc.

## Định nghĩa

::: definition def:prox-operator (Toán tử gần kề)
Cho $f$ chính thường, lồi và đóng, và cho $\lambda > 0$. **Toán tử gần kề** của $\lambda f$ là ánh xạ
$$ \operatorname{prox}_{\lambda f}(v) = \operatorname*{argmin}_{x \in \mathbb{R}^n} \Big( f(x) + \frac{1}{2\lambda} \lVert x - v \rVert^2 \Big) , \qquad v \in \mathbb{R}^n . $$ {#eq:prox-operator}
:::

::: lean def:prox-operator
:::

Điểm $\operatorname{prox}_{\lambda f}(v)$ cân bằng hai mong muốn: một giá trị nhỏ của $f$, và một khoảng cách nhỏ tới $v$. Số $\lambda$ đặt ra sự cân bằng đó. Khi $\lambda \to 0$ điểm này tiến tới $v$, và khi $\lambda$ tăng nó dịch về phía một điểm cực tiểu của $f$. Cái tên đến từ J. Moreau [@moreau1965], người gọi điểm này là điểm gần kề của $v$. Ánh xạ này cũng được gọi là ánh xạ gần kề, và ta viết $\operatorname{prox}_f$ khi $\lambda = 1$.

::: proposition prop:prox-well-defined (Toán tử gần kề được xác định tốt) {lean="none: sự tồn tại của điểm cực tiểu cần một cận dưới afin cho một hàm lồi đóng, mà Mathlib chỉ cho khi miền của nó là đóng"}
Cho $f$ chính thường, lồi và đóng, và cho $\lambda > 0$. Với mỗi $v \in \mathbb{R}^n$ hàm $h(x) = f(x) + \frac{1}{2\lambda} \lVert x - v \rVert^2$ có đúng một điểm cực tiểu.
:::

::: proof
*Một hàm afin nằm dưới $f$.* Hàm liên hợp $f^*$ không bao giờ nhận giá trị $-\infty$, vì $f$ chính thường. Nếu $f^* = +\infty$ khắp nơi thì $f^{**} = -\infty$, mâu thuẫn với $f^{**} = f$ (@thm:cvxf-biconjugate). Vậy có một $y$ với $f^*(y) < \infty$, và @eq:cvxf-fenchel-young cho $f(x) \ge \langle y, x \rangle - f^*(y)$ với mọi $x$.

*Sự tồn tại.* Khi đó $h(x) \ge \langle y, x \rangle - f^*(y) + \frac{1}{2\lambda} \lVert x - v \rVert^2$, và vế phải tiến tới $+\infty$ khi $\lVert x \rVert \to \infty$. Lấy một điểm $x_0$ với $h(x_0) < \infty$. Tập $S = \{ x : h(x) \le h(x_0) \}$ khác rỗng và bị chặn, nên $m = \inf h$ hữu hạn. Chọn $x_j \in S$ với $h(x_j) \to m$. Trên $S$ các giá trị $f(x_j)$ nằm giữa cận afin và $h(x_0)$, nên có một dãy con với $x_j \to \bar x$ và $f(x_j) \to \varphi$. Các điểm $(x_j, f(x_j))$ nằm trong tập đóng $\operatorname{epi} f$, nên $(\bar x, \varphi)$ cũng vậy, và $f(\bar x) \le \varphi$. Do đó $h(\bar x) \le \varphi + \frac{1}{2\lambda} \lVert \bar x - v \rVert^2 = \lim h(x_j) = m$.

*Tính duy nhất.* Với mọi điểm $p$ và $q$,
$$ \Big\lVert \frac{p + q}{2} - v \Big\rVert^2 = \frac12 \lVert p - v \rVert^2 + \frac12 \lVert q - v \rVert^2 - \frac14 \lVert p - q \rVert^2 . $$
Nếu $p \ne q$ đều cực tiểu hóa $h$, thì đẳng thức này cùng với tính lồi của $f$ cho $h(\frac{p + q}{2}) < \frac12 h(p) + \frac12 h(q) = m$, điều không thể xảy ra.
:::

## Điều kiện dưới gradient

Một điểm $p$ là điểm gần kề của $v$ đúng khi gradient của số hạng bậc hai tại $p$ được cân bằng bởi một dưới gradient của $f$.

::: proposition prop:prox-characterization (Điều kiện dưới gradient)
Cho $f$ chính thường, lồi và đóng, và cho $\lambda > 0$. Khi đó $p = \operatorname{prox}_{\lambda f}(v)$ khi và chỉ khi
$$ \frac{v - p}{\lambda} \in \partial f(p) . $$ {#eq:prox-characterization}
:::

::: proof
Viết $g = (v - p)/\lambda$ và $h$ như trong @prop:prox-well-defined. Khai triển bình phương quanh $p$:
$$ \frac{1}{2\lambda} \lVert x - v \rVert^2 = \frac{1}{2\lambda} \lVert p - v \rVert^2 - \langle g, x - p \rangle + \frac{1}{2\lambda} \lVert x - p \rVert^2 . $$
Nếu $g \in \partial f(p)$ thì $f(x) \ge f(p) + \langle g, x - p \rangle$, và cộng lại ta được $h(x) \ge h(p) + \frac{1}{2\lambda} \lVert x - p \rVert^2 \ge h(p)$.

Ngược lại, cho $p$ cực tiểu hóa $h$, nên $p \in \operatorname{dom} f$. Cố định $x$ và $s \in (0, 1)$, và đặt $x_s = p + s(x - p)$. Tính lồi cho $f(x_s) \le f(p) + s (f(x) - f(p))$, và $h(x_s) \ge h(p)$ cùng với khai triển trên cho $f(x_s) - f(p) \ge s \langle g, x - p \rangle - \frac{s^2}{2\lambda} \lVert x - p \rVert^2$. Vậy $f(x) - f(p) \ge \langle g, x - p \rangle - \frac{s}{2\lambda} \lVert x - p \rVert^2$. Cho $s \to 0$: khi đó $g$ là một dưới gradient tại $p$.
:::

::: lean prop:prox-characterization
:::

::: proposition prop:prox-fixed-points (Điểm bất động)
Cho $f$ chính thường, lồi và đóng, và cho $\lambda > 0$. Một điểm $x$ thỏa mãn $x = \operatorname{prox}_{\lambda f}(x)$ khi và chỉ khi $x$ cực tiểu hóa $f$.
:::

::: proof
Theo @prop:prox-characterization với $v = p = x$, điểm $x$ là điểm bất động đúng khi $0 \in \partial f(x)$. Theo định nghĩa của dưới gradient, điều này nói rằng $f(y) \ge f(x)$ với mọi $y$.
:::

::: lean prop:prox-fixed-points
:::

Lặp lại ánh xạ này cho phương pháp điểm gần kề $x_{k+1} = \operatorname{prox}_{\lambda f}(x_k)$ của B. Martinet [@martinet1970] và R. Rockafellar [@rockafellar1976]. Nói chung mỗi bước của nó khó như chính bài toán, nên @sec:prox-gradient chỉ áp dụng toán tử cho một phần của hàm mà toán tử của phần đó dễ tính.

Ví dụ, cho $f(x) = \max(-x, 2x)$ trên $\mathbb{R}$, với $\partial f(0) = [-1, 2]$, và $\lambda = \frac12$. Tại $v = 2$, ứng viên $p = 1$ cho $(v - p)/\lambda = 2 = f'(1)$, nên $\operatorname{prox}_{\lambda f}(2) = 1$. Tại $v = \frac12$ ứng viên $p = 0$ cho $(v - p)/\lambda = 1 \in [-1, 2]$, nên $\operatorname{prox}_{\lambda f}(\frac12) = 0$. Mọi $v \in [-\frac12, 1]$ được đưa về điểm gãy $0$. @fig:prox-operator cho thấy hai bài toán cực tiểu.

::: figure fig:prox-operator {fig=c4-prox-operator width=1}
Toán tử gần kề của $f(x) = \max(-x, 2x)$ với $\lambda = \frac12$. Mỗi ô vẽ $f$ (nét liền), hàm bậc hai $(x - v)^2/(2\lambda)$ (nét đứt) và tổng của chúng, với điểm cực tiểu $p$ của tổng được đánh dấu. (a) Tại $v = 2$ tổng đạt cực tiểu tại $p = 1$, nơi $f$ trơn với độ dốc $2 = (v - p)/\lambda$. (b) Tại $v = \frac12$ cực tiểu nằm ở điểm gãy $p = 0$, và $(v - p)/\lambda = 1$ nằm trong $\partial f(0) = [-1, 2]$.
:::

## Các ví dụ

*Hàm chỉ thị của một tập.* Cho $C$ là một tập lồi đóng khác rỗng và $\iota_C$ là hàm chỉ thị của nó (@def:cvxf-indicator).

::: proposition prop:prox-indicator-projection (Toán tử gần kề của một hàm chỉ thị)
Với mọi $\lambda > 0$, $\operatorname{prox}_{\lambda \iota_C} = P_C$, phép chiếu lên $C$.
:::

::: proof
Hàm $\iota_C(x) + \frac{1}{2\lambda} \lVert x - v \rVert^2$ bằng $+\infty$ ngoài $C$ và bằng $\frac{1}{2\lambda} \lVert x - v \rVert^2$ trên $C$. Vậy điểm cực tiểu của nó là điểm của $C$ gần $v$ nhất, tức là $P_C(v)$ theo @thm:cvxs-projection.
:::

::: lean prop:prox-indicator-projection
:::

Vậy toán tử gần kề mở rộng phép chiếu từ tập sang hàm. Điều kiện @eq:prox-characterization trở thành $v - p \in \partial \iota_C(p)$, nón pháp tuyến của $C$ tại $p$, và đó chính là @eq:cvxs-obtuse.

*Giá trị tuyệt đối.* Toán tử gần kề của $\lambda \lvert x \rvert$ co $v$ về phía $0$ một lượng $\lambda$, và dừng lại ở $0$.

::: definition def:prox-soft-thresholding (Ngưỡng mềm)
Cho $\lambda > 0$. **Ngưỡng mềm** tại $\lambda$ là ánh xạ $S_\lambda \colon \mathbb{R} \to \mathbb{R}$ với
$$ S_\lambda(v) = \operatorname{sign}(v) \max(\lvert v \rvert - \lambda, 0) = \begin{cases} v - \lambda , & v > \lambda , \\ 0 , & \lvert v \rvert \le \lambda , \\ v + \lambda , & v < -\lambda . \end{cases} $$ {#eq:prox-soft}
Với một vectơ, $S_\lambda$ tác động lên từng phần tử.
:::

::: lean def:prox-soft-thresholding
:::

::: proposition prop:prox-soft-thresholding (Toán tử gần kề của chuẩn 1)
Với $\lambda > 0$, $\operatorname{prox}_{\lambda \lvert \cdot \rvert} = S_\lambda$ trên $\mathbb{R}$, và $\operatorname{prox}_{\lambda \lVert \cdot \rVert_1} = S_\lambda$ trên $\mathbb{R}^n$, theo từng phần tử.
:::

::: proof
Cho $p = S_\lambda(v)$ và kiểm tra @eq:prox-characterization, với $\partial \lvert \cdot \rvert (p) = \{ \operatorname{sign} p \}$ khi $p \ne 0$ và $[-1, 1]$ khi $p = 0$. Nếu $v > \lambda$ thì $p = v - \lambda > 0$ và $(v - p)/\lambda = 1$. Nếu $\lvert v \rvert \le \lambda$ thì $p = 0$ và $(v - p)/\lambda = v/\lambda \in [-1, 1]$. Nếu $v < -\lambda$ thì $(v - p)/\lambda = -1$. Chuẩn 1 là tổng của các hàm, mỗi hàm chỉ phụ thuộc một phần tử, nên khẳng định cho $\mathbb{R}^n$ suy ra từ @prop:prox-separable dưới đây.
:::

::: lean prop:prox-soft-thresholding
:::

Vậy $\operatorname{prox}_{\lvert \cdot \rvert}(3) = 2$ và $\operatorname{prox}_{\lvert \cdot \rvert}(0.5) = 0$. Khoảng $[-\lambda, \lambda]$ được đưa về $0$, và đây là nguồn gốc của các phần tử bằng đúng không trong ví dụ mở đầu. @fig:prox-soft vẽ $S_1$ bên cạnh ngưỡng cứng. Hàm `Soft` trong `examples/C4/proximal/` là

```go file=examples/C4/proximal/proximal.go region=soft
switch {
case v > lam:
    return v - lam
case v < -lam:
    return v + lam
}
return 0
```

::: figure fig:prox-soft {fig=c4-prox-soft width=1}
(a) Ngưỡng mềm $S_1$, toán tử gần kề của $\lvert x \rvert$. Nó bằng $0$ trên $[-1, 1]$ và song song với đường chéo (chấm chấm) ở bên ngoài, với $S_1(3) = 2$ và $S_1(-2) = -1$. Nó liên tục, và $\lvert S_1(v) - S_1(w) \rvert \le \lvert v - w \rvert$. (b) Ngưỡng cứng $H_1$, giữ nguyên $v$ khi $\lvert v \rvert > 1$ và đặt nó bằng $0$ trong trường hợp còn lại. Nó nhảy một lượng $1$ tại $v = \pm 1$, và nó không phải là toán tử gần kề của bất kỳ hàm lồi nào.
:::

*Một hàm bậc hai.* Cho $f(x) = \frac12 x^{\mathsf T} A x + b^{\mathsf T} x$ với $A$ đối xứng nửa xác định dương. Khi đó $\partial f(p) = \{ Ap + b \}$, và @eq:prox-characterization trở thành $v - p = \lambda (Ap + b)$, nên
$$ \operatorname{prox}_{\lambda f}(v) = (I + \lambda A)^{-1} (v - \lambda b) . $$ {#eq:prox-quadratic}
Với $f = \frac12 \lVert x \rVert^2$ đây là $v/(1 + \lambda)$: một phép co rút theo một hệ số, trong khi ngưỡng mềm co rút một lượng cố định. Một phân tích Cholesky của $I + \lambda A$, làm một lần, dùng được cho mọi bước có cùng $\lambda$.

*Tổng tách được.* Viết $x = (x_1, \dots, x_m)$ theo các khối $x_i \in \mathbb{R}^{n_i}$.

::: proposition prop:prox-separable (Tổng tách được)
Cho $f(x) = \sum_{i=1}^m f_i(x_i)$ với mỗi $f_i$ chính thường, lồi và đóng trên $\mathbb{R}^{n_i}$. Khi đó $\operatorname{prox}_{\lambda f}(v)$ có các khối $\operatorname{prox}_{\lambda f_i}(v_i)$.
:::

::: proof
Hàm cần cực tiểu hóa là $\sum_i \big( f_i(x_i) + \frac{1}{2\lambda} \lVert x_i - v_i \rVert^2 \big)$, một tổng các số hạng mà mỗi số hạng chỉ phụ thuộc một khối. Nó được cực tiểu hóa bằng cách cực tiểu hóa riêng từng số hạng.
:::

::: lean prop:prox-separable
:::

Prox của một tổng không tách được, chẳng hạn $\lVert x \rVert_1 + \iota_C(x)$, nói chung không phải là hợp của hai toán tử. @sec:prox-admm chỉ ra cách xử lý những tổng như vậy.

::: check chk:prox-operator
Cho $f(x) = \max(-x, 2x)$ và $\lambda = \frac12$. Tính $\operatorname{prox}_{\lambda f}(-2)$ và kiểm tra nó bằng @eq:prox-characterization. Rồi tính $\operatorname{prox}_{\lambda f}$ của vectơ $(1.5, -0.2, -4)$ với $f = \lVert x \rVert_1$ và $\lambda = 1$, và của cùng vectơ đó với $f = \frac12 \lVert x \rVert^2$ và $\lambda = 1$.
:::
