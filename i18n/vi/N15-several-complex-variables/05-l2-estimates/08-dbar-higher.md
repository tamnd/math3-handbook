---
title: "Các dạng bậc cao hơn"
source: content/N15-several-complex-variables/05-l2-estimates/08-dbar-higher.md
source_hash: "30e81b5d"
translator: agent
reviewed_by: ""
---

Đối với các dạng kiểu $(0, q)$ với $q \ge 1$, chỉ có phần đại số của các hệ số thay đổi. Ta giả sử rằng dạng Levi của $\varphi$ không nhỏ hơn $c \lvert w \rvert^2$, và khi đó ta không cần ma trận nghịch đảo.

## Đồng nhất thức cho các dạng kiểu (0, q)

Ta mở rộng các hệ số $f_J$ của một dạng kiểu $(0, q)$ ra mọi đa chỉ số $J$ có độ dài $q$, sao cho $f_J$ đổi dấu khi đổi chỗ hai chỉ số. Nói riêng, $f_J = 0$ nếu một chỉ số xuất hiện hai lần. Với một đa chỉ số $K$ có độ dài $q - 1$, đặt $jK = (j, k_1, \ldots, k_{q-1})$. Trong một tổng theo $J$ và $j \in J$, mỗi số hạng $f_J$ bằng $\pm f_{jK}$ với $K = J \setminus j$. Vậy
$$ {\sum_{\lvert K \rvert = q - 1}}' \sum_{j=1}^n \lvert f_{jK} \rvert^2 = q \, \lvert f \rvert^2 . $$ {#eq:dbar-q-count}

::: proposition prop:dbar-identity-q (Đồng nhất thức cơ bản cho các dạng kiểu $(0, q)$) {lean="none: thư viện không có mệnh đề này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở, $\varphi \in C^\infty(\Omega)$ là một hàm thực và $1 \le q \le n$. Cho $f$ là một dạng kiểu $(0, q)$ có các hệ số thuộc $C^2(\Omega)$ và có giá compact. Khi đó
$$ {\sum_{\lvert K \rvert = q-1}}' \Big\lVert \sum_{j=1}^n \delta_j f_{jK} \Big\rVert_\varphi^2 + \lVert \bar\partial f \rVert_\varphi^2 = {\sum_{\lvert J \rvert = q}}' \sum_{k=1}^n \lVert \bar\partial_k f_J \rVert_\varphi^2 + {\sum_{\lvert K \rvert = q-1}}' \int_\Omega \sum_{j,k=1}^n \varphi_{j \bar k} \, f_{jK} \, \bar f_{kK} \, e^{-\varphi} \, d\lambda . $$ {#eq:dbar-identity-q}
:::

::: proof
Với mỗi $K$ cố định, chứng minh của @eq:dbar-first-term, trong đó $f_{jK}$ thay cho $f_j$, cho ta số hạng thứ nhất dưới dạng tổng của số hạng cuối cùng và $\sum_K' \sum_{j,k} (\bar\partial_j f_{kK}, \bar\partial_k f_{jK})_\varphi$. Vậy ta cần công thức sau tại từng điểm:
$$ \lvert \bar\partial f \rvert^2 = {\sum_{\lvert J \rvert = q}}' \sum_{k=1}^n \lvert \bar\partial_k f_J \rvert^2 - {\sum_{\lvert K \rvert = q-1}}' \sum_{j,k=1}^n \overline{\bar\partial_j f_{kK}} \; \bar\partial_k f_{jK} . $$ {#eq:dbar-q-pointwise}

Cho $M = (m_0, \ldots, m_q)$ là một đa chỉ số tăng. Hệ số của $d\bar z_M$ trong $\bar\partial f$ là $\sum_i (-1)^i \bar\partial_{m_i} f_{M \setminus m_i}$. Trong bình phương giá trị tuyệt đối của hệ số này có hai loại số hạng.

*Các chỉ số bằng nhau.* Các số hạng $\lvert \bar\partial_{m_i} f_{M \setminus m_i} \rvert^2$ của tất cả các $M$ có tổng bằng $\sum_J' \sum_{k \notin J} \lvert \bar\partial_k f_J \rvert^2$. Các số hạng có $j = k$ của tổng thứ hai trong @eq:dbar-q-pointwise là $\sum_J' \sum_{k \in J} \lvert \bar\partial_k f_J \rvert^2$, với dấu trừ. Vậy các phần này của hai vế bằng nhau.

*Các chỉ số khác nhau.* Với $i \ne l$, đặt $k = m_i$, $j = m_l$ và $K = M \setminus \{ j, k \}$. Nếu $l < i$ thì $f_{M \setminus k} = (-1)^l f_{jK}$ và $f_{M \setminus j} = (-1)^{i-1} f_{kK}$. Nếu $l > i$ thì các dấu là $(-1)^{l-1}$ và $(-1)^i$. Trong cả hai trường hợp, tích với $(-1)^{i + l}$ bằng $-1$, và số hạng là $- \bar\partial_k f_{jK} \; \overline{\bar\partial_j f_{kK}}$. Mọi cặp $j \ne k$ cùng với mọi $K$ không chứa $j$ lẫn $k$ xuất hiện đúng một lần. Nếu $j$ hoặc $k$ thuộc $K$ thì số hạng bằng 0.
:::

Với $a = \sum a_k \, d\bar z_k$, cũng các phép tính đại số đó, trong đó các số $a_k$ thay cho $\bar\partial_k$, cho ta
$$ \lvert a \wedge f \rvert^2 = \lvert a \rvert^2 \lvert f \rvert^2 - {\sum_{\lvert K \rvert = q-1}}' \Big\lvert \sum_{j=1}^n \bar a_j \, f_{jK} \Big\rvert^2 . $$ {#eq:dbar-wedge}
Vậy cả $\lvert a \wedge f \rvert^2$ và tổng theo $K$ đều không vượt quá $\lvert a \rvert^2 \lvert f \rvert^2$. Với $q = 1$, đây là @eq:dbar-lagrange.

Giả sử $L_\varphi(z; w) \ge c \, \lvert w \rvert^2$ với mọi $z$ và $w$. Với mỗi $K$, ta dùng bất đẳng thức này cho vectơ $w_j = f_{jK}$, rồi cộng lại nhờ @eq:dbar-q-count:
$$ {\sum_{\lvert K \rvert = q-1}}' \sum_{j,k=1}^n \varphi_{j \bar k} \, f_{jK} \, \bar f_{kK} \ge q \, c \, \lvert f \rvert^2 . $$ {#eq:dbar-qc}

## Định lý cho các dạng kiểu (0, q)

::: theorem thm:dbar-higher (Đánh giá cho các dạng kiểu $(0, q)$) {lean="none: thư viện không có định lý này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở giả lồi, $1 \le q \le n$ và $c > 0$. Cho $\varphi \in C^\infty(\Omega)$ là một hàm thực sao cho $\varphi - c \lvert z \rvert^2$ là đa điều hòa dưới. Cho $f \in L^2_{(0,q)}(\Omega, \varphi)$ thỏa mãn $\bar\partial f = 0$ theo nghĩa phân bố. Khi đó tồn tại $u \in L^2_{(0,q-1)}(\Omega, \varphi)$ sao cho
$$ \bar\partial u = f \qquad \text{và} \qquad \int_\Omega \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le \frac{1}{q c} \int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda . $$ {#eq:dbar-higher}
:::

::: proof
Ta đi theo các Mục 5.4 đến 5.7 và nêu những chỗ thay đổi.

*Toán tử liên hợp.* Hệ số của $d\bar z_J$ trong $\bar\partial u$ là $\sum_i (-1)^{i-1} \bar\partial_{j_i} u_{J \setminus j_i}$, và $(-1)^{i-1} f_J = f_{j_i K}$ với $K = J \setminus j_i$. Vậy $\sum_J' \bar f_J \, (\bar\partial u)_J = \sum_K' \sum_j \bar f_{jK} \, \bar\partial_j u_K$, và như trong @prop:dbar-adjoint-formula
$$ (T^* f)_K = - e^{\varphi_1} \sum_{j=1}^n \partial_j \big( e^{-\varphi_2} f_{jK} \big) . $$
Phần 2 và phần 3 của mệnh đề đó đúng với mỗi $K$ khi $f_{jK}$ thay cho $f_j$.

*Tính trù mật.* Các sai số do cắt là $e^{\varphi_1 - \varphi_2} \sum_j (\partial_j \eta_\nu) \, f_{jK}$ và $\bar\partial \eta_\nu \wedge f$. Theo @eq:dbar-wedge, cả hai có các cận của @eq:dbar-error-t và @eq:dbar-error-s. Bước thứ hai không thay đổi.

*Đánh giá.* Như trong @eq:dbar-adjoint-psi, $\sum_j \delta_j f_{jK} = - e^\psi (T^* f)_K - \sum_j (\partial_j \psi) f_{jK}$. Ta lấy tổng các bình phương theo $K$ và dùng @eq:dbar-wedge cho tổng cuối cùng. Cùng với @prop:dbar-identity-q, ta được @cor:dbar-estimate, trong đó vế trái của @eq:dbar-qc thay cho dạng Levi.

*Chứng minh định lý.* Ta chọn $\chi$ như trước, không có số hạng $\log(1 + \Lambda)$. Với $\Phi = \varphi + \chi(p)$, dạng Levi không nhỏ hơn $\big( c + (1 + \frac1\varepsilon) \lvert \partial \psi \rvert^2 \big) \lvert w \rvert^2$. Theo @eq:dbar-qc áp dụng cho $\Phi$, với $g \in \operatorname{dom} T^* \cap \ker S$ ta có
$$ q c \int_\Omega \lvert g \rvert^2 e^{-\Phi} \, d\lambda \le (1 + \varepsilon) \, \lVert T^* g \rVert_{\varphi_1}^2 . $$
Vì $e^{-\varphi_2} \le e^{-\varphi/2} e^{-\Phi/2}$, bất đẳng thức Cauchy-Schwarz cho ta
$$ \lvert (f, g)_{\varphi_2} \rvert^2 \le \int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda \cdot \int_\Omega \lvert g \rvert^2 e^{-\Phi} \, d\lambda \le \frac{1 + \varepsilon}{q c} \int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda \cdot \lVert T^* g \rVert_{\varphi_1}^2 . $$
Ta cũng có $\lvert f \rvert^2 e^{-\varphi_2} \le \lvert f \rvert^2 e^{-\varphi}$, nên $f \in \ker S$. Phần còn lại như trước, với giới hạn yếu ở từng hệ số.
:::

::: example ex:dbar-sharp-q (Hằng số 1/q)
Cho $\Omega = \mathbb{C}^n$, $\varphi = \lvert z \rvert^2$ và $f = d\bar z_1 \wedge \cdots \wedge d\bar z_q$. Ở đây $c = 1$, và định lý cho ta một nghiệm thỏa mãn $\int \lvert u \rvert^2 e^{-\varphi} \le \frac1q \pi^n$. Một nghiệm có độ lớn này là
$$ u = \frac1q \sum_{i=1}^q (-1)^{i-1} \bar z_i \; d\bar z_1 \wedge \cdots \widehat{d\bar z_i} \cdots \wedge d\bar z_q , $$
trong đó dấu mũ có nghĩa là thừa số này được bỏ đi. Mỗi số hạng cho ta $\bar\partial (\ldots) = \frac1q f$, và $\int \lvert u \rvert^2 e^{-\varphi} d\lambda = \frac{1}{q^2} \cdot q \cdot \pi^n$. @exr:dbar-exact-q cho thấy rằng không có nghiệm nào có tích phân nhỏ hơn.
:::

Một dạng kiểu $(p, q)$ có dạng $\sum_I' dz_I \wedge f_I$ với các dạng $f_I$ kiểu $(0, q)$, và $\bar\partial$ tác động lên từng $f_I$, sai khác dấu $(-1)^p$. Vậy định lý cũng đúng cho các dạng này, với cùng hằng số.

## Không có trọng

::: corollary cor:dbar-local (Nghiệm trong $L^2_{\mathrm{loc}}$) {lean="none: thư viện không có hệ quả này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở giả lồi và $1 \le q \le n$. Cho $f$ là một dạng kiểu $(0, q)$ có hệ số trong $L^2_{\mathrm{loc}}(\Omega)$ và thỏa mãn $\bar\partial f = 0$ theo nghĩa phân bố. Khi đó tồn tại một dạng $u$ kiểu $(0, q-1)$ có hệ số trong $L^2_{\mathrm{loc}}(\Omega)$ sao cho $\bar\partial u = f$.
:::

::: proof
Gọi $p$ là hàm của @thm:plsh-exhaustion, và gọi $A_m$ là tích phân của $\lvert f \rvert^2$ trên $\{ m - 1 \le p < m \}$, với $m \in \mathbb{Z}$. Vì $\{ p \le 0 \}$ compact, ta có $\int_{\{ p < 0 \}} \lvert f \rvert^2 < \infty$. Chọn một hàm lồi, tăng $\chi \in C^\infty(\mathbb{R})$ sao cho $\chi \ge 0$ và $\chi(t) \ge \log(2^m (1 + A_m))$ với $t \ge m - 1 \ge 0$. Hàm $\varphi = \lvert z \rvert^2 + \chi(p)$ thỏa mãn giả thiết của @thm:dbar-higher với $c = 1$, và $\int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda \le \int_{\{p < 0\}} \lvert f \rvert^2 d\lambda + \sum_{m \ge 1} 2^{-m} < \infty$. Nghiệm $u$ có các hệ số thuộc $L^2_{\mathrm{loc}}(\Omega)$.
:::

Nếu $f$ trơn thì $u$ không nhất thiết trơn khi $q \ge 2$. Ta có thể cộng thêm $\bar\partial v$ với một dạng $v$ không trơn kiểu $(0, q-2)$. Với $q = 1$, mục tiếp theo cho thấy rằng mọi nghiệm đều trơn.

::: check chk:dbar-higher
1. Viết @eq:dbar-wedge một cách tường minh với $n = 2$ và $q = 2$.
2. Cho $n = q = 2$ và $\varphi = \lvert z_1 \rvert^2 + 3 \lvert z_2 \rvert^2$. Tính vế trái của @eq:dbar-qc với $f = f_{12} \, d\bar z_1 \wedge d\bar z_2$. Thừa số $q c$ có phải là tốt nhất không?
3. Vì sao @eq:dbar-higher đúng cho mỗi nghiệm $u$ có chuẩn nhỏ nhất, nếu bất đẳng thức này đúng cho một nghiệm nào đó?
:::
