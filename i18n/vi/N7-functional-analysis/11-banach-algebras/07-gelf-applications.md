---
title: "Ứng dụng"
source: content/N7-functional-analysis/11-banach-algebras/07-gelf-applications.md
source_hash: "340e2515"
translator: agent
reviewed_by: ""
---

Mục này áp dụng lý thuyết cho các toán tử nhân và cho đại số $L^1(\mathbb{R})$. Phần cuối nối bổ đề Wiener với định lý số nguyên tố của N5.

## Toán tử nhân

Cho $K$ là một không gian Hausdorff compact, và cho $g \in C(K)$. Trên không gian Banach $C(K)$, toán tử $T_g f = g f$ có phổ $g(K)$. Nếu $z \notin g(K)$, thì $1/(z - g)$ liên tục, và $T_{1/(z - g)}$ là nghịch đảo của $z - T_g$. Nếu $z = g(s)$, thì mỗi hàm $(z - T_g) f$ triệt tiêu tại $s$, nên hằng số $1$ không nằm trong ảnh của $z - T_g$.

Trên $L^2[0, 1]$ điều này cũng đúng, và phép tính hàm giải thích nó. Cho $M$ là phép nhân với $x$ trên $L^2[0, 1]$ (@def:bop-multiplication). Nó tự liên hợp, và $\sigma(M) = [0, 1]$ theo @prop:sptr-multiplication.

::: corollary cor:gelf-multiplication (Phép nhân với một hàm liên tục)
Cho $g \in C[0, 1]$, và cho $M_g f = g f$ trên $L^2[0, 1]$. Khi đó $M_g = g(M)$, và $\sigma(M_g) = g([0, 1])$.
:::

::: proof
Ánh xạ $h \mapsto M_h$ từ $C[0, 1]$ vào $B(L^2[0, 1])$ tuyến tính và nhân tính, với $M_1 = I$ và $M_u = M$ cho $u(x) = x$. Vì $\langle M_h f, k \rangle = \int_0^1 \overline{h f} \, k \, dx = \langle f, M_{\overline{h}} k \rangle$, nó thỏa mãn $M_h^* = M_{\overline{h}}$. Theo @prop:bop-mult-norm, $\lVert M_h \rVert$ là cận trên cốt yếu của $|h|$. Với $h$ liên tục, cận này bằng $\max |h|$, vì $|h| > \max |h| - \varepsilon$ trên một khoảng có độ dài dương. Theo tính duy nhất trong @thm:gelf-functional-calculus, $M_h = h(M)$ với mỗi $h \in C[0, 1]$. Khi đó @prop:gelf-spectral-mapping cho $\sigma(M_g) = g(\sigma(M)) = g([0, 1])$.
:::

::: lean cor:gelf-multiplication
:::

Đây là phần 1 của @exr:sptr-multiplication-continuous, giờ là một hệ quả của lý thuyết tổng quát. Phép tính hàm của $M$ là phép nhân: $\sqrt{M} = M_{\sqrt{x}}$, và $e^{i t M} = M_{e^{i t x}}$ là unita với $t$ thực, vì $|e^{i t x}| = 1$.

## Đại số của đường thẳng

Không gian Banach $L^1(\mathbb{R})$ là một đại số với phép nhân
$$ (f * g)(x) = \int_{\mathbb{R}} f(x - y) \, g(y) \, dy . $$
Định lý Fubini cho thấy tích phân hội tụ với hầu hết $x$, rằng $f * g = g * f$, và rằng $\lVert f * g \rVert_1 \le \lVert f \rVert_1 \lVert g \rVert_1$. Vậy $L^1(\mathbb{R})$ là một đại số Banach giao hoán theo nghĩa của @def:gelf-banach-algebra, chỉ trừ việc nó không có phần tử đơn vị. Nó đóng vai trò của $\ell^1(\mathbb{Z})$, với $\mathbb{R}$ thay cho $\mathbb{Z}$.

Với mỗi $\xi \in \mathbb{R}$, biến đổi Fourier tại $\xi$,
$$ \varphi_\xi(f) = \int_{\mathbb{R}} f(x) \, e^{-i \xi x} \, dx , $$
là một ánh xạ tuyến tính khác không với $|\varphi_\xi(f)| \le \lVert f \rVert_1$. Định lý Fubini và $e^{-i \xi x} = e^{-i \xi (x - y)} e^{-i \xi y}$ cho $\varphi_\xi(f * g) = \varphi_\xi(f) \, \varphi_\xi(g)$. Có thể chứng minh rằng mỗi ánh xạ tuyến tính nhân tính khác không trên $L^1(\mathbb{R})$ là một $\varphi_\xi$ nào đó. Vậy các đặc trưng tạo thành một bản sao của $\mathbb{R}$, một không gian compact địa phương và không compact; điều này phản ánh việc thiếu phần tử đơn vị. Biến đổi Gelfand chính là biến đổi Fourier.

Điều tương tự đúng với đường tròn. Trên $L^1(\mathbb{T})$, với phép nhân $(f * g)(t) = \frac{1}{2 \pi} \int_0^{2 \pi} f(t - s) g(s) \, ds$, các đặc trưng là các hệ số Fourier $f \mapsto c_n(f)$ với $n \in \mathbb{Z}$. Vậy các đặc trưng của nhóm $\mathbb{Z}$ tạo thành $\mathbb{T}$, các đặc trưng của $\mathbb{T}$ tạo thành $\mathbb{Z}$, và các đặc trưng của $\mathbb{R}$ tạo thành $\mathbb{R}$. Đây là khởi đầu của đối ngẫu Pontryagin của N8, cho mọi nhóm abel compact địa phương.

## Liên kết: định lý Tauber của Wiener {#sec:gelf-tauberian link=N5}

Phần này dùng N5, và phần còn lại của cuốn sách không phụ thuộc vào nó.

Một định lý Tauber đi từ giới hạn của một trung bình của một hàm tới giới hạn của các trung bình khác. Phiên bản của Wiener cho $L^1(\mathbb{R})$ như sau [@wiener1932]. Cho $k \in L^1(\mathbb{R})$ với $\varphi_\xi(k) \ne 0$ với mỗi $\xi \in \mathbb{R}$.

1. Các tịnh tiến $x \mapsto k(x - y)$ với $y \in \mathbb{R}$ sinh ra một không gian con trù mật của $L^1(\mathbb{R})$.
2. Cho $h$ bị chặn và đo được trên $\mathbb{R}$, và giả sử $(k * h)(x) \to c \, \varphi_0(k)$ khi $x \to \infty$. Khi đó $(g * h)(x) \to c \, \varphi_0(g)$ với mỗi $g \in L^1(\mathbb{R})$.

Một không gian con đóng của $L^1(\mathbb{R})$ chứa mọi tịnh tiến của các phần tử của nó là một iđêan đóng, và ngược lại. Vậy phần 1 nói rằng $k$ không nằm trong iđêan đóng thực sự nào. Giả thiết nói rằng không đặc trưng nào triệt tiêu tại $k$, như trong @thm:gelf-wiener. Vì $L^1(\mathbb{R})$ không có phần tử đơn vị, chứng minh còn cần một dạng địa phương của bổ đề Wiener, và ta không trình bày nó ở đây.

Phần 2 suy ra từ phần 1. Cho $E$ là tập các $g \in L^1(\mathbb{R})$ với $(g * h)(x) \to c \, \varphi_0(g)$. Nó là một không gian con, và nó chứa mọi tịnh tiến của các phần tử của nó. Nó đóng, vì $|(g * h)(x)| \le \lVert g \rVert_1 \lVert h \rVert_\infty$ và $|\varphi_0(g)| \le \lVert g \rVert_1$. Nó chứa $k$, nên $E = L^1(\mathbb{R})$ theo phần 1.

Wiener dùng định lý này để chứng minh @thm:gz-prime-number. Đặt $\psi(x) = \sum_{p^m \le x} \ln p$, tổng lấy trên các lũy thừa của số nguyên tố. Định lý số nguyên tố suy ra từ $\psi(x) / x \to 1$. Với $\operatorname{Re} s > 1$, tích Euler và phép lấy tổng từng phần cho
$$ - \frac{\zeta'(s)}{\zeta(s)} = \sum_{p, m} \frac{\ln p}{p^{m s}} = s \int_1^\infty \psi(x) \, x^{-s - 1} \, dx . $$
Wiener áp dụng phần 2 cho $h(u) = e^{-u} \psi(e^u)$, với một nhân $k$ dựng từ $\zeta$. Khi đó điều kiện $\varphi_\xi(k) \ne 0$ trở thành khẳng định rằng $\zeta(1 + i t) \ne 0$ với $t \ne 0$ thực, tức là @thm:gz-no-zeros-line. @fig:gelf-tauberian so sánh $|\zeta|$ trên đường thẳng $\operatorname{Re} s = 1$ với $|\zeta|$ trên đường tới hạn.

::: figure fig:gelf-tauberian {fig=n7-gelf-tauberian width=0.95}
Môđun $|\zeta(1 + i t)|$ với $2 \le t \le 30$, và $|\zeta(\frac12 + i t)|$ màu xám trên cùng khoảng đó, tính bằng công thức tổng Euler-Maclaurin.
:::

Trên đường thẳng $\operatorname{Re} s = 1$, môđun luôn lớn hơn $0.3$ trong khoảng này, còn trên đường tới hạn nó bằng $0$ tại $t \approx 14.1347$, $21.0220$ và $25.0109$. Điều kiện của @thm:gelf-wiener, rằng một hàm không có không điểm trên một đường thẳng, chính là điều kiện Wiener cần cho các số nguyên tố.

::: check chk:gelf-applications
1. Tìm phổ của $T_g$ trên $C[0, 1]$ với $g(s) = s (1 - s)$.
2. Cho $g(x) = e^{i \pi x}$ trên $[0, 1]$. Chứng minh rằng $M_g$ là unita, và tìm $\sigma(M_g)$.
3. Cho $f$ là hàm chỉ thị của $[0, 1]$. Tìm $f * f$, và kiểm tra rằng $\varphi_\xi(f * f) = \varphi_\xi(f)^2$ với $\xi \ne 0$.
:::
