---
title: "Các toán tử giao hoán"
source: content/N12-spectral-theory/04-unbounded-spectral-theorem/05-spub-commuting.md
source_hash: "b0a48e50"
translator: agent
reviewed_by: ""
---

Với các toán tử không bị chặn, $A B = B A$ là điều kiện sai, như ví dụ của Nelson ở cuối mục này cho thấy. Điều kiện đúng được đặt lên các độ đo giá trị phép chiếu.

::: definition def:spub-strongly-commuting (Các toán tử giao hoán mạnh)
Hai toán tử tự liên hợp $A$ và $B$ trong $\mathcal{H}$ là **các toán tử giao hoán mạnh**, hay giao hoán mạnh với nhau, nếu $E_A(\Omega) E_B(\Omega') = E_B(\Omega') E_A(\Omega)$ với mọi tập Borel $\Omega, \Omega' \subseteq \mathbb{R}$.
:::

::: proposition prop:spub-commuting-resolvents (Các giải thức giao hoán)
Các toán tử tự liên hợp $A$ và $B$ giao hoán mạnh khi và chỉ khi $R_A(z) R_B(w) = R_B(w) R_A(z)$ với mọi $z, w \in \{ i, -i \}$, và khi đó điều này đúng với mọi $z$ và $w$ không thực.
:::

::: proof
Với $z$ không thực, lập luận ở phần duy nhất trong phép chứng minh của @thm:spub-spectral cho $R_A(z) = \int (z - \lambda)^{-1} \, dE_A(\lambda)$. Vì $(z - \lambda)^{-1}$ là một giới hạn đều của các hàm đơn giản, $R_A(z)$ là một giới hạn theo chuẩn của các tổ hợp tuyến tính của các phép chiếu $E_A(\Omega)$ theo @eq:spbd-pvm-norm. Điều tương tự đúng với $R_B(w)$, nên sự giao hoán mạnh cho các giải thức giao hoán. Đảo lại, giả sử bốn tích đó giao hoán. Theo nhận xét sau @thm:spub-spectral, $R_B(i)$ và $R_B(-i)$ khi đó giao hoán với mọi $E_A(\Omega)$. Theo cùng nhận xét đó áp dụng cho $B$, mỗi $E_A(\Omega)$ giao hoán với mọi $E_B(\Omega')$.
:::

Vậy $A$ và $B$ giao hoán mạnh khi mọi hàm bị chặn của $A$ giao hoán với mọi hàm bị chặn của $B$. Với $A$ và $B$ bị chặn, điều này có nghĩa là $A B = B A$, theo phần 4 của @thm:spbd-borel-calculus.

::: example ex:spub-position-momentum (Vị trí và động lượng)
Cho $Q = M_x$ trên $L^2(\mathbb{R})$ với miền xác định tối đại của nó, và $P = -i \frac{d}{dx}$ trên $H^1(\mathbb{R})$. Trên $\mathcal{S}(\mathbb{R})$, mà cả hai đưa vào chính nó, $(Q P - P Q) u = -i x u' + i (x u)' = i u$, hệ thức đứng sau @thm:uncp-heisenberg. Chúng không giao hoán mạnh. Cho $E_1 = E_Q([0, 1]) = M_{\chi_{[0, 1]}}$ và $E_2 = E_P([-2\pi, 2\pi])$, nhân tử $\chi_{[-1, 1]}(\xi)$ (@ex:spub-momentum). Nếu $E_1$ và $E_2$ giao hoán, $E_1 E_2$ sẽ là phép chiếu lên $\operatorname{ran} E_1 \cap \operatorname{ran} E_2$. Một hàm $u$ trong giao này triệt tiêu bên ngoài $[0, 1]$, và $u(x) = \int_{-1}^1 \hat u(\xi) e^{2\pi i x \xi} \, d\xi$ mở rộng thành một hàm nguyên theo $x$ triệt tiêu trên $(1, 2)$, nên $u = 0$. Do đó $E_1 E_2 = 0$ và $E_2 E_1 = (E_1 E_2)^* = 0$. Nhưng $u(x) = \int_{-1}^1 e^{2\pi i x \xi} \, d\xi = \frac{\sin 2\pi x}{\pi x}$ nằm trong $\operatorname{ran} E_2$ và $E_1 u \ne 0$, vì $u(0) = 2$. Vậy $E_1$ và $E_2$ không giao hoán.
:::

Các họ giao hoán có một độ đo giá trị phép chiếu đồng thời trên $\mathbb{R}^n$. Nhắc lại $h$ và $\tilde h$ từ @sec:spub-multiplication.

::: theorem thm:spub-joint (Định lý phổ đồng thời)
Cho $A_1, \dots, A_n$ là các toán tử tự liên hợp giao hoán mạnh từng đôi một.

1. Có đúng một độ đo giá trị phép chiếu $E$ trên $\mathbb{R}^n$ với $E(\Omega_1 \times \dots \times \Omega_n) = E_{A_1}(\Omega_1) \cdots E_{A_n}(\Omega_n)$ với mọi $\Omega_k \subseteq \mathbb{R}$ Borel. Với độ đo đó, $A_k = \int \lambda_k \, dE(\lambda)$ với mỗi $k$.
2. Nếu $\mathcal{H}$ khả li, thì có một không gian độ đo hữu hạn $(X, \mu)$, các hàm thực đo được $g_1, \dots, g_n$ trên $X$ và một ánh xạ unita $W \colon L^2(X, \mu) \to \mathcal{H}$ với $W^{-1} A_k W = M_{g_k}$ với mọi $k$.
:::

::: proof
*Các toán tử bị chặn.* Cho $B_k = h(A_k)$. Theo phép chứng minh của @thm:spub-multiplication-form, $E_{B_k} = h_* E_{A_k}$, nên các giá trị của các $E_{B_k}$ giao hoán, và chúng tập trung trên $[-1, 1]$. Cố định $m$, chia $[-1, 1]$ thành các khoảng rời nhau $J_1, \dots, J_r$ có độ dài nhiều nhất $1/m$, chọn $c_l \in J_l$, và cho $B_k^{(m)} = \sum_l c_l E_{B_k}(J_l)$. Khi đó $\lVert B_k^{(m)} - B_k \rVert \le 1/m$ theo @eq:spbd-pvm-norm. Với một đa chỉ số $\alpha = (l_1, \dots, l_n)$, cho $P_\alpha = E_{B_1}(J_{l_1}) \cdots E_{B_n}(J_{l_n})$ và $c_\alpha = (c_{l_1}, \dots, c_{l_n})$. Các $P_\alpha$ là các phép chiếu trực giao với $P_\alpha P_\beta = 0$ khi $\alpha \ne \beta$ và $\sum_\alpha P_\alpha = I$, và $B_k^{(m)} = \sum_\alpha (c_\alpha)_k P_\alpha$. Vậy với một đa thức $p$ theo $n$ biến, $p(B^{(m)}) = \sum_\alpha p(c_\alpha) P_\alpha$ có chuẩn nhiều nhất là $\sup_K |p|$, với $K = [-1, 1]^n$. Cho $m \to \infty$, ta được $\lVert p(B_1, \dots, B_n) \rVert \le \sup_K |p|$. Theo @thm:sw-stone-weierstrass, các đa thức trù mật trong $C(K)$, nên $p \mapsto p(B_1, \dots, B_n)$ mở rộng thành một ánh xạ tuyến tính và nhân tính $\Phi$ trên $C(K)$. Nó có $\Phi(\overline f) = \Phi(f)^*$, $\Phi(1) = I$ và $\lVert \Phi(f) \rVert \le \lVert f \rVert_\infty$. Phép dựng của @sec:spbd-borel và @sec:spbd-theorem chỉ dùng các tính chất này và định lý biểu diễn Riesz, vốn cũng đúng trên $K$. Vậy nó cho một độ đo giá trị phép chiếu $G$ trên $\mathbb{R}^n$, tập trung trên $K$, với $\int f \, dG = \Phi(f)$ với mọi $f \in C(K)$.

*Các hình hộp.* Cho $\pi_k(s) = s_k$. Khi đó $(\pi_k)_* G$ có giá bị chặn và $\int s \, d(\pi_k)_* G(s) = \Phi(\pi_k) = B_k$, nên $(\pi_k)_* G = E_{B_k}$ theo tính duy nhất trong @thm:spbd-spectral. Do đó $G(\pi_k^{-1}(\Omega_k)) = E_{B_k}(\Omega_k)$, và vì $\Omega_1 \times \dots \times \Omega_n$ là giao của các tập $\pi_k^{-1}(\Omega_k)$, $G(\Omega_1 \times \dots \times \Omega_n) = E_{B_1}(\Omega_1) \cdots E_{B_n}(\Omega_n)$.

*Trở lại các $A_k$.* Cho $H(s) = (\tilde h(s_1), \dots, \tilde h(s_n))$ và $E = H_* G$. Vì $E_{A_k} = \tilde h_* E_{B_k}$, $E(\Omega_1 \times \dots \times \Omega_n) = \prod_k E_{B_k}(\tilde h^{-1}(\Omega_k)) = \prod_k E_{A_k}(\Omega_k)$. Nói riêng, $(\pi_k)_* E = E_{A_k}$, nên $\int \lambda_k \, dE(\lambda) = \int t \, dE_{A_k}(t) = A_k$ theo @lem:spub-image.

*Tính duy nhất.* Nếu $E'$ là một độ đo khác như vậy, các độ đo hữu hạn $\langle x, E(\cdot) x \rangle$ và $\langle x, E'(\cdot) x \rangle$ trùng nhau trên các hình hộp, vốn đóng với phép giao hữu hạn và sinh ra các tập Borel, nên chúng trùng nhau, và $E = E'$ theo đồng nhất thức phân cực.

*Phần 2.* Với $x \in \mathcal{H}$, cho $\mathcal{H}_x$ là bao đóng của $\{ \int f \, dE \, x : f \text{ Borel bị chặn} \}$. Phép chứng minh của @lem:spbd-cyclic-decomposition, với các toán tử này thay cho các đa thức theo $A$, cho các vectơ $x_1, x_2, \dots$ với $\mathcal{H} = \bigoplus_j \mathcal{H}_{x_j}$, và ta có thể lấy $\lVert x_j \rVert = 2^{-j}$. Theo @eq:spub-bounded-norm, $f \mapsto \int f \, dE \, x_j$ là một phép đẳng cự từ các hàm Borel bị chặn trong $L^2(\mathbb{R}^n, \mu_{x_j})$ lên một không gian con trù mật của $\mathcal{H}_{x_j}$, nên nó mở rộng thành một ánh xạ unita $U_j$. Cho $X$ là hợp rời của các bản sao $X_j$ của $\mathbb{R}^n$ với $\mu = \mu_{x_j}$ trên $X_j$, một độ đo hữu hạn, $\ell \colon X \to \mathbb{R}^n$ là ánh xạ đồng nhất trên mỗi bản sao, và $W = \bigoplus_j U_j$. Khi đó $W^{-1} E(\Omega) W$ là phép nhân với $\chi_\Omega \circ \ell$, vì $E(\Omega) \int f \, dE \, x_j = \int \chi_\Omega f \, dE \, x_j$. Lập luận của @ex:spub-multiplication-pvm bây giờ cho $W^{-1} A_k W = M_{g_k}$ với $g_k = \pi_k \circ \ell$.
:::

Độ đo $E$ là **độ đo phổ đồng thời** của $A_1, \dots, A_n$, và giá của nó là phổ đồng thời của chúng. Với một hàm Borel $f$ trên $\mathbb{R}^n$, ta viết $f(A_1, \dots, A_n) = \int f \, dE$.

::: example ex:spub-partial-derivatives (Các đạo hàm riêng)
Trên $L^2(\mathbb{R}^2)$, cho $P_k = -i \partial_k = \mathcal{F}^{-1} M_{2\pi \xi_k} \mathcal{F}$ trên $\{ u : \xi_k \hat u \in L^2 \}$. Các phép chiếu phổ của chúng là các nhân tử $\chi_\Omega(2\pi \xi_k)$, vốn giao hoán, và độ đo phổ đồng thời là $E(\Omega) = \mathcal{F}^{-1} M_{\chi_\Omega(2\pi\xi)} \mathcal{F}$ với $\Omega \subseteq \mathbb{R}^2$ Borel. Giá của nó, tức là phổ đồng thời, là toàn mặt phẳng. Theo @lem:spub-image, $P_1^2 + P_2^2 = \int (\lambda_1^2 + \lambda_2^2) \, dE(\lambda) = -\Delta$, vì theo mô tả bằng nhân tử của @prop:spub-laplacian, cả miền xác định $D(P_1^2) \cap D(P_2^2)$ của tổng lẫn miền xác định của tích phân đều là $H^2(\mathbb{R}^2)$. Hơn nữa $E_{-\Delta}(\Omega) = E(\{ \lambda : \lambda_1^2 + \lambda_2^2 \in \Omega \})$, nên một phép chiếu phổ của $-\Delta$ là phép chiếu đồng thời của một hình vành khăn (@fig:spub-joint).
:::

::: figure fig:spub-joint {fig=n12-spub-joint width=0.95}
Phổ đồng thời của $-i\partial_1$ và $-i\partial_2$ là mặt phẳng. (a) Một đĩa $\Omega$ và hình chiếu $\pi_1(\Omega)$ của nó trên trục $\lambda_1$: $E(\Omega) \le E(\pi_1^{-1}(\pi_1(\Omega))) = E_{P_1}(\pi_1(\Omega))$. (b) Hình vành khăn $\{ 1 \le \lambda_1^2 + \lambda_2^2 \le 4 \}$, có phép chiếu đồng thời là $E_{-\Delta}([1, 4])$.
:::

Sự giao hoán trên một miền trù mật bất biến chung $D$ là không đủ, ngay cả khi cả hai toán tử đều tự liên hợp cốt yếu trên $D$ [@nelson1959]. Ví dụ của Nelson sống trên mặt Riemann của $\sqrt z$, với $A = -i \partial_x$, $B = -i \partial_y$ và $D$ là các hàm trơn có giá compact cách xa điểm rẽ nhánh (@exr:spub-nelson). Ông cũng chứng minh rằng sự giao hoán trên $D$ là đủ khi có thêm điều kiện là $A^2 + B^2$ tự liên hợp cốt yếu trên $D$.

::: check chk:spub-commuting
1. Cho $A$ tự liên hợp. Chứng minh rằng $A$ giao hoán mạnh với $f(A)$ với mọi hàm Borel thực $f$.
2. Cho $A$ và $B$ giao hoán mạnh. Chứng minh rằng $e^{isA}$ và $e^{itB}$ giao hoán với mọi $s$ và $t$ thực.
:::
