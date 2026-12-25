---
title: "Sóng con"
source: content/C6-signal-processing/07-wavelets/03-wvlt-basis.md
source_hash: "b7b55728"
translator: agent
reviewed_by: ""
---

Cho $(V_j)$ là một giải tích đa phân giải với hàm tỉ lệ $\varphi$ và bộ lọc $h$. Các chi tiết giữa hai tỉ lệ lập thành không gian
$$ W_j = \{ f \in V_{j + 1} : f \perp V_j \} , \qquad V_{j + 1} = V_j \oplus W_j . $$ {#eq:wvlt-details}
Với Haar, hàm $\psi = \mathbf{1}_{[0, 1/2)} - \mathbf{1}_{[1/2, 1)}$ và các bản dời của nó sinh ra $W_0$. Ta tìm một hàm như vậy trong trường hợp tổng quát. Nó nằm trong $V_1$, nên nó cũng có một bộ lọc. Lựa chọn đúng là đảo ngược $h$, đổi dấu xen kẽ, và dời kết quả:
$$ g[n] = (-1)^n \, \overline{h[1 - n]} , \qquad \psi(x) = \sqrt2 \sum_{n \in \mathbb{Z}} g[n] \, \varphi(2x - n) . $$ {#eq:wvlt-psi}
Với Haar, ta được $g[0] = \frac{1}{\sqrt2}$ và $g[1] = -\frac{1}{\sqrt2}$, nên $\psi$ là sóng con Haar. Cho $m_1 = \frac{1}{\sqrt2} \hat g$. Đặt $l = 1 - n$ trong tổng, ta có
$$ m_1(\omega) = \frac{1}{\sqrt2} \sum_l (-1)^{1 - l} \, \overline{h[l]} \, e^{-i(1 - l)\omega} = -e^{-i\omega} \, \overline{m_0(\omega + \pi)} . $$ {#eq:wvlt-m1}
Tần số nào $h$ cho đi qua thì $g$ chặn lại. Vậy $g$ là một bộ lọc thông cao.

::: lemma lem:wvlt-unitary (Một ma trận unita) {lean="none: the unitary matrix of the two filters needs their responses m_0 and m_1 as functions in L^2 of the circle with the conjugate mirror condition almost everywhere, which the Lean files do not develop"}
Cho $h$ là một bộ lọc gương liên hợp. Với hầu hết $\omega$, ma trận
$$ M(\omega) = \begin{pmatrix} m_0(\omega) & m_0(\omega + \pi) \\ m_1(\omega) & m_1(\omega + \pi) \end{pmatrix} $$ {#eq:wvlt-matrix}
là unita. Ánh xạ đưa một cặp $(a, d) \in \ell^2(\mathbb{Z}) \times \ell^2(\mathbb{Z})$ đến dãy
$$ c[n] = \sum_k h[n - 2k] \, a[k] + \sum_k g[n - 2k] \, d[k] $$ {#eq:wvlt-synthesis}
là một ánh xạ unita lên $\ell^2(\mathbb{Z})$.
:::

::: proof
Các hàng của $M$ có chuẩn $1$ theo @eq:wvlt-cmf và @eq:wvlt-m1. Theo @eq:wvlt-m1 và chu kỳ $2\pi$, tích của chúng là
$$ m_0(\omega) \, \overline{m_1(\omega)} + m_0(\omega + \pi) \, \overline{m_1(\omega + \pi)} = -e^{i\omega} m_0(\omega) \, m_0(\omega + \pi) + e^{i\omega} m_0(\omega + \pi) \, m_0(\omega) = 0 . $$
Vậy $M(\omega)$ là unita. Với các dãy hữu hạn $a$, $d$, biến đổi của @eq:wvlt-synthesis là
$$ \tfrac{1}{\sqrt2} \, \hat c(\omega) = m_0(\omega) \, \hat a(2\omega) + m_1(\omega) \, \hat d(2\omega) . $$ {#eq:wvlt-synthesis-hat}
Vì $\hat a(2\omega)$ và $\hat d(2\omega)$ có chu kỳ $\pi$, các giá trị tại $\omega$ và $\omega + \pi$ gộp lại là
$$ \tfrac{1}{\sqrt2} \, \big( \hat c(\omega), \ \hat c(\omega + \pi) \big) = \big( \hat a(2\omega), \ \hat d(2\omega) \big) \, M(\omega) . $$ {#eq:wvlt-pair}
Một ma trận unita giữ nguyên chuẩn của một hàng, nên $\frac12 |\hat c(\omega)|^2 + \frac12 |\hat c(\omega + \pi)|^2 = |\hat a(2\omega)|^2 + |\hat d(2\omega)|^2$. Ta lấy tích phân trên $[0, \pi]$ và dùng đẳng thức Parseval: $\lVert c \rVert^2 = \lVert a \rVert^2 + \lVert d \rVert^2$. Vậy ánh xạ mở rộng được thành một phép đẳng cự trên mọi cặp, và @eq:wvlt-pair vẫn đúng. Nó là toàn ánh: với $c$ cho trước, giải @eq:wvlt-pair bằng $M(\omega)^{-1} = M(\omega)^*$. Nghiệm tại $\omega + \pi$ trùng với nghiệm tại $\omega$, vì hai thành phần của vế trái @eq:wvlt-pair và hai cột của $M$ cùng đổi chỗ. Vậy nghiệm gồm các hàm của $2\omega$, và chúng thuộc $L^2$.
:::

::: theorem thm:wvlt-mallat-meyer (Mallat và Meyer) {lean="none: Mallat and Meyer's theorem needs a multiresolution analysis on L^2 of the line, which Mathlib does not have"}
Cho $(V_j)$ là một giải tích đa phân giải với hàm tỉ lệ $\varphi$ và bộ lọc $h$, và cho $\psi$ là hàm trong @eq:wvlt-psi. Với mỗi $j$, các hàm $\psi_{j, k}$, $k \in \mathbb{Z}$, là một cơ sở trực chuẩn của $W_j$. Tất cả các hàm $\psi_{j, k}$, $j, k \in \mathbb{Z}$, gộp lại là một cơ sở trực chuẩn của $L^2(\mathbb{R})$.
:::

::: proof
Theo @eq:wvlt-refinement và @eq:wvlt-psi, dời đi $k$,
$$ \varphi_{0, k} = \sum_n h[n - 2k] \, \varphi_{1, n} , \qquad \psi_{0, k} = \sum_n g[n - 2k] \, \varphi_{1, n} . $$ {#eq:wvlt-two-scale}
Vậy trong cơ sở trực chuẩn $\varphi_{1, n}$ của $V_1$, hàm $\sum_k a[k] \varphi_{0, k} + \sum_k d[k] \psi_{0, k}$ có các hệ số $c[n]$ của @eq:wvlt-synthesis. Theo phần 2 của @prop:wvlt-refinement, $h$ là một bộ lọc gương liên hợp, nên theo @lem:wvlt-unitary ánh xạ $(a, d) \mapsto c$ là unita và toàn ánh. Các ánh xạ unita đưa cơ sở trực chuẩn đến cơ sở trực chuẩn. Vậy các $\varphi_{0, k}$ và các $\psi_{0, k}$ gộp lại là một cơ sở trực chuẩn của $V_1$. Các $\varphi_{0, k}$ là một cơ sở như vậy của $V_0$, do đó các $\psi_{0, k}$ là một cơ sở như vậy của $W_0$. Ánh xạ unita $f \mapsto 2^{j/2} f(2^j x)$ đưa $V_0$, $V_1$ và $W_0$ đến $V_j$, $V_{j + 1}$ và $W_j$, và điều này cho khẳng định thứ nhất với mọi $j$.

Với $i < j$, không gian $W_i$ nằm trong $V_{i + 1} \subseteq V_j$, và $W_j$ trực giao với $V_j$. Vậy tất cả các $\psi_{j, k}$ là trực chuẩn. Để chứng minh chúng đầy đủ, cho $f \in L^2(\mathbb{R})$ và $J > 0$. Từ @eq:wvlt-details,
$$ P_J f - P_{-J} f = \sum_{j = -J}^{J - 1} \sum_k \langle \psi_{j, k}, f \rangle \, \psi_{j, k} . $$ {#eq:wvlt-telescope}
Khi $J \to \infty$, $P_J f \to f$, vì các không gian lớn dần và hợp của chúng trù mật. Vế phải hội tụ trong $L^2$, vì các hệ số theo một hệ trực chuẩn có tổng bình phương hữu hạn. Vậy $P_{-J} f$ cũng có giới hạn. Giới hạn này nằm trong mọi không gian $V_j$, nên nó là $0$. Vậy $f = \sum_{j, k} \langle \psi_{j, k}, f \rangle \, \psi_{j, k}$.
:::

Một **sóng con** là một hàm $\psi$ mà các $\psi_{j, k}$ là một cơ sở trực chuẩn của $L^2(\mathbb{R})$. Theo @thm:wvlt-mallat-meyer, mọi giải tích đa phân giải cho một sóng con. Tổng trên các tỉ lệ mịn là một tổng các chi tiết, như với trung bình và hiệu: $P_{j + 1} f = P_j f + \sum_k \langle \psi_{j, k}, f \rangle \, \psi_{j, k}$.

::: example ex:wvlt-two-extremes (Các sóng con Haar và Shannon)
Với $\varphi = \operatorname{sinc}$, ta có $\hat\varphi = \mathbf{1}_{[-1/2, 1/2]}$, và @eq:wvlt-refinement-hat cho $m_0(\omega) = 1$ khi $|\omega| < \frac\pi2$ và $0$ khi $\frac\pi2 < |\omega| \le \pi$. Vậy theo @eq:wvlt-m1,
$$ \hat\psi(\xi) = m_1(\pi\xi) \, \hat\varphi\big( \tfrac\xi2 \big) = -e^{-i\pi\xi} \, \mathbf{1}_{\{1/2 < |\xi| \le 1\}}(\xi) , \qquad \psi(x) = \operatorname{sinc}(y) - 2 \operatorname{sinc}(2y) , \quad y = x - \tfrac12 . $$
Hàm $\psi_{j, k}$ của Shannon chiếm đúng quãng tám $2^{j - 1} < |\xi| \le 2^j$, nhưng nó chỉ giảm như $\frac{1}{|x|}$. Vậy độ trải của nó là vô hạn. Với Haar thì ngược lại: $\psi$ sống trên $[0, 1)$, nhưng $|\hat\psi(\xi)|$ có cỡ $\frac{1}{|\xi|}$ và $\Delta(\hat\psi) = \infty$.
:::

Đây cũng là hai thái cực trong @sec:tfrq-balian-low. Ở đó định lý Balian-Low nói rằng không có cơ sở trực chuẩn nào gồm các cửa sổ được dời và điều biến nằm giữa chúng. Với sóng con thì không có trở ngại như vậy. Thay hàm hộp $\hat\varphi$ bằng một hàm trơn, Meyer tìm được một sóng con trực chuẩn $\psi$ trong không gian Schwartz [@daubechies1992, Chapter 4]. Trong @sec:wvlt-daubechies ta sẽ gặp các sóng con liên tục có giá compact.

Sự khác biệt nằm ở hình dạng của các hộp (@fig:wvlt-tilings). Hộp của $\psi_{j, k}$ có bề rộng $2^{-j}$ và chiều cao $2^{j - 1}$ ở mỗi phía của tần số $0$. Các tỉ lệ mịn thấy những tần số cao trong thời gian ngắn, và các tỉ lệ thô thấy những tần số thấp trong thời gian dài. Điều này hợp với các tín hiệu có những tiếng tách ngắn và những đoạn chậm dài. Nó không hợp với một âm thuần dài có tần số cao.

::: figure fig:wvlt-tilings {fig=c6-wvlt-tilings width=0.95}
Một vectơ cơ sở mô tả phần nào của mặt phẳng thời gian (theo chiều ngang) và tần số (theo chiều dọc)? Bên trái: các mẫu đơn lẻ, chỉ sắc nét theo thời gian. Ở giữa: một hệ Gabor, với các hộp bằng nhau. Bên phải: các sóng con, với các hộp có bề rộng giảm một nửa khi tần số tăng gấp đôi. Mọi hộp có cùng diện tích. Mỗi hộp sẫm màu là một ví dụ cho một vectơ cơ sở.
:::

::: check chk:wvlt-basis
1. Với bộ lọc $h[0], h[1], h[2], h[3]$, những $g[n]$ nào khác không, và $\psi$ sống trên khoảng nào nếu $\varphi$ sống trên $[0, 3]$?
2. Cho $\hat\varphi$ liên tục với $\hat\varphi(0) = 1$, và cho $h$ hữu hạn. Vì sao $\int \psi = 0$?
3. $\psi_{3, k}$ của Shannon sống trong quãng tám nào?
:::
