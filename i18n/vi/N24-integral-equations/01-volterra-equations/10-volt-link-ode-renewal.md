---
title: "Liên kết: phương trình vi phân và thời điểm ngẫu nhiên"
source: content/N24-integral-equations/01-volterra-equations/10-volt-link-ode-renewal.md
source_hash: "893999f3"
translator: agent
reviewed_by: ""
---

Sau đây là hai chỗ mà một nhân giải được biết dưới một tên khác. Các phần sau không dựa vào hai chỗ này.

## Biến thiên hằng số {#sec:volt-link-ode link=N4}

Cho $A$ là một ma trận thực cỡ $n \times n$, và xét $\mathbf{x}' = A\mathbf{x} + \mathbf{b}(t)$ với $\mathbf{x}(0) = \mathbf{x}_0$. Lấy tích phân, ta được $\mathbf{x}(t) = \mathbf{g}(t) + \int_0^t A \, \mathbf{x}(s) \, ds$ với $\mathbf{g}(t) = \mathbf{x}_0 + \int_0^t \mathbf{b}(s) \, ds$. Đây là một phương trình Volterra cho một vectơ, với nhân hằng $A$. Phép tính của @ex:volt-resolvents với $A$ thay cho $\lambda$ cho $k_n(t, s) = A^n \frac{(t - s)^{n-1}}{(n-1)!}$ và nhân giải $r(t, s) = A e^{(t - s)A}$. Vậy
$$ \mathbf{x}(t) = \mathbf{g}(t) + \int_0^t A e^{(t - s)A} \, \mathbf{g}(s) \, ds = e^{tA} \mathbf{x}_0 + \int_0^t e^{(t - s)A} \, \mathbf{b}(s) \, ds . $$
Dạng thứ hai suy ra từ dạng thứ nhất bằng tích phân từng phần, vì $A e^{(t - s)A}$ bằng $-\frac{\partial}{\partial s} e^{(t - s)A}$. Đó là công thức của @thm:lsys-variation-constants. Vậy phương pháp biến thiên hằng số chính là nhân giải của một phương trình cấp một.

## Hàm đổi mới {#sec:volt-link-renewal link=P4}

Trong P4, các tuổi thọ $X_1, X_2, \dots$ của các bóng đèn là các biến ngẫu nhiên độc lập có cùng phân phối. Thời điểm của lần thay thứ $n$ là $S_n = X_1 + \dots + X_n$. Hàm đổi mới $U(t)$ là số trung bình các lần thay đến thời điểm $t$ (@def:renw-function), và $U(t) = \sum_{n \ge 1} \mathbb{P}(S_n \le t)$.

Cho phân phối có mật độ $f$. Khi đó $S_n$ có mật độ $f^{*n}$, và $\mathbb{P}(S_n \le t) = \int_0^t f^{*n}(s) \, ds$. Tổng theo $n$ là
$$ U(t) = \int_0^t h(s) \, ds , $$ {#eq:volt-renewal-function}
với mật độ đổi mới $h$ của @sec:volt-renewal. Như vậy lập luận của @sec:volt-opening đã có một chứng minh. Lấy tích phân @eq:volt-lamps để tìm phương trình cho $U$, đó là phương trình đổi mới của P4 (@prop:renw-equation) với $z(t) = \mathbb{P}(X_1 \le t)$. Nếu bóng đèn đầu tiên được tính là một lần thay tại thời điểm 0, thì hàm đổi mới là $1 + U$.

Với các bóng đèn, $U(t) = \int_0^t \frac12 (1 - e^{-2s}) \, ds = \frac t2 - \frac14 + \frac14 e^{-2t}$. P4 tìm ra cùng công thức này bằng cách đếm các điểm của một quá trình Poisson (@eq:renw-gamma). Phần 2 của @thm:volt-renewal là $U(t + \ell) - U(t) \to \frac\ell\mu$, tức là phát biểu của định lý Blackwell. P4 dùng một xích Markov để chứng minh định lý này cho các phân phối có dạng lưới, và @exr:renw-blackwell-coupling dùng phép ghép cặp cho các phân phối có mật độ. Ở đây chứng minh nói về các không điểm của một hàm chỉnh hình.
