---
title: "Tích chập infimum"
source: content/C17-convex-analysis/02-convex-functions-conjugates/05-lcvf-infimal-convolution.md
source_hash: "ba523131"
translator: agent
reviewed_by: ""
---

Phép lấy liên hợp biến phép toán nào thành một tổng? Trên $\mathbb{R}$, lấy $f(x) = \lvert x \rvert$ và $g(x) = \frac12 x^2$, nên $f^* + g^*$ là $\frac12 y^2$ trên $[-1, 1]$ và $+\infty$ ở ngoài. Hàm liên hợp của tổng này là hàm Huber, bằng $\frac12 x^2$ gần $0$ và tăng như $\lvert x \rvert$. Ta dựng nó trực tiếp từ $f$ và $g$.

Trong mục này, $(X, Y)$ là một cặp đối ngẫu như trong @sec:lcvf-conjugate, và các hàm nhận giá trị trong $(-\infty, +\infty]$.

## Định nghĩa và trên đồ thị

::: definition def:lcvf-infimal-convolution (Tích chập infimum) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
**Tích chập infimum** của $f, g \colon X \to (-\infty, +\infty]$ là hàm
$$ (f \mathbin{\square} g)(x) = \inf_{u \in X} \big( f(u) + g(x - u) \big) , $$ {#eq:lcvf-inf-conv}
với giá trị trong $\overline{\mathbb{R}}$. Trên đồ thị ngặt của $h \colon X \to \overline{\mathbb{R}}$ là $\operatorname{epi}_s h = \{ (x, s) \in X \times \mathbb{R} : h(x) < s \}$.
:::

Infimum có thể là $-\infty$: trên $\mathbb{R}$, điều này xảy ra tại mọi điểm khi $f(x) = x$ và $g = 0$. Hai trường hợp đơn giản: $f \mathbin{\square} \iota_{\{0\}} = f$, và $\iota_A \mathbin{\square} \iota_B = \iota_{A + B}$ với hai tập $A$ và $B$.

Trên đồ thị ngặt của tích chập là tổng của hai trên đồ thị ngặt: $\operatorname{epi}_s (f \mathbin{\square} g) = \operatorname{epi}_s f + \operatorname{epi}_s g$ (@fig:lcvf-inf-conv). Thật vậy, nếu $(f \mathbin{\square} g)(x) < s$, thì một $u$ nào đó có $f(u) + g(x - u) < s$. Đặt $s_1 = f(u) + \varepsilon$ với $2 \varepsilon = s - f(u) - g(x - u)$. Khi đó $(x, s) = (u, s_1) + (x - u, s - s_1)$ là một tổng của hai điểm thuộc hai trên đồ thị ngặt. Ngược lại, nếu $f(u) < s_1$ và $g(v) < s_2$, thì $(f \mathbin{\square} g)(u + v) \le f(u) + g(v) < s_1 + s_2$.

Một hàm lồi khi và chỉ khi trên đồ thị ngặt của nó lồi, vì $\operatorname{epi} h = \bigcap_{\varepsilon > 0} (\operatorname{epi}_s h - (0, \varepsilon))$ và $\operatorname{epi}_s h = \bigcup_{\varepsilon > 0} (\operatorname{epi} h + (0, \varepsilon))$. Tổng của các tập lồi là lồi, nên $f \mathbin{\square} g$ lồi khi $f$ và $g$ lồi.

::: figure fig:lcvf-inf-conv {fig=c17-lcvf-inf-conv width=0.95}
Trên đồ thị của $\lvert x \rvert$ (trái), trên đồ thị của $\frac12 x^2$ (giữa) và tổng của chúng (phải). Tổng này là trên đồ thị của hàm Huber $\lvert x \rvert \mathbin{\square} \frac12 x^2$, một parabol trên $[-1, 1]$ được nối tiếp bằng hai đường thẳng có độ dốc $\pm 1$.
:::

## Hàm liên hợp của một tích chập infimum

::: theorem thm:lcvf-inf-conv-conjugate (Hàm liên hợp của một tích chập infimum) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Cho $f, g \colon X \to (-\infty, +\infty]$ chính thường. Khi đó $(f \mathbin{\square} g)^* = f^* + g^*$.
:::

::: proof
Với $t$ thực và một tập $S \subseteq \overline{\mathbb{R}}$, ta có $t - \inf S = \sup (t - S)$, kể cả khi $\inf S = -\infty$. Vậy, với $v = x - u$,
$$ (f \mathbin{\square} g)^*(y) = \sup_{x} \sup_{u} \big( \langle x, y \rangle - f(u) - g(x - u) \big) = \sup_{u, v} \big( \langle u, y \rangle - f(u) + \langle v, y \rangle - g(v) \big) . $$
Cặp $(u, v)$ chạy qua toàn bộ $X \times X$. Phần thứ nhất chỉ phụ thuộc vào $u$ và phần thứ hai chỉ phụ thuộc vào $v$, và các supremum $f^*(y)$ và $g^*(y)$ của chúng $> -\infty$ vì $f$ và $g$ chính thường. Vậy supremum của tổng là $f^*(y) + g^*(y)$.
:::

Chứng minh không dùng tính lồi, và định lý cũng đúng trên $Y$.

::: corollary cor:lcvf-sum-conjugate (Hàm liên hợp của một tổng) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Cho $f, g \in \Gamma_0(X)$ với $\operatorname{dom} f \cap \operatorname{dom} g \ne \emptyset$. Khi đó $(f + g)^* = \operatorname{cl} (f^* \mathbin{\square} g^*)$, trong đó bao đóng được lấy theo $\sigma(Y, X)$.
:::

::: proof
Theo @thm:lcvf-fenchel-moreau, $f^*$ và $g^*$ thuộc $\Gamma_0(Y)$, nên chúng chính thường. Cho $h = f^* \mathbin{\square} g^*$. Hàm này lồi, và định lý trên $Y$ cho $h^* = f^{**} + g^{**} = f + g$. Tổng này chính thường, vì $f$ và $g$ đều $> -\infty$ và có một điểm chung $x_0$ mà tại đó cả hai hữu hạn. Khi đó $h(y) \ge \langle x_0, y \rangle - h^*(x_0)$ với mọi $y$, nên $h$ có một cận dưới afin liên tục. Theo @cor:lcvf-closed-hull, $(f + g)^* = h^{**} = \overline{\operatorname{co}} \, h$. Vì $h$ lồi, $\operatorname{cl} h$ lồi theo @prop:lcvf-closure, và nó là hàm nửa liên tục dưới lớn nhất nằm dưới $h$. Vậy $\overline{\operatorname{co}} \, h = \operatorname{cl} h$.
:::

Giả thiết về các miền hữu hiệu là cần thiết. Trong $\mathbb{R}^2$, cho $A = \{ x_2 = 1 \}$ và $B = \{ x_2 = 0 \}$. Khi đó $(\iota_A + \iota_B)^* \equiv -\infty$. Nhưng $\sigma_A(y) = y_2$ và $\sigma_B(y) = 0$ trên đường thẳng $\{ y_1 = 0 \}$, và cả hai bằng $+\infty$ ngoài đường thẳng này. Vậy $\sigma_A \mathbin{\square} \sigma_B$ bằng $-\infty$ trên đường thẳng và bằng $+\infty$ ở các điểm khác, và nó nửa liên tục dưới.

::: example ex:lcvf-huber (Hàm Huber)
Cho $f(x) = \lvert x \rvert$ và $g(x) = \frac12 x^2$ trên $\mathbb{R}$. Hàm $f \mathbin{\square} g$ lồi và hữu hạn, nên nó liên tục và thuộc $\Gamma_0(\mathbb{R})$. Theo định lý, $(f \mathbin{\square} g)^* = \iota_{[-1, 1]} + \frac12 y^2$, nên $f \mathbin{\square} g = \sup_{\lvert y \rvert \le 1} (xy - \frac12 y^2)$. Số $y$ tốt nhất là $x$ với $\lvert x \rvert \le 1$ và là $\operatorname{sign} x$ trong trường hợp còn lại. Điều này cho $\frac12 x^2$ và $\lvert x \rvert - \frac12$. Giá trị tại $0.5$ là $0.1250$, và giá trị tại $3$ là $2.5000$.
:::

## Ba phép chính quy hóa

Có ba nhân thường gặp.

1. Khoảng cách $d_C(x) = \inf_{c \in C} \lVert x - c \rVert$ tới một tập khác rỗng $C$ của một không gian định chuẩn là $\iota_C \mathbin{\square} \lVert \cdot \rVert$. Hàm liên hợp của nó trên $X^*$ là $\sigma_C + \iota_{B_*}$, theo bảng của @sec:lcvf-conjugate.
2. Trên một không gian Hilbert thực, $f \mathbin{\square} \frac{1}{2\lambda} \lVert \cdot \rVert^2$ với $\lambda > 0$ là [[moreau-envelope|bao Moreau]] của $f$. Theo quy tắc 3 của @prop:lcvf-conjugate-rules, hàm liên hợp của nó là $f^* + \frac{\lambda}{2} \lVert \cdot \rVert^2$. Hàm Huber là bao Moreau của $\lvert x \rvert$ với $\lambda = 1$.
3. Trên một không gian định chuẩn, $f \mathbin{\square} L \lVert \cdot \rVert$ với $L > 0$ là đối tượng của kết quả tiếp theo.

::: proposition prop:lcvf-lipschitz-envelope (Bao Lipschitz) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Cho $X$ là một không gian định chuẩn, $f \colon X \to (-\infty, +\infty]$ chính thường, $L > 0$ và $h = f \mathbin{\square} L \lVert \cdot \rVert$. Khi đó hoặc $h \equiv -\infty$, hoặc $h$ nhận giá trị thực và là hàm lớn nhất $g \le f$ với $\lvert g(x) - g(x') \rvert \le L \lVert x - x' \rVert$ với mọi $x, x'$. Trong cả hai trường hợp, $h^* = f^* + \iota_{L B_*}$ trên $X^*$.
:::

::: proof
Lấy $u = x$ trong @eq:lcvf-inf-conv, ta được $h \le f$. Với mọi $u$, $x$ và $x'$, bất đẳng thức tam giác cho $f(u) + L \lVert x - u \rVert \le f(u) + L \lVert x' - u \rVert + L \lVert x - x' \rVert$. Infimum theo $u$ cho $h(x) \le h(x') + L \lVert x - x' \rVert$ trong $\overline{\mathbb{R}}$. Với $x' \in \operatorname{dom} f$ ta được $h < +\infty$ khắp nơi. Nếu $h(x') = -\infty$ với một $x'$, thì $h \equiv -\infty$. Nếu không, $h$ nhận giá trị thực, và bất đẳng thức với $x$ và $x'$ đổi chỗ cho thấy $h$ là Lipschitz với hằng số $L$. Nếu $g \le f$ có hằng số $L$, thì $g(x) \le g(u) + L \lVert x - u \rVert \le f(u) + L \lVert x - u \rVert$, và infimum theo $u$ cho $g \le h$. Sau cùng, $(L \lVert \cdot \rVert)^* = \iota_{L B_*}$ theo quy tắc 3 và bảng, và @thm:lcvf-inf-conv-conjugate cho $h^*$.
:::

Trên $\mathbb{R}$, $f(x) = -x^2$ cho $h \equiv -\infty$. @exr:lcvf-lipschitz-x2 tính $h$ với $f(x) = x^2$.

## Khoảng cách qua hàm liên hợp

Cho $C$ là một tập lồi đóng khác rỗng của một không gian Hilbert thực $H$. Khi đó $d_C$ lồi và liên tục, nên $d_C = d_C^{**}$, và mục 1 của danh sách trên cho
$$ d_C(x) = \sup_{\lVert y \rVert \le 1} \big( \langle x, y \rangle - \sigma_C(y) \big) . $$ {#eq:lcvf-distance-dual}

::: example ex:lcvf-distances (Ba khoảng cách)
**Một nửa không gian.** Cho $C = \{ x : \langle a, x \rangle \le \beta \}$ với $\lVert a \rVert = 1$. Khi đó $\sigma_C(ta) = t \beta$ với $t \ge 0$, và $\sigma_C(y) = +\infty$ với mỗi $y$ khác. Thật vậy, với một $y$ như vậy có một $d$ với $\langle a, d \rangle \le 0 < \langle d, y \rangle$, và $C$ chứa các tia theo hướng $d$. Vậy $d_C(x) = \sup_{0 \le t \le 1} t (\langle a, x \rangle - \beta) = \max(\langle a, x \rangle - \beta, 0)$.

**Hình cầu đơn vị.** Ở đây $\sigma_B(y) = \lVert y \rVert$, nên $d_B(x) = \sup_{0 \le t \le 1} t (\lVert x \rVert - 1) = \max(\lVert x \rVert - 1, 0)$.

**Một không gian con đóng.** Với một không gian con đóng $M$, ta có $\sigma_M = \iota_{M^\perp}$. Viết $x = m + z$ với $m \in M$ và $z \in M^\perp$ (@thm:hilb-decomposition). Supremum của $\langle x, y \rangle = \langle z, y \rangle$ trên các $y \in M^\perp$ với $\lVert y \rVert \le 1$ là $\lVert z \rVert$. Vậy $d_M(x)$ là chuẩn của ảnh của $x$ qua [[orthogonal-projection|phép chiếu trực giao]] lên $M^\perp$.

Tại điểm $(3, 4)$ của $\mathbb{R}^2$, ba công thức cho $2.0000$ với nửa mặt phẳng $x_1 \le 1$ và $4.0000$ với hình tròn đơn vị. Với đường thẳng sinh bởi $(1, 1)$, hình chiếu lên $M^\perp$ có chuẩn $\lvert 3 - 4 \rvert / \sqrt 2 = 0.7071$.
:::

## Một tổng của các tập đóng mà không đóng

Tích chập infimum của các hàm trong $\Gamma_0(X)$ không nhất thiết nửa liên tục dưới. Lấy hai không gian con của @sec:csep-opening. Trong $\ell^2$, cho $M$ gồm các vectơ có $x_{2n} = 0$ với mọi $n$, và cho $N$ gồm các vectơ có $y_{2n} = 2^{-n} y_{2n - 1}$. Cả hai đều đóng, và $\iota_M \mathbin{\square} \iota_N = \iota_{M + N}$.

::: example ex:lcvf-inf-conv-not-lsc (Hai không gian con đóng)
Tổng $M + N$ chứa mọi dãy hữu hạn. Thật vậy, $e_{2n - 1} \in M$, và $e_{2n} = -2^n e_{2n - 1} + (2^n e_{2n - 1} + e_{2n})$ với vectơ thứ nhất thuộc $M$ và vectơ thứ hai thuộc $N$. Vậy $M + N$ trù mật. Cho $c_{2n} = 2^{-n}$ và $c_{2n - 1} = 0$. Một tổng $x + y = c$ với $x \in M$ và $y \in N$ cần $y_{2n} = 2^{-n}$, nên $y_{2n - 1} = 1$ với mọi $n$, và $y \notin \ell^2$. Vậy $c \notin M + N$, và $\iota_{M + N}$ không nửa liên tục dưới.

Các hàm liên hợp chỉ thấy bao đóng: $\iota_{M + N}^* = \sigma_M + \sigma_N = \iota_{M^\perp \cap N^\perp} = \iota_{\{0\}}$, và hàm liên hợp $0$ của nó là bao đóng của $\iota_{M + N}$. Với $f = \iota_{M^\perp}$ và $g = \iota_{N^\perp}$, ví dụ này cũng cho thấy phép lấy bao đóng trong @cor:lcvf-sum-conjugate là cần thiết: $(f + g)^* = 0$, trong khi $f^* \mathbin{\square} g^* = \iota_{M + N}$.
:::

## Tính toán với dữ liệu lồi

Cho các điểm $x_0 < \dots < x_n$ với các giá trị $f_i$ và các độ dốc không giảm. Hàm liên hợp rời rạc $g(s) = \max_i (s x_i - f_i)$ đạt được tại chỉ số đầu tiên mà ở đó độ dốc tiếp theo của dữ liệu lớn hơn $s$. Chỉ số này dịch sang phải khi $s$ tăng, nên một lượt gồm $O(n + m)$ bước cho $g$ tại $m$ độ dốc tăng dần. Hàm `Legendre` của `examples/C17/conjugate` làm điều này.

```go file=examples/C17/conjugate/conjugate.go region=legendre
// move right while the next slope of the data is at most s_j
for k+1 < len(x) && f[k+1]-f[k] <= sj*(x[k+1]-x[k]) {
    k++
}
g[j] = sj*x[k] - f[k] // the line of slope s_j through (x_k, f_k) lies below all the data
```

Với các hàm lồi tuyến tính từng khúc $p$ và $q$ trên các khoảng bị chặn, các trên đồ thị cộng lại với nhau, nên $p \mathbin{\square} q$ đi qua mọi khúc của $p$ và $q$ theo thứ tự độ dốc của chúng. Hàm `InfConv` trộn hai danh sách khúc như sắp xếp trộn vẫn làm.

Các phép kiểm thử so sánh cả hai hàm với các công thức chính xác và với một phép tìm trên mọi điểm. Với $\frac14 x^4$ được lấy mẫu trên $[-2, 2]$, sai số lớn nhất của hàm liên hợp rời rạc tại các độ dốc trong $[-1, 1]$ giảm từ $3.375 \times 10^{-3}$ với bước $0.1$ xuống $5.540 \times 10^{-5}$ với bước $0.0125$. @exr:lcvf-grid yêu cầu bạn tìm bậc của sai số này.

::: check chk:lcvf-infimal-convolution
(a) Tìm $f \mathbin{\square} f$ với $f(x) = \frac12 x^2$ trên $\mathbb{R}$, một lần từ định nghĩa và một lần qua các hàm liên hợp. (b) Với $C = [0, 1] \subseteq \mathbb{R}$, dùng @eq:lcvf-distance-dual để tìm $d_C(3)$.
:::
