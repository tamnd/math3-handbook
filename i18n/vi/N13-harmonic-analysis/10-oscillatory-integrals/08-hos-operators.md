---
title: "Các toán tử"
source: content/N13-harmonic-analysis/10-oscillatory-integrals/08-hos-operators.md
source_hash: "6521ce6b"
translator: agent
reviewed_by: ""
---

## Một pha theo hai biến

Cho $W \subseteq \mathbb{R}^n \times \mathbb{R}^n$ là một tập mở, cho $\varphi \colon W \to \mathbb{R}$ trơn, và cho $a \in C_c^\infty(W)$. Với $\lambda > 0$ đặt
$$ T_\lambda f(x) = \int_{\mathbb{R}^n} e^{i\lambda\varphi(x, y)} \, a(x, y) \, f(y) \, dy . $$
Nhân này bị chặn và có giá compact, nên $T_\lambda$ bị chặn trên $L^2(\mathbb{R}^n)$. Pha làm cho chuẩn nhỏ nếu nó thay đổi theo $x$ một cách khác nhau với những $y$ khác nhau. *Ma trận Hesse hỗn hợp* $M(x, y)$ đo điều này. Đó là ma trận $n \times n$ có các phần tử $\frac{\partial^2 \varphi}{\partial x_j \, \partial y_k}(x, y)$.

Mẫu là $\varphi(x, y) = -x \cdot y$ với $M = -1$. Khi không có biên độ, $T_\lambda f(x) = \hat f(\frac{\lambda x}{2\pi})$, và định lý Plancherel cho $\lVert T_\lambda f \rVert_2 = (\frac{2\pi}{\lambda})^{n/2} \lVert f \rVert_2$. Nếu $\varphi(x, y) = g(x) + h(y)$, thì $M = 0$. Khi đó $e^{i\lambda g}$ và $e^{i\lambda h}$ không làm thay đổi các chuẩn $L^2$, và không có sự giảm.

::: theorem thm:hos-hormander (Toán tử với ma trận Hesse hỗn hợp) {lean="none: new; Mathlib has no oscillatory integral operators"}
Giả sử $M(x, y)$ khả nghịch với mọi $(x, y) \in \operatorname{supp} a$. Khi đó có một hằng số $C$ sao cho
$$ \lVert T_\lambda f \rVert_2 \le C \lambda^{-n/2} \, \lVert f \rVert_2 \qquad (f \in L^2(\mathbb{R}^n), \ \lambda > 0) . $$ {#eq:hos-hormander}
:::

Môđun của nhân không cho sự giảm nào, nên tiêu chuẩn Schur cho $T_\lambda$ không giúp được gì. Ta áp dụng nó cho $T_\lambda^* T_\lambda$. Nhân của toán tử này là một tích phân theo $x$ với pha $\varphi(x, y) - \varphi(x, y')$, và pha này không có điểm tới hạn nếu $y \ne y'$. Đây là một dạng của phương pháp $TT^*$.

::: proof
*Một giá nhỏ.* Cho $(x_0, y_0) \in \operatorname{supp} a$, cho $M_0 = M(x_0, y_0)$, và cho $c = \frac{1}{2 \lVert M_0^{-1} \rVert}$. Có các hình cầu mở $X \ni x_0$ và $Y \ni y_0$ sao cho $X \times Y \subseteq W$ và $\lVert M(x, y) - M_0 \rVert \le c$ trên $X \times Y$. Với $x \in X$ và $y, y' \in Y$ ta lấy tích phân dọc theo đoạn thẳng từ $y'$ đến $y$:
$$ \nabla_x \varphi(x, y) - \nabla_x \varphi(x, y') = \int_0^1 M(x, y' + t(y - y')) \, (y - y') \, dt . $$
Vì $|M_0 w| \ge 2c |w|$ với mọi $w$, ta được
$$ |\nabla_x \varphi(x, y) - \nabla_x \varphi(x, y')| \ge 2c |y - y'| - c |y - y'| = c \, |y - y'| . $$ {#eq:hos-gradient-gap}
Bây giờ giả sử $\operatorname{supp} a \subset X \times Y$. Theo định lý Fubini
$$ \lVert T_\lambda f \rVert_2^2 = \iint k(y, y') \, f(y) \, \overline{f(y')} \, dy \, dy' , \qquad k(y, y') = \int e^{i\lambda(\varphi(x, y) - \varphi(x, y'))} \, a(x, y) \, \overline{a(x, y')} \, dx . $$

*Nhân $k$.* Cho $r = |y - y'| > 0$, trong đó $y$ và $y'$ thuộc hình chiếu của $\operatorname{supp} a$ lên $Y$. Tích phân $k(y, y')$ có pha $\frac1r (\varphi(x, y) - \varphi(x, y'))$ và tham số $\lambda r$. Gradient theo $x$ của pha này ít nhất là $c$ theo @eq:hos-gradient-gap. Theo định lý giá trị trung bình đối với $y$, mỗi đạo hàm theo $x$ bị chặn bởi một số không phụ thuộc vào $y$ và $y'$. Vậy @thm:hos-nonstationary với các cấp $0$ và $n + 1$ và với các hằng số đều cho $|k(y, y')| \le C \, (1 + \lambda |y - y'|)^{-n-1}$. Với mọi $y \ne y'$ khác ta có $k(y, y') = 0$. Tích phân của vế phải theo $y$ hoặc theo $y'$ là $C\lambda^{-n} \int (1 + |z|)^{-n-1} \, dz$. Theo tiêu chuẩn Schur (@prop:bop-schur với $p = q = 1$) toán tử có nhân $|k|$ có chuẩn không quá $C\lambda^{-n}$ trên $L^2$. Vậy $\lVert T_\lambda f \rVert_2^2 \le C\lambda^{-n} \lVert f \rVert_2^2$.

*Trường hợp tổng quát.* Hữu hạn tập trong các tập $X \times Y$ phủ tập compact $\operatorname{supp} a$. Theo @eq:hos-partition ta viết $a$ thành một tổng các biên độ có giá nằm trong các tập này. Chuẩn của $T_\lambda$ không quá tổng các chuẩn của các mảnh.
:::

::: corollary cor:hos-hormander-lp (Từ $L^p$ sang $L^{p'}$) {lean="none: new; Mathlib has no oscillatory integral operators"}
Trong @thm:hos-hormander cho $1 \le p \le 2$ và $\frac1p + \frac{1}{p'} = 1$. Khi đó $\lVert T_\lambda f \rVert_{p'} \le C \lambda^{-n/p'} \, \lVert f \rVert_p$ với mọi $f \in L^p(\mathbb{R}^n)$.
:::

::: proof
Với $p = 2$ đây là định lý. Với $p = 1$ ta có $|T_\lambda f(x)| \le \lVert a \rVert_\infty \lVert f \rVert_1$. Với $1 < p < 2$ ta dùng @thm:hip-riesz-thorin với $\frac{1}{p'} = \frac\theta2$. Hằng số không quá $C\lambda^{-n\theta/2} = C\lambda^{-n/p'}$.
:::

::: check chk:hos-operators
1. Với $n = 1$ hãy tìm ma trận Hesse hỗn hợp của $\varphi(x, y) = (x - y)^2$ và của $\varphi(x, y) = (x + y)^3$. Ở đâu ta áp dụng được @thm:hos-hormander?
2. Vì sao chứng minh chia pha cho $|y - y'|$?
3. Cho $a(x_0, y_0) \ne 0$, và cho $f(y) = e^{-i\lambda\varphi(x_0, y)}$ khi $|y - y_0| \le \frac\varepsilon\lambda$ và $f(y) = 0$ với các $y$ khác. Dùng $f$ để chứng minh rằng cấp $\lambda^{-n/2}$ là tốt nhất.
:::
