---
title: "Lời giải"
source: content/N13-harmonic-analysis/06-multipliers/solutions.md
source_hash: "e70ddcd5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hml-opening
1. Số mũ $\frac12 (\frac1p - \frac12)$ trong @eq:hml-chirp không được dương. Vậy câu trả lời là $p \ge 2$.
2. Phép tịnh tiến $f(x) \mapsto f(x + a)$. Chuẩn của nó là $1$ với mọi $p$.
3. Toán tử thứ hai là toán tử thứ nhất, rồi đến phép tịnh tiến theo $\frac{1}{2\pi}$. Vậy các chuẩn của hai ảnh bằng nhau.
:::

::: answer chk:hml-rules
1. Biến đổi của $\overline f$ là $\overline{\hat f(-\xi)}$. Vậy $\overline{T_m \overline f}$ có ký hiệu $\overline{m(-\xi)}$, và chuẩn của nó là chuẩn của $m$. Phép phản xạ $\xi \mapsto -\xi$ không làm thay đổi chuẩn theo quy tắc 4.
2. Có. Không gian $\mathcal{M}_2$ gồm mọi hàm bị chặn, và $|1/m| \le 1/c$.
3. Chỉ với $b = 0$, vì mỗi phần tử của $\mathcal{M}_1$ hầu khắp nơi bằng một hàm liên tục.
:::

::: answer chk:hml-half-spaces
1. Ta có $V(m) = 2 + 3 + 5 = 10$, và cả hai giới hạn là $0$. Cận là $5 N_p$.
2. Một ánh xạ $\xi \mapsto r\xi + b$ đưa khoảng này sang khoảng kia, và quy tắc 4 nói rằng các chuẩn bằng nhau.
3. Một hình tam giác là giao của ba nửa mặt phẳng, nên cận của nó là $\big( \frac12 (1 + N_p) \big)^3$. Ký hiệu của phần bù là $1$ trừ ký hiệu này, và cận của nó là $1 + \big( \frac12 (1 + N_p) \big)^3$.
:::

::: answer chk:hml-marcinkiewicz
1. Hàm thứ nhất thỏa mãn, vì $|\xi m'(\xi)| = |\cos(\log |\xi|)| \le 1$. Hàm thứ hai thì không: biến phân của nó trên $[2^j, 2^{j+1}]$ vào khoảng $\frac2\pi 2^j$.
2. Trong @eq:hml-weights, ở đó các trọng số $|\delta_{j,i}|$ có tổng không quá $2A$, và trong @lem:hlp-intervals, là bổ đề có hằng số không phụ thuộc vào số các khoảng.
3. Với $a \ge 0$. Khi đó $0 \le m \le 1$, và $m$ đơn điệu ở mỗi phía của $0$. Với $a < 0$ nó không bị chặn.
:::

::: answer chk:hml-mikhlin
1. Lần lượt là $1$, $2$, $2$ và $3$.
2. Ta có $m = 1 - (1 + |\xi|^2)^{-1}$, nên $\nabla m = 2\xi (1 + |\xi|^2)^{-2}$ và $|\xi| \, |\nabla m| = 2|\xi|^2 (1 + |\xi|^2)^{-2} \le \frac12$.
3. Với $2k = n$ tích phân $\int_{|x| > r} |x|^{-2k} dx$ là vô hạn. Thừa số $(2^j r)^{n/2 - k}$ là $1$, nên tổng theo các quãng tám cũng phân kỳ.
:::

::: answer chk:hml-derivatives
1. Với mọi $p$. Biến đổi của $\delta_0$ là $1$, nên $J_{-2} \delta_0 = G$ theo @ex:hml-bessel-kernel, và $G \in L^p$.
2. Ta có $\partial_1 u = T_a (u - \Delta u)$ với $a(\xi) = \frac{2\pi i \xi_1}{1 + 4\pi^2 |\xi|^2}$. Sau phép co giãn $\xi \mapsto \frac{\xi}{2\pi}$ hàm này là $i \xi_1 \langle \xi \rangle^{-2}$, có cấp $-1$. Vậy $a \in \mathcal{M}_p$.
3. Khẳng định 2 và khẳng định 3 chỉ có nghĩa với số nguyên $k$. Trong @eq:hml-split hàm $\xi_j^k$ phải là một đa thức, và $D$ cũng vậy.
:::

::: answer chk:hml-product
1. Với @thm:hml-product thì có, vì mọi đạo hàm bằng $0$ ở nơi $\xi_1, \xi_2 \ne 0$. Với @thm:hml-mikhlin thì không, vì $m$ không liên tục trên các trục.
2. Không, vì $m$ có một bước nhảy trên đường chéo. Nó là một nhân tử: theo quy tắc 4 chuẩn của nó không quá $N_p$, là chuẩn của $\operatorname{sgn}$ trên đường thẳng.
3. Với $(1, 0)$ ta có $\lambda = 1$. Với $(0, 4)$ ta cần $(4\lambda^2)^2 = 1$, nên $\lambda = \frac12$.
:::

::: answer chk:hml-transference
1. Hàm $m$ này bằng $0$ hầu khắp nơi, nên $T_m = 0$, còn $\tilde T_m P = P$. Hàm $m$ không liên tục tại các số nguyên.
2. Không. Cho $p < 2$, và giả sử các chuẩn không quá $C$. Lấy trung bình của $\lVert \sum_k \varepsilon_k c_k e_k \rVert_p^p$ trên mọi cách chọn dấu. Theo @thm:hlp-khinchin tại mỗi $x$ ta được $A_p \lVert P \rVert_2 \le C \lVert P \rVert_p$ với mọi đa thức $P$, và điều này sai. Với $p > 2$ dùng tính đối ngẫu.
3. Đặt $m(\xi) = 2\xi$ với $|\xi| \le \frac12$ và $m(\xi) = \operatorname{sgn} \xi$ ở mọi chỗ khác. Khi đó $V(m) = 2$ và $m(-\infty) + m(\infty) = 0$. Theo @eq:hml-bounded-variation cận là $N_p$.
:::

::: answer chk:hml-computing
1. Với các $p$ khác hàm $|P|^p$ nói chung không phải là một đa thức lượng giác, và trung bình của nó trên lưới không phải là tích phân của nó. Điều kiện $pD < M$ nói rằng không tần số nào của $|P|^p$ ngoài $0$ chia hết cho $M$.
2. Không kể các thừa số, các bước áp dụng $T^* T$. Thương tiến tới số $|m(k)|$ lớn nhất trong các $k$ mà $c_k \ne 0$ ở hàm ban đầu. Nó nhỏ hơn $\sup |m(k)|$ nếu hàm ban đầu có hệ số $0$ tại mọi $k$ mà ở đó $|m(k)|$ lớn nhất.
3. Mỗi bước có bốn phép biến đổi trên $M^n$ điểm. Số phép toán không quá $C_n M^n \log M$.
:::

## Bài tập

::: solution exr:hml-symbols
Ký hiệu thứ nhất, thứ hai và cuối cùng thỏa mãn điều kiện. Ký hiệu thứ nhất thuần nhất bậc $0$, và ký hiệu thứ hai có cấp $-2$ (theo nghĩa của @sec:hml-derivatives). Hàm $\cos(\log|\xi|) = \frac12 (|\xi|^i + |\xi|^{-i})$ thuộc trường hợp của @ex:hml-mikhlin. Hàm $\sin \xi_1$ có các đạo hàm không giảm, và $\operatorname{sgn} \xi_1$ không liên tục. Nhưng cả năm đều là nhân tử: $\sin \xi_1$ cho một tổ hợp của hai phép tịnh tiến, và $\operatorname{sgn} \xi_1$ có một cận là chuẩn $N_p$ trên đường thẳng.
:::

::: solution exr:hml-translation
Mọi chuẩn là $1$. Các ký hiệu là các biến đổi của những độ đo $\delta_{-a}$, $\frac12 (\delta_{-a} + \delta_a)$ và $\frac{1}{2i} (\delta_{-a} - \delta_a)$. Mỗi độ đo có biến phân toàn phần $1$, nên theo @prop:hml-one các chuẩn không quá $1$. Mỗi ký hiệu có $\sup |m| = 1$, nên theo quy tắc 3 các chuẩn ít nhất là $1$.
:::

::: solution exr:hml-fejer
Với $S_N$ lấy hàm chỉ thị của $(-N - \frac12, N + \frac12)$, và nó cho cận $N_p$ với $1 < p < \infty$ (@ex:hml-partial-sums). Với $\sigma_N$ hệ số $\hat f(k)$ xuất hiện trong $S_j$ khi $|k| \le j \le N - 1$. Vậy thừa số của nó là $1 - \frac{|k|}{N}$ với $|k| < N$ và $0$ trong các trường hợp khác, và $m(\xi) = \max \big( 0, 1 - \frac{|\xi|}{N} \big)$ liên tục. Hàm này là biến đổi của $\frac{\sin^2 \pi N x}{N \pi^2 x^2} \ge 0$. Theo @ex:hml-positive chuẩn của nó là $m(0) = 1$ với mọi $p$. Vậy $\lVert \sigma_N f \rVert_p \le \lVert f \rVert_p$ với $1 \le p \le \infty$ và các đa thức lượng giác $f$, với hằng số $1$, kể cả với $p = 1$ và $p = \infty$.
:::

::: solution exr:hml-resolvent
Ký hiệu của $I - \Delta$ là $1 + 4\pi^2 |\xi|^2$. Vậy ký hiệu cần tìm là $m(\xi) = - \frac{4\pi^2 \xi_1 \xi_2}{1 + 4\pi^2 |\xi|^2}$. Ta có $|\xi_1 \xi_2| \le \frac12 |\xi|^2$, với dấu bằng khi $\xi_1 = \xi_2$ và mọi tọa độ khác bằng $0$. Vậy $\sup |m| = \frac12$, và đây là chuẩn với $p = 2$. Sau một phép co giãn $m$ là $-\xi_1 \xi_2 \langle \xi \rangle^{-2}$, có cấp $0$, nên nó là một nhân tử với $1 < p < \infty$. Với $p = 1$ và $p = \infty$ thì không. Theo quy tắc 4 và quy tắc 5 giới hạn $-\xi_1 \xi_2 |\xi|^{-2}$ của $m(t\xi)$ khi $t \to \infty$ cũng sẽ thuộc $\mathcal{M}_1$, nhưng không có hàm liên tục nào bằng nó hầu khắp nơi.
:::

::: solution exr:hml-rules
*Quy tắc 1.* Cho $f \in L^2 \cap L^p$. Khi đó $T_{m_2} f \in L^2 \cap L^p$, biến đổi của $T_{m_1} T_{m_2} f$ là $m_1 m_2 \hat f$, và $\lVert T_{m_1} T_{m_2} f \rVert_p \le \lVert m_1 \rVert_{\mathcal{M}_p} \lVert m_2 \rVert_{\mathcal{M}_p} \lVert f \rVert_p$. Bất đẳng thức tam giác là rõ ràng. Để chứng minh tính đầy đủ, cho $(m_k)$ là một dãy Cauchy trong $\mathcal{M}_p$. Theo quy tắc 3 nó là một dãy Cauchy trong $L^\infty$, nên nó có một giới hạn $m$ ở đó. Với $\varepsilon > 0$ và $k$ lớn ta có $\lVert m_l - m_k \rVert_{\mathcal{M}_p} \le \varepsilon$ với mọi $l \ge k$. Theo quy tắc 5 khi $l \to \infty$ ta được $\lVert m - m_k \rVert_{\mathcal{M}_p} \le \varepsilon$.

*Quy tắc 2.* Cho $g \in L^2 \cap L^{p'}$, và cho $h$ là một hàm đơn giản bằng $0$ ở ngoài một tập có độ đo hữu hạn. Theo định lý Plancherel
$$ \int T_{\overline m} g \; \overline h \, dx = \int \overline m \, \hat g \, \overline{\hat h} \, d\xi = \int g \, \overline{T_m h} \, dx . $$
Vậy giá trị tuyệt đối của nó không quá $\lVert g \rVert_{p'} \lVert m \rVert_{\mathcal{M}_p} \lVert h \rVert_p$. Theo @lem:hip-converse $\lVert T_{\overline m} g \rVert_{p'} \le \lVert m \rVert_{\mathcal{M}_p} \lVert g \rVert_{p'}$. Theo phần 1 của @chk:hml-rules $m$ và $\overline m$ có cùng chuẩn. Đổi chỗ $p$ và $p'$ để có bất đẳng thức kia.

*Quy tắc 4.* Đặt $Vf(x) = f(L^T x)$. Biến đổi của $Vf$ là $|\det L|^{-1} \hat f(L^{-1} \xi)$. Vậy $V^{-1} T_m V$ nhân $\hat f(\xi)$ với $m(L\xi)$. Thừa số $|\det L|^{-1/p}$ giữa các chuẩn của $f$ và $Vf$ triệt tiêu. Tương tự $M_{-b} T_m M_b$ có ký hiệu $m(\xi + b)$, và $M_b$ không thay đổi chuẩn nào. Thừa số $e^{2\pi i a \cdot \xi}$ thêm một phép tịnh tiến. Bây giờ cho $m(\xi) = m_1(\xi_1)$ và $f \in \mathcal{S}(\mathbb{R}^n)$. Phép biến đổi Fourier chỉ theo biến $x_1$ cho thấy $T_m f(\cdot, x') = T_{m_1} f(\cdot, x')$ với mỗi $x' \in \mathbb{R}^{n-1}$. Với $p < \infty$ ta lấy tích phân của $\int |T_{m_1} f(x_1, x')|^p dx_1 \le \lVert m_1 \rVert_{\mathcal{M}_p}^p \int |f(x_1, x')|^p dx_1$ theo $x'$. Với $p = \infty$ ta lấy cận trên đúng.

*Quy tắc 5.* Theo quy tắc 3 $|m_k| \le C$ hầu khắp nơi. Cho $f \in L^2 \cap L^p$. Theo sự hội tụ bị trội $m_k \hat f \to m \hat f$ trong $L^2$, nên $T_{m_k} f \to T_m f$ trong $L^2$, và hầu khắp nơi với một dãy con. Bổ đề Fatou cho $\lVert T_m f \rVert_p \le C \lVert f \rVert_p$ với $p < \infty$. Với $p = \infty$ cận đúng tại hầu hết mọi điểm.
:::

::: solution exr:hml-between
Theo quy tắc 2 cận $\lVert T_m f \rVert_r \le K \lVert f \rVert_r$ với $K = \lVert m \rVert_{\mathcal{M}_p}$ đúng với $r = p$ và $r = p'$ trên $L^2 \cap L^r$. Vậy nó đúng với các hàm đơn giản bằng $0$ ở ngoài một tập có độ đo hữu hạn. Theo @rem:hip-extension điều này là đủ cho @thm:hip-riesz-thorin, kể cả khi $p$ hoặc $p'$ là $\infty$. Các cận chuyển sang $L^2 \cap L^q$, vì các hàm đơn giản xấp xỉ theo cả hai chuẩn.

Điểm $\frac12$ nằm chính giữa $\frac1p$ và $\frac{1}{p'}$. Vậy định lý cho $\lVert m \rVert_\infty = \lVert m \rVert_{\mathcal{M}_2} \le K$. Với $q = 2$ và $q = p$ hai vế của khẳng định bằng nhau. Với $q$ nằm hẳn giữa $p$ và $2$ ta có $\frac1q = \frac{1 - \theta}{2} + \frac\theta p$ với $\theta$ đã cho. Áp dụng cùng định lý đó cho $L^2$ và $L^p$ ta được khẳng định. Vế phải của nó không quá $K$, và $\lVert m \rVert_\infty \le \lVert m \rVert_{\mathcal{M}_q}$ là bước thứ nhất với $q$ thay cho $p$. Đây là quy tắc 3.
:::

::: solution exr:hml-one
*Một độ đo cho một nhân tử.* Cho $m = \hat\mu$. Với $f \in L^1 \cap L^2$ hàm $f * \mu(x) = \int f(x - y) \, d\mu(y)$ có biến đổi $\hat f \hat\mu$ theo định lý Fubini, nên $T_m f = f * \mu$, và $\lVert f * \mu \rVert_1 \le |\mu|(\mathbb{R}^n) \lVert f \rVert_1$.

*Một nhân tử cho một độ đo.* Đặt $K = \lVert m \rVert_{\mathcal{M}_1}$ và $G_\varepsilon = T_m \varphi_\varepsilon$, nên $\lVert G_\varepsilon \rVert_1 \le K$ và $\hat G_\varepsilon = m e^{-\pi \varepsilon^2 |\xi|^2}$. Các phiếm hàm $h \mapsto \int G_\varepsilon h \, dx$ trên $C_0(\mathbb{R}^n)$ có chuẩn không quá $K$. Không gian này khả li, nên theo @prop:wtop-sequential có các $\varepsilon_k \to 0$ sao cho các phiếm hàm này hội tụ tại mỗi $h$ tới một phiếm hàm $\Lambda$ có chuẩn không quá $K$. Theo @thm:rmk-dual cho phần thực và phần ảo, có một độ đo phức $\mu$ với $\Lambda(h) = \int h \, d\mu$. Các hàm liên tục có giá compact trù mật trong $L^1(|\mu|)$, nên $|\mu|(\mathbb{R}^n) = \lVert \Lambda \rVert \le K$.

Cho $h \in \mathcal{S}$. Theo @thm:ftr-multiplication và sự hội tụ bị trội
$$ \int G_{\varepsilon_k} \hat h \, dx = \int m \, e^{-\pi \varepsilon_k^2 |\xi|^2} h \, d\xi \to \int m h \, d\xi , \qquad \int G_{\varepsilon_k} \hat h \, dx \to \int \hat h \, d\mu = \int \hat\mu \, h \, d\xi . $$
Vậy $m = \hat\mu$ hầu khắp nơi. Theo phần thứ nhất $K \le |\mu|(\mathbb{R}^n)$, nên hai số bằng nhau.
:::

::: solution exr:hml-mixed
Cho $m(\eta) = \frac{\eta_1 \eta_2}{\eta_1^2 + \eta_2^2}$ trên $\mathbb{R}^2$. Hàm này thuần nhất bậc $0$ và trơn ở ngoài $0$, nên $m \in \mathcal{M}_p(\mathbb{R}^2)$ theo @ex:hml-mikhlin. Như trong quy tắc 4, ký hiệu $m(\xi_1, \xi_2)$ trên $\mathbb{R}^n$ có chuẩn không quá $C_p = \lVert m \rVert_{\mathcal{M}_p(\mathbb{R}^2)}$, bằng cách lấy tích phân theo các biến khác. Hầu khắp nơi
$$ -4\pi^2 \xi_1 \xi_2 \, \hat u = m(\xi_1, \xi_2) \big( -4\pi^2 \xi_1^2 \hat u - 4\pi^2 \xi_2^2 \hat u \big) . $$
Vậy $\partial_1 \partial_2 u = T_m (\partial_1^2 u + \partial_2^2 u)$, và bất đẳng thức tam giác cho khẳng định.
:::

::: solution exr:hml-homogeneous
Khẳng định thứ nhất là phần 1 của @ex:hml-mikhlin. Nếu $m \in \mathcal{M}_1$, thì theo @prop:hml-one hàm $m$ hầu khắp nơi bằng một hàm $h$ liên tục trên $\mathbb{R}^n$. Cả hai liên tục ở ngoài $0$, nên chúng bằng nhau ở đó. Với $\xi \ne 0$ ta có $m(\xi) = m(t\xi) \to h(0)$ khi $t \to 0$. Vậy $m$ là hằng.
:::

::: solution exr:hml-chirp
Giả sử có một hằng số $C$ như vậy. Khi đó $m \in \mathcal{M}_p$, vì chỉ cần thử các hàm Schwartz. Theo quy tắc 2 ta có thể giả sử $1 \le p < 2$. Có một ma trận khả nghịch $L$ và các số $\sigma_j \in \{1, -1, 0\}$ với $q(L\xi) = \sum_j \sigma_j \xi_j^2$. Vì $q \ne 0$, ta có thể lấy $\sigma_1 \ne 0$. Theo quy tắc 4 và phần 1 của @chk:hml-rules ta có thể giả sử $q$ có dạng này với $\sigma_1 = 1$.

Cho $f(x) = e^{-\pi a x_1^2} \prod_{j \ge 2} e^{-\pi x_j^2}$. Ký hiệu là một tích các hàm của một tọa độ, nên $T_m f$ cũng là một tích. Với $j \ge 2$ các thừa số không phụ thuộc vào $a$, và khác $0$. Theo @eq:hml-chirp
$$ \frac{\lVert T_m f \rVert_p}{\lVert f \rVert_p} = c_0 \Big( 1 + \frac{a^2}{\pi^2} \Big)^{\frac12 (\frac1p - \frac12)} $$
với $c_0 > 0$ không phụ thuộc vào $a$. Khi $a \to \infty$ vế này tiến tới vô cực, và đó là một mâu thuẫn.
:::

::: solution exr:hml-imaginary
1. Ta chứng minh bằng quy nạp rằng $\partial^\beta |\xi|^{is} = |\xi|^{is - 2|\beta|} P_\beta(s, \xi)$ như trong @ex:hml-mikhlin. Với $\beta = 0$ đặt $P_0 = 1$. Với $j = |\beta|$, lấy thêm một đạo hàm cho
$$ \partial_l \big( |\xi|^{is - 2j} P_\beta \big) = |\xi|^{is - 2(j + 1)} \big( (is - 2j) \, \xi_l P_\beta + |\xi|^2 \partial_l P_\beta \big) . $$
Biểu thức trong ngoặc thuần nhất bậc $j + 1$ theo $\xi$, và các hệ số của nó có bậc không quá $j + 1$ theo $s$. Do đó $|P_\beta| \le C (1 + |s|)^{|\beta|} |\xi|^{|\beta|}$, và @eq:hml-mikhlin đúng với $A = C(1 + |s|)^k$. Từ @thm:hml-mikhlin ta được @eq:hml-imaginary.
2. Theo quy tắc 2 cho $1 < p < 2$; với $p = 2$ chuẩn là $1$. Với $1 < r < p$, dùng @exr:hml-between với $\lVert m \rVert_\infty = 1$ ta được cận $\big( C_r (1 + |s|)^k \big)^\theta$ với $\theta = \big( \frac1p - \frac12 \big) \big( \frac1r - \frac12 \big)^{-1}$. Khi $r \to 1$ ta có $\theta \to 2 \big( \frac1p - \frac12 \big)$. Chọn $r$ với $k\theta \le 2k \big( \frac1p - \frac12 \big) + \varepsilon$.
:::

::: solution exr:hml-l1
Giả sử có một $C$ như vậy, và đặt $m(\xi) = \xi_1^2 / |\xi|^2$. Ta chứng minh rằng $m \in \mathcal{M}_1$.

Cho $\varphi \in \mathcal{S}$, và trước hết giả sử $\hat\varphi = 0$ ở gần $0$. Khi đó $-\hat\varphi / (4\pi^2 |\xi|^2)$ là biến đổi của một hàm $u \in \mathcal{S}$ nào đó. Ta có $\Delta u = \varphi$ và $\partial_1^2 u = T_m \varphi$, nên $\lVert T_m \varphi \rVert_1 \le C \lVert \varphi \rVert_1$. Với $\varphi \in \mathcal{S}$ tùy ý cho $\hat\chi$ trơn, có giá compact và bằng $1$ ở gần $0$. Cho $\varphi_\delta$ có biến đổi $(1 - \hat\chi(\xi / \delta)) \hat\varphi(\xi)$. Khi đó $\varphi_\delta = \varphi - \varphi * \chi_\delta$ với $\chi_\delta(x) = \delta^n \chi(\delta x)$. Vậy $\lVert \varphi_\delta \rVert_1 \le (1 + \lVert \chi \rVert_1) \lVert \varphi \rVert_1$. Khi $\delta \to 0$ ta có $T_m \varphi_\delta \to T_m \varphi$ trong $L^2$, và hầu khắp nơi với một dãy con. Theo bổ đề Fatou $\lVert T_m \varphi \rVert_1 \le C (1 + \lVert \chi \rVert_1) \lVert \varphi \rVert_1$.

Vậy $m \in \mathcal{M}_1$. Vì $m$ thuần nhất bậc $0$ và không phải là hằng, điều này mâu thuẫn với @exr:hml-homogeneous.
:::

::: solution exr:hml-heat
Trước hết cho $\kappa = 1$, và gọi $\xi \in \mathbb{R}^n$ và $\tau$ là các tần số của $x$ và $t$. Với $f = \partial_t u - \Delta u$ các toán tử $f \mapsto \partial_t u$ và $f \mapsto \partial_i \partial_j u$ có các ký hiệu
$$ \frac{2\pi i \tau}{2\pi i \tau + 4\pi^2 |\xi|^2} , \qquad \frac{-4\pi^2 \xi_i \xi_j}{2\pi i \tau + 4\pi^2 |\xi|^2} . $$
Gọi $m$ là một trong hai ký hiệu đó. Mẫu số chỉ bằng $0$ tại $0$, nên $m$ trơn ở ngoài $0$, và $m(\lambda \xi, \lambda^2 \tau) = m(\xi, \tau)$ với $\lambda > 0$. Với $\beta \in \{0, 1\}^{n+1}$ và $\eta = (\xi, \tau)$ hàm $\eta^\beta \partial^\beta m(\eta)$ có cùng tính bất biến: mỗi đạo hàm theo $\xi_l$ cho một thừa số $\lambda^{-1}$ mà $\xi_l$ triệt tiêu, và với $\tau$ cũng tương tự. Vậy các giá trị của nó là các giá trị trên tập compact $|\xi|^4 + \tau^2 = 1$, ở đó nó liên tục. Điều kiện cuối của @thm:hml-product đúng, và cả hai toán tử bị chặn.

Với $\kappa$ tùy ý đặt $v(x, t) = u(\sqrt\kappa \, x, t)$. Khi đó $\Delta v = \kappa (\Delta u)(\sqrt\kappa \, x, t)$, và với $\partial_i \partial_j$ cũng tương tự. Phép đổi biến nhân mọi chuẩn với cùng một thừa số. Vậy khẳng định cho $v$ và $\kappa = 1$ là khẳng định cho $u$ và $\kappa$.
:::

::: solution exr:hml-boxes
1. Chứng minh của @cor:hml-square-sums dùng được, với hình hộp $|\xi_i| < N_i + \frac12$. Với một đa thức lượng giác $P$ ta có $S_N P = P$ khi $\min_i N_i$ lớn.
2. Cho $P$ có $l$ cạnh. Với $R > 0$ tập $RP$ là giao của $l$ nửa mặt phẳng. Với $R' > R$ gần $R$ các tập $R'P$ và $RP$ chứa cùng các điểm của $\mathbb{Z}^2$, và không điểm nào trong số đó nằm trên biên của $R'P$. Vậy tổng trên $k \in RP$ ứng với hàm chỉ thị của $R'P$. Hàm này liên tục tại các điểm nguyên, và chuẩn của nó trên $L^p$ không quá $\big( \frac12 (1 + N_p) \big)^l$. Mỗi $k \in \mathbb{Z}^2$ thuộc $RP$ khi $R$ lớn, vì $0$ là một điểm trong. Một lần nữa, tính trù mật của các đa thức lượng giác cho khẳng định.
:::

::: solution exr:hml-sharp
1. Theo quy tắc 2 cho $1 \le p \le 2$. Gọi $K_t$ là biến đổi ngược của $m_t$. Biến đổi ngược của $e^{it|\xi|^2}$ theo nghĩa phân bố là một hàm có môđun $(\pi / t)^{n/2}$, theo công thức cho hàm Gauss trong @ex:hml-chirp. Vậy $K_t$ là tích chập của hàm này với $\check\chi$, biến đổi ngược của $\chi$, và $\lVert K_t \rVert_\infty \le (\pi / t)^{n/2} \lVert \check\chi \rVert_1$. Hơn nữa $\lVert K_t \rVert_2 = \lVert \chi \rVert_2$. Từ $\int |K_t|^2 \le \lVert K_t \rVert_\infty^{2 - p} \int |K_t|^p$ ta được
$$ \lVert K_t \rVert_p \ge c \, t^{\frac n2 (2 - p) \frac1p} = c \, t^{n (\frac1p - \frac12)} . $$
Cho $f \in \mathcal{S}$ với $\hat f = 1$ trên giá của $\chi$. Khi đó $T_{m_t} f = K_t$, và $\lVert f \rVert_p$ không phụ thuộc vào $t$.
2. Trên giá của $\chi$ các đạo hàm cấp $|\beta|$ của $m_t$ không quá $C t^{|\beta|}$. Vậy @eq:hml-mikhlin với $|\beta| \le k$ đúng với $A = C t^k$. Giả thiết cho $c \, t^{n(\frac1p - \frac12)} \le C t^k$ với mọi $t \ge 1$, do đó $k \ge n \big( \frac1p - \frac12 \big)$ với mọi $p > 1$. Khi $p \to 1$ ta được $k \ge \frac n2$. Với $n$ lẻ số nguyên nhỏ nhất như vậy là $[\frac n2] + 1$, nên số này là tốt nhất có thể. Với $n$ chẵn nó là $\frac n2 = [\frac n2]$, và ví dụ này không quyết định được cấp đó có đủ hay không.
:::

::: solution exr:hml-subspace
1. Cho $f, g \in \mathcal{S}(\mathbb{R}^n)$, và với $\varepsilon > 0$ đặt $F(x, y) = f(x) e^{-\pi \varepsilon |y|^2 / p}$ và $G(x, y) = g(x) e^{-\pi \varepsilon |y|^2 / p'}$. Như trong @eq:hml-transfer-integral, với $p p' = p + p'$,
$$ \varepsilon^{\frac l2} \int T_m F \; \overline G \, dx \, dy = \int_{\mathbb{R}^n} \hat f(\xi) \, \overline{\hat g(\xi)} \, \Big( \frac{p + p'}{\varepsilon} \Big)^{\frac l2} \int_{\mathbb{R}^l} m(\xi, \eta) \, e^{-\pi (p + p') |\eta|^2 / \varepsilon} \, d\eta \, d\xi . $$
Với hầu hết mọi $\xi$ trung bình ở trong tiến tới $m(\xi, 0)$, và nó bị chặn bởi $\sup |m|$. Vậy vế phải tiến tới $\int m_0 \hat f \, \overline{\hat g} \, d\xi = \int T_{m_0} f \; \overline g \, dx$. Theo bất đẳng thức Hölder vế trái không quá $\lVert m \rVert_{\mathcal{M}_p} \lVert f \rVert_p \lVert g \rVert_{p'}$, vì $\varepsilon^{l/2} \int e^{-\pi \varepsilon |y|^2} dy = 1$. Các hàm $g$ trù mật trong $L^{p'}$, và điều này cho khẳng định.
2. Hình cầu đơn vị của $\mathbb{R}^n = \mathbb{R}^2 \times \mathbb{R}^{n-2}$ có hàm chỉ thị liên tục ở ngoài mặt cầu. Vậy hàm này liên tục tại $(\xi, 0)$ với mọi $\xi \in \mathbb{R}^2$ có $|\xi| \ne 1$, và ở đó $m_0$ là hàm chỉ thị của hình tròn đơn vị. Theo phần 1 hàm chỉ thị của hình cầu cũng không thuộc $\mathcal{M}_p(\mathbb{R}^n)$.
:::

::: solution exr:hml-compute
Hàm `Room` của gói chương trình chọn $M$ là lũy thừa nhỏ nhất của $2$ lớn hơn $2pN$, và chọn $D$ là số nguyên lớn nhất với $pD < M$. Hai hàm `Lower` và `Torus` cho các kết quả sau.

| $N$ | hình vuông, $p = 4$ | $p = 6$ | $p = 8$ | hình tròn, $p = 4$ | $p = 6$ | $p = 8$ |
| --- | --- | --- | --- | --- | --- | --- |
| $2$ | $1.2009$ | $1.3795$ | $1.4714$ | $1.1971$ | $1.3745$ | $1.5111$ |
| $4$ | $1.3062$ | $1.5374$ | $1.8317$ | $1.3336$ | $1.6396$ | $1.9092$ |
| $8$ | $1.3889$ | $1.7306$ | $2.1060$ | $1.4790$ | $1.9568$ | $2.4091$ |

Với hình vuông $N_p^2$ là một cận trên cho mọi $N$. Nó là $5.83$ với $p = 4$ và $\cot^2 \frac{\pi}{16} = 25.27$ với $p = 8$. Theo quy tắc 3 số thứ hai cũng là một cận với $p = 6$. Mọi kết quả với hình tròn là cận dưới của chuẩn ứng với hình tròn đơn vị trong $\mathcal{M}_p(\mathbb{R}^2)$, theo @prop:hml-lower-bound và quy tắc 4, không kể sai số làm tròn. Vậy số lớn nhất trong mỗi cột là tốt nhất. Theo Mục 12.7 chuẩn thật là vô hạn với mọi $p$ này.
:::

::: solution exr:hml-lean
Bổ đề `fourierMultiplierCLM_apply` viết toán tử thành phép biến đổi, phép nhân với ký hiệu, và phép biến đổi ngược. Giữa hai phép nhân một phép biến đổi và phép ngược của nó triệt tiêu, và `smulLeftCLM_smulLeftCLM_apply` gộp hai phép nhân lại. Bổ đề này cần tính tăng ôn hòa.

```lean
import Mathlib.Analysis.Distribution.FourierMultiplier

open SchwartzMap FourierTransform

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]
  [MeasurableSpace E] [BorelSpace E] {g h : E → ℂ}

/-- The operator of `g` after the operator of `h` has the symbol `g * h`. -/
theorem multiplier_comp (hg : g.HasTemperateGrowth) (hh : h.HasTemperateGrowth) (f : 𝓢(E, ℂ)) :
    fourierMultiplierCLM ℂ g (fourierMultiplierCLM ℂ h f) = fourierMultiplierCLM ℂ (g * h) f := by
  simp only [fourierMultiplierCLM_apply, FourierTransform.fourier_fourierInv_eq]
  rw [smulLeftCLM_smulLeftCLM_apply hg hh]

/-- So two operators of this kind commute. -/
theorem multiplier_comm (hg : g.HasTemperateGrowth) (hh : h.HasTemperateGrowth) (f : 𝓢(E, ℂ)) :
    fourierMultiplierCLM ℂ g (fourierMultiplierCLM ℂ h f) =
      fourierMultiplierCLM ℂ h (fourierMultiplierCLM ℂ g f) := by
  rw [multiplier_comp hg hh, multiplier_comp hh hg, mul_comm]
```
:::
