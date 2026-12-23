---
title: "Bài tập"
source: content/N12-spectral-theory/06-quadratic-forms/exercises.md
source_hash: "11bc5ebf"
translator: agent
reviewed_by: ""
---

::: exercise exr:qfrm-multiplication {level=1}
Cho $\mu$ là một độ đo σ-hữu hạn trên $X$ và $g \ge 0$ đo được. Cho $q(u) = \int g |u|^2 \, d\mu$ trên $Q(q) = \{ u \in L^2 : g^{1/2} u \in L^2 \}$. Chứng minh rằng $q$ đóng, và rằng toán tử của nó là $M_g$ trên miền xác định tối đại $\{ u : g u \in L^2 \}$. Chứng minh rằng $C = \{ u \in L^2 : u = 0 \text{ tại mọi điểm có } g > n, \text{ với ít nhất một } n \}$ là một lõi của dạng.
:::

::: exercise exr:qfrm-c1-closure {level=1}
Cho $q(u) = \int_0^1 |u'|^2$ trên $C^1[0, 1] \subset L^2(0, 1)$. Chứng minh rằng $q$ đóng hóa được và bao đóng của nó là dạng $q_N$ của @ex:qfrm-interval-forms, nên toán tử của nó là toán tử Neumann. Chứng minh rằng thu hẹp của $q$ trên $\{ u \in C^1[0, 1] : u(0) = u(1) = 0 \}$ có bao đóng $q_D$.
:::

::: exercise exr:qfrm-half-line-friedrichs {level=1}
Cho $S = -\frac{d^2}{dx^2}$ trên $C_c^\infty(0, \infty) \subset L^2(0, \infty)$. Chứng minh rằng $S \ge 0$, rằng miền xác định của bao đóng của dạng $q_S$ là $\{ u \in H^1(0, \infty) : u(0) = 0 \}$, và rằng mở rộng Friedrichs của $S$ là toán tử $A_D^{+}$ của Chương 4. Mở rộng không âm nào có điều kiện Neumann $u'(0) = 0$, và dạng của nó là gì?
:::

::: exercise exr:qfrm-robin-large {level=1}
Cho $\lambda_1(h)$ là trị riêng đầu tiên của toán tử Robin trong @ex:qfrm-interval-forms. Từ các dạng, chứng minh rằng $\lambda_1(h)$ tăng theo $h \ge 0$ và nhiều nhất bằng $\pi^2$. Hàm riêng chẵn $\cos k (x - \frac12)$ cho phương trình $k \tan \frac k2 = h$. Đặt $k = \pi - \delta$ và chứng minh rằng
$$ \lambda_1(h) = \pi^2 - \frac{4\pi^2}{h} + O(h^{-2}) \qquad (h \to \infty) . $$
So sánh với $6.9047$ khi $h = 10$ và $9.4865$ khi $h = 100$.
:::

::: exercise exr:qfrm-lsc-weak {level=2}
Chứng minh lại @prop:qfrm-lower-semicontinuous, dùng tính compact yếu thay cho các tổ hợp lồi. Cho $q$ đóng và bị chặn dưới bởi $m$, và cho $u_n \to u$ trong $\mathcal{H}$ với $\liminf q(u_n) = c < \infty$. Chuyển sang một dãy con với $q(u_n) \to c$, bị chặn theo chuẩn của dạng, và dùng phần 2 của @thm:wtop-reflexive-ball trong không gian Hilbert $Q(q)$ để tìm một giới hạn yếu $v$. Chứng minh rằng $v = u$, và dùng @cor:wtop-lower-semicontinuous cho chuẩn của $Q(q)$. Sau đó chứng minh chiều ngược lại: một dạng nửa liên tục dưới thì đóng.
:::

::: exercise exr:qfrm-domain-inclusion {level=2}
Chứng minh @prop:qfrm-domain-inclusion. Chứng minh rằng phép thác triển bởi $0$ đưa $C_c^\infty(U)$ vào $C_c^\infty(V)$ với cùng các chuẩn trong $H^1(\mathbb{R}^n)$, rồi chuyển sang các bao đóng. Sau đó dùng phần 1 của @thm:qfrm-representation. Chứng minh thêm rằng $\inf \sigma(-\Delta_U)$ là một hàm giảm của $U$, theo nghĩa $U \subset V$ cho bất đẳng thức, và rằng dấu bằng có thể xảy ra với $U \ne V$.
:::

::: exercise exr:qfrm-neumann-box {level=2}
Chứng minh @prop:qfrm-neumann-box. Với phần 1, hãy đưa về một khoảng và dùng thác triển chẵn có chu kỳ $2a$. Với phần 2, cho $k_j \ge 1$, và cho $s_{k,j}$ là $c_k$ với nhân tử $\cos(k_j \pi x_j / a_j)$ được thay bởi $\sin(k_j \pi x_j / a_j)$. Chứng minh rằng $\langle s_{k,j}, \partial_j u \rangle = -(k_j \pi / a_j) \langle c_k, u \rangle$ với $u \in H^1(R)$, và rằng các hàm $s_{k,j}$ với $k_j \ge 1$ lập thành một cơ sở trực chuẩn khác. Với phần 3, hãy so sánh với @exr:qfrm-multiplication.
:::

::: exercise exr:qfrm-half-line-robin {level=2}
Với $\alpha$ thực, cho $q(u) = \int_0^\infty |u'|^2 + \alpha |u(0)|^2$ trên $H^1(0, \infty)$. Chứng minh rằng $|u(0)|^2 \le \varepsilon \lVert u' \rVert^2 + \varepsilon^{-1} \lVert u \rVert^2$ với $\varepsilon > 0$, và suy ra rằng $q$ đóng và bị chặn dưới. Chứng minh rằng toán tử của nó là $-u''$ với điều kiện $u'(0) = \alpha u(0)$. Với $\alpha < 0$, chứng minh rằng $e^{\alpha x}$ là một hàm riêng với trị riêng $-\alpha^2$, và rằng $q(u) \ge -\alpha^2 \lVert u \rVert^2$.
:::

::: exercise exr:qfrm-form-sum {level=2}
Cho $q_1 \ge m_1$ và $q_2 \ge m_2$ là các dạng đóng với các toán tử $A_1$ và $A_2$. Chứng minh rằng $q = q_1 + q_2$ trên $Q(q_1) \cap Q(q_2)$ đóng và bị chặn dưới bởi $m_1 + m_2$. Nếu $Q(q_1) \cap Q(q_2)$ trù mật, toán tử của $q$ là *tổng dạng* $A_1 \dotplus A_2$. Chứng minh rằng $A_1 + A_2 \subset A_1 \dotplus A_2$. Cho $V \ge 0$ là một hàm đo được trên $\mathbb{R}^n$, khả tích trên các tập bị chặn. Chứng minh rằng $-\Delta \dotplus M_V$ được xác định, mặc dù $D(-\Delta) \cap D(M_V)$ có thể là $\{0\}$.
:::

::: exercise exr:qfrm-ball {level=3}
Cho $B$ là hình cầu đơn vị trong $\mathbb{R}^n$. Đặt một hình lập phương trong $B$ và một hình lập phương bao quanh nó, rồi dùng @prop:qfrm-domain-inclusion và @ex:qfrm-box để chứng minh rằng
$$ \frac{n \pi^2}{4} \le \lambda_1(B) \le \frac{n^2 \pi^2}{4} . $$
Với $n = 2$, hãy so sánh với giá trị đúng $j_{0,1}^2 \approx 5.7832$ của @ex:qfrm-disk. Cận nào gần hơn, và vì sao?
:::

::: exercise exr:qfrm-punctured-disk {level=3}
Cho $D$ là hình tròn đơn vị, $p_k = (2^{-k}, 0)$ với $k \ge 1$, và $U = D \setminus (\{0\} \cup \{ p_k : k \ge 1 \})$, một tập mở có biên gồm vô hạn điểm. Chứng minh rằng $Q_U = Q_D$ và $-\Delta_U = -\Delta_D$. Dùng các hàm cắt của @ex:qfrm-punctured: trước hết bỏ đi một lân cận của $0$, rồi bỏ đi hữu hạn điểm $p_k$ còn lại trong giá.
:::

::: exercise exr:qfrm-krein-zero {level=3}
Cho $A_K$ là toán tử của @ex:qfrm-krein-interval. Bằng tích phân từng phần, chứng minh trực tiếp rằng $A_K$ đối xứng và $\ge 0$, và rằng $\ker A_K$ được sinh bởi $1$ và $x$. Chứng minh rằng $A_K - z$ là toàn ánh với $z = -1$, nên $A_K$ tự liên hợp. Tìm mọi trị riêng: chứng minh rằng các hàm riêng lẻ $\sin k (x - \frac12)$ đòi hỏi $\tan \frac k2 = \frac k2$, và tìm nghiệm đầu tiên $k \approx 8.9868$ bằng phép chia đôi.
:::

::: exercise exr:qfrm-interval-positivity {level=3}
Dùng phần 2 của @thm:qfrm-beurling-deny và dạng $q_D$, chứng minh rằng $e^{-tA_D}$ bảo toàn tính dương trên $L^2(0, 1)$. Viết nhân của $e^{-tA_D}$ dưới dạng chuỗi $2 \sum_{k \ge 1} e^{-k^2 \pi^2 t} \sin k\pi x \sin k\pi y$. Vì sao với $t$ nhỏ, tính dương của nó không thấy rõ từ chuỗi? Chứng minh tính dương với $t$ lớn từ số hạng đầu tiên.
:::

::: exercise exr:qfrm-half-square {level=3}
Cho $T = \{ (x, y) : 0 < y < x < \pi \}$, nửa của hình vuông $W = (0, \pi)^2$ nằm dưới đường chéo. Chứng minh rằng $u = \sin x \sin 2y - \sin 2x \sin y$ triệt tiêu trên $\partial T$, rằng $-\Delta u = 5 u$, và rằng $u \ne 0$ tại mọi điểm của $T$. Cho $v$ là một hàm riêng của $-\Delta_T$, và thác triển nó lên $W$ bởi $v(y, x) = -v(x, y)$. Chứng minh rằng thác triển này nằm trong $Q_W$ và là một hàm riêng của $-\Delta_W$, và suy ra rằng $\lambda_1(T) = 5$.
:::

::: exercise exr:qfrm-friedrichs1934 {level=4 source=friedrichs1934}
Friedrichs dựng mở rộng của mình mà không dùng ngôn ngữ các dạng [@friedrichs1934]. Cho $S$ đối xứng, có miền xác định trù mật, với $S \ge 1$.

1. Trên $D(S)$ cho $[u, v] = \langle u, S v \rangle$. Chứng minh rằng đây là một tích trong với $[u, u] \ge \lVert u \rVert^2$, và cho $\mathcal{K}$ là bổ sung đầy đủ.
2. Chứng minh rằng phép bao hàm của $D(S)$ vào $\mathcal{H}$ thác triển thành một đơn ánh bị chặn $\mathcal{K} \to \mathcal{H}$. Về tính đơn ánh, cho $u_n$ là một dãy Cauchy đối với $[\cdot, \cdot]$ với $u_n \to 0$ trong $\mathcal{H}$, và dùng $[u_n, u_n] = [u_n, u_n - u_m] + \langle S u_n, u_m \rangle$.
3. Với $f \in \mathcal{H}$, gọi $Gf \in \mathcal{K}$ là phần tử thỏa mãn $[w, Gf] = \langle w, f \rangle$ với $w \in \mathcal{K}$. Chứng minh rằng $G$ bị chặn, đơn ánh và tự liên hợp trên $\mathcal{H}$, và rằng $A = G^{-1}$ mở rộng $S$.
4. Chứng minh rằng $A$ là toán tử $A_F$ của @thm:qfrm-friedrichs.
:::

::: exercise exr:qfrm-beurlingdeny1958 {level=4 source=beurlingdeny1958}
Beurling và Deny xét các phép co tác động lên giá trị của hàm [@beurlingdeny1958]. Cho $\mathcal{H} = L^2(X, \mu)$, và cho $q \ge 0$ là một dạng đóng với toán tử $A$ sao cho $\bar u \in Q(q)$ và $q(\bar u) = q(u)$ với $u \in Q(q)$. Giả sử rằng với mỗi hàm thực $u \in Q(q)$, hàm $\min(u, 1)$ nằm trong $Q(q)$ và $q(\min(u, 1)) \le q(u)$.

1. Cho $\lambda > 0$ và $f$ là hàm thực với $f \le 1$, và cho $u = \lambda (\lambda + A)^{-1} f$. Chứng minh rằng $u$ làm $J(w) = q(w) + \lambda \lVert w - f \rVert^2$ đạt cực tiểu trên $Q(q)$.
2. Chứng minh rằng $J(\min(u, 1)) \le J(u)$, và suy ra rằng $u \le 1$.
3. Dùng @prop:ston-euler, chứng minh rằng $e^{-tA} f \le 1$ với các hàm thực $f \le 1$ trong $L^2$. Nếu $q$ cũng thỏa mãn điều kiện của phần 2 trong @thm:qfrm-beurling-deny, suy ra rằng $0 \le f \le 1$ cho $0 \le e^{-tA} f \le 1$. Kiểm tra cả hai giả thiết cho các dạng $q_D$ và $q_U$ của chương này.
:::

::: exercise exr:qfrm-lshape-compute {level=2 compute=true}
Với hàm `FirstEigenvalue` của `examples/N12/forms`, tính trị riêng đầu tiên $\lambda_\ell$ của hình chữ L với các bước lưới $\ell = \frac18, \frac1{16}, \frac1{32}, \frac1{64}$. Ước lượng tốc độ $p$ từ $2^p \approx (\lambda_{2\ell} - \lambda_\ell) / (\lambda_\ell - \lambda_{\ell/2})$ và so sánh với $\frac43$. Sau đó ngoại suy: nếu $\lambda_\ell \approx \lambda + c \ell^p$, chứng minh rằng $\lambda \approx \lambda_\ell - (\lambda_{2\ell} - \lambda_\ell) / (2^p - 1)$, và so sánh kết quả với $9.6397238440$. Làm tương tự cho hình vuông đơn vị, với $p = 2$.
:::

::: exercise exr:qfrm-lax-milgram {level=2 lean=true}
Cho `V` là một không gian Hilbert thực và `B : V →L[ℝ] V →L[ℝ] ℝ` là một dạng song tuyến tính bị chặn với `IsCoercive B`. Đây là trường hợp bị chặn của @thm:qfrm-representation. Chứng minh trong Lean với Mathlib rằng với mỗi `f : V` có đúng một `u : V` sao cho `B u v = ⟪f, v⟫` với mọi `v`. Dùng `IsCoercive.continuousLinearEquivOfBilin` và bổ đề `continuousLinearEquivOfBilin_apply` của nó.
:::

## Cùng trao đổi

- Giải thích cho một bạn cùng lớp vì sao một dạng cần ít đạo hàm hơn toán tử của nó.
- Những điều kiện biên nào có thể đưa vào miền xác định của một dạng, và những điều kiện nào phải là điều kiện tự nhiên?
- Làm thế nào để thấy góc lõm của hình chữ L từ các số của phần tử hữu hạn, mà không cần giá trị đúng?
- Dự án: dựng một `Grid` cho hình vuông $(-1, 1)^2$ với một khe cắt từ tâm tới trung điểm của một cạnh, và đo tốc độ của `FirstEigenvalue`. Số mũ nào thay cho $\frac23$?
