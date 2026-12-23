---
title: "Đường chéo mà không có vectơ riêng"
source: content/N12-spectral-theory/03-bounded-spectral-theorem/01-spbd-opening.md
source_hash: "5c544f86"
translator: agent
reviewed_by: ""
---

Toán tử nhân $M_x$, với $(M_x f)(x) = x f(x)$ trên $L^2[0, 1]$, là bị chặn và tự liên hợp, và phổ của nó là $[0, 1]$ (@prop:sptr-multiplication). Nó không có vectơ riêng: nếu $x f(x) = \lambda f(x)$ hầu khắp nơi, thì $f = 0$ bên ngoài tập có độ đo không $\{ x = \lambda \}$, nên $f = 0$ trong $L^2$. Vậy mà $M_x$ lại là hình mẫu của một toán tử đường chéo. Các “phần tử đường chéo” của nó là các số $x \in [0, 1]$, mỗi điểm một số, và “cơ sở” là continuum các điểm, mà không điểm nào mang một hàm khác không của $L^2$.

Ví dụ thứ hai là một ví dụ rời rạc. Trên $\ell^2(\mathbb{Z})$ cho
$$ (\Delta u)(n) = u(n + 1) + u(n - 1) - 2 u(n) , \qquad A = -\Delta . $$ {#eq:spbd-laplacian}
Các phép dịch $u(n) \mapsto u(n \pm 1)$ là unita, nên $\lVert A \rVert \le 4$, và $\langle u, A v \rangle = \langle A u, v \rangle$ theo một phép dịch chỉ số lấy tổng, nên $A$ tự liên hợp. Các hàm $e^{in\theta}$ lập thành một hệ trực chuẩn đầy đủ của $L^2(\mathbb{T})$ với độ đo $d\theta / 2\pi$, nên theo đẳng thức Parseval (@thm:hilb-parseval), chuỗi Fourier
$$ (U u)(\theta) = \sum_{n \in \mathbb{Z}} u(n) e^{in\theta} $$
là một ánh xạ unita từ $\ell^2(\mathbb{Z})$ lên $L^2(\mathbb{T}, d\theta / 2\pi)$. Vì $\sum_n u(n + 1) e^{in\theta} = e^{-i\theta} (U u)(\theta)$,
$$ (U A u)(\theta) = (2 - e^{-i\theta} - e^{i\theta}) (U u)(\theta) = (2 - 2 \cos \theta) (U u)(\theta) . $$ {#eq:spbd-laplacian-symbol}
Vậy $U A U^{-1}$ là phép nhân với $g(\theta) = 2 - 2 \cos \theta$. Phổ của nó là miền giá trị cốt yếu $[0, 4]$ của $g$ (@thm:ubd-multiplication-spectrum), và nó không có trị riêng, vì mỗi tập mức $\{ g = \lambda \}$ có nhiều nhất hai điểm.

Cái gì thay thế các trị riêng? Lấy vectơ đơn vị $\delta_0$, với $U \delta_0 = 1$. Với mọi đa thức $p$,
$$ \langle \delta_0, p(A) \delta_0 \rangle = \int_{-\pi}^{\pi} p(2 - 2 \cos \theta) \, \frac{d\theta}{2\pi} = \int_0^4 p(\lambda) \, \frac{d\lambda}{\pi \sqrt{\lambda (4 - \lambda)}} . $$ {#eq:spbd-arcsine}
Với đẳng thức thứ hai, đặt $\lambda = 2 - 2 \cos \theta$ trên $(0, \pi)$. Khi đó $d\lambda = 2 \sin \theta \, d\theta$ và $\sin \theta = \frac12 \sqrt{\lambda (4 - \lambda)}$, và nửa $(-\pi, 0)$ cho cùng tích phân đó. Mật độ này là luật arcsin (@fig:spbd-opening). Nó đóng vai trò của các trọng số $|\langle e_j, x \rangle|^2$ của một vectơ trên các trị riêng của một ma trận, và nó là độ đo phổ của $\delta_0$ theo nghĩa của @sec:spbd-borel.

Vậy “đường chéo” sẽ có hai nghĩa. Thứ nhất, $A$ tương đương unita với một toán tử nhân, như trong @eq:spbd-laplacian-symbol (@sec:spbd-multiplication). Thứ hai, $A = \int \lambda \, dE(\lambda)$ với một độ đo $E$ có các giá trị là phép chiếu trực giao, bản liên tục tương tự của $\sum_j \lambda_j P_j$ (@sec:spbd-theorem). Cả hai đều đến từ các độ đo như trong @eq:spbd-arcsine.

::: check chk:spbd-opening
1. Tính $\langle \delta_0, A^2 \delta_0 \rangle$ từ $A \delta_0$, rồi tính lại từ tích phân thứ nhất của @eq:spbd-arcsine.
2. Tìm $U \delta_1$. Độ đo của @eq:spbd-arcsine cho $\delta_1$ có giống như cho $\delta_0$ không?
:::
