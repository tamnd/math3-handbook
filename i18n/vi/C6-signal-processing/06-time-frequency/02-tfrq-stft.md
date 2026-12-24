---
title: "Biến đổi Fourier thời gian ngắn"
source: content/C6-signal-processing/06-time-frequency/02-tfrq-stft.md
source_hash: "3f13594e"
translator: agent
reviewed_by: ""
---

N8 đã định nghĩa [[short-time-fourier-transform|biến đổi Fourier thời gian ngắn]] của $f$ với cửa sổ $g$, cả hai trong $L^2(\mathbb{R})$:
$$ V_g f(x, \xi) = \int_{\mathbb{R}} f(t) \, \overline{g(t - x)} \, e^{-2\pi i t \xi} \, dt = \langle g_{x, \xi}, f \rangle , \qquad g_{x, \xi}(t) = e^{2\pi i t \xi} g(t - x) . $$ {#eq:tfrq-stft}
Nguyên tử $g_{x, \xi}$ là cửa sổ được dời đến thời điểm $x$ và tần số $\xi$.

::: definition def:tfrq-spectrogram (Phổ đồ)
Cho $f, g \in L^2(\mathbb{R})$ với $\lVert g \rVert = 1$. **Phổ đồ** của $f$ với cửa sổ $g$ là hàm $|V_g f|^2$ trên $\mathbb{R}^2$.
:::

::: lean def:tfrq-spectrogram
:::

N8 làm việc với một cửa sổ Gauss, và chỉ chứng minh phép nghịch đảo cho các hàm Schwartz (@prop:uncp-stft-inversion). Thật ra mọi cửa sổ trong $L^2(\mathbb{R})$ đều dùng được, và ta còn có thể dựng lại tín hiệu bằng một cửa sổ thứ hai.

::: theorem thm:tfrq-orthogonality (Năng lượng và phép nghịch đảo với hai cửa sổ) {lean="none: Mathlib has the Plancherel theorem on L^2, but not the short-time Fourier transform as a map into L^2 of the plane with Fubini for the double integral, which the relations need"}
Cho $f, u, g, h \in L^2(\mathbb{R})$.

1. $V_g f$ và $V_h u$ nằm trong $L^2(\mathbb{R}^2)$, và
$$ \iint \overline{V_h u} \; V_g f \, dx \, d\xi = \langle u, f \rangle \, \langle g, h \rangle . $$ {#eq:tfrq-orthogonality}
2. Nếu $\lVert g \rVert = 1$ thì $f \mapsto V_g f$ là một phép đẳng cự từ $L^2(\mathbb{R})$ vào $L^2(\mathbb{R}^2)$.
3. Cho $\langle g, h \rangle \ne 0$ và $K_R = [-R, R]^2$. Các tích phân
$$ f_R = \frac{1}{\langle g, h \rangle} \iint_{K_R} V_g f(x, \xi) \, h_{x, \xi} \, dx \, d\xi $$ {#eq:tfrq-inversion}
hội tụ về $f$ trong $L^2(\mathbb{R})$ khi $R \to \infty$.
:::

::: proof
Với $x$ cố định, $\xi \mapsto V_g f(x, \xi)$ là biến đổi của $k_x(t) = f(t) \overline{g(t - x)}$, và $V_h u(x, \cdot)$ là biến đổi của $l_x(t) = u(t) \overline{h(t - x)}$. Theo định lý Tonelli (@thm:fub-tonelli), $\iint |k_x(t)|^2 \, dt \, dx = \lVert f \rVert^2 \lVert g \rVert^2$. Vậy $k_x \in L^1 \cap L^2$ với hầu hết mọi $x$, và điều này cũng đúng với $l_x$. Định lý Plancherel (@thm:plch-plancherel) theo $\xi$ cho $\int |V_g f(x, \xi)|^2 \, d\xi = \int |k_x(t)|^2 \, dt$, nên $V_g f \in L^2(\mathbb{R}^2)$. Nó cũng cho
$$ \iint \overline{V_h u} \; V_g f \, d\xi \, dx = \int_{\mathbb{R}} \int_{\mathbb{R}} \overline{u(t)} f(t) \, h(t - x) \overline{g(t - x)} \, dt \, dx . $$
Hàm dưới dấu tích phân cuối khả tích trên mặt phẳng. Theo định lý Fubini (@thm:fub-fubini) ta có thể lấy tích phân theo $x$ trước. Kết quả là $\langle g, h \rangle \int \overline{u} f \, dt$. Đó là phần 1. Phần 2 là trường hợp $u = f$, $h = g$.

Trong phần 3, tích phân là một vectơ được xác định bởi các tích trong của nó: $\langle u, f_R \rangle = \frac{1}{\langle g, h \rangle} \iint_{K_R} V_g f \, \langle u, h_{x, \xi} \rangle \, dx \, d\xi$ với $u \in L^2(\mathbb{R})$. Theo bất đẳng thức Cauchy-Schwarz và phần 1, vế phải bị chặn bởi một bội của $\lVert u \rVert$, nên $f_R$ tồn tại theo @thm:hilb-riesz-frechet. Vì $\langle u, h_{x, \xi} \rangle = \overline{V_h u(x, \xi)}$, theo @eq:tfrq-orthogonality ta có
$$ |\langle u, f - f_R \rangle| = \frac{1}{|\langle g, h \rangle|} \, \Big| \iint_{\mathbb{R}^2 \setminus K_R} \overline{V_h u} \, V_g f \Big| \le \frac{\lVert u \rVert \lVert h \rVert}{|\langle g, h \rangle|} \Big( \iint_{\mathbb{R}^2 \setminus K_R} |V_g f|^2 \Big)^{1/2} . $$
Với $u = f - f_R$, bất đẳng thức này chặn $\lVert f - f_R \rVert$ bởi một hằng số nhân với căn cuối cùng, và căn này dần tới $0$.
:::

Vậy phổ đồ trải năng lượng $\lVert f \rVert^2$ ra trên mặt phẳng thời gian và tần số.

## Hộp của một cửa sổ

::: proposition prop:tfrq-box (Một giá trị thấy được gì) {lean="none: the time and frequency spread of one value needs the short-time Fourier transform of the Fourier transform and the spreads Delta of g and its transform, which Mathlib does not have"}
Cho $f, g \in L^2(\mathbb{R})$ với $\lVert g \rVert = 1$, với $\Delta(g)$ và $\Delta(\hat g)$ hữu hạn, và với $\mu(g) = \mu(\hat g) = 0$.

1. $V_g f(x, \xi) = e^{-2\pi i x \xi} \, V_{\hat g} \hat f(\xi, -x)$.
2. Nguyên tử $g_{x, \xi}$ có trung bình $x$ và độ phân tán $\Delta(g)$. Biến đổi của nó có trung bình $\xi$ và độ phân tán $\Delta(\hat g)$. Hộp có tâm và các nửa cạnh này có diện tích $4 \Delta(g) \Delta(\hat g) \ge \frac1\pi$, và dấu bằng chỉ xảy ra với các hàm Gauss $c \, e^{-\pi a t^2}$, $a > 0$.
3. Cho $r > 0$. Nếu $f(t) = 0$ với $|t - x| < r$ thì $|V_g f(x, \xi)| \le \frac{\Delta(g)}{r} \lVert f \rVert$. Nếu $\hat f(\eta) = 0$ với $|\eta - \xi| < r$ thì $|V_g f(x, \xi)| \le \frac{\Delta(\hat g)}{r} \lVert f \rVert$.
:::

::: proof
Theo @prop:ftr-rules, mở rộng ra $L^2(\mathbb{R})$ nhờ tính liên tục, biến đổi của $g_{x, \xi}$ là $\eta \mapsto e^{-2\pi i x (\eta - \xi)} \hat g(\eta - \xi)$. Vậy định lý Plancherel cho
$$ V_g f(x, \xi) = \int_{\mathbb{R}} \hat f(\eta) \, \overline{\hat g(\eta - \xi)} \, e^{2\pi i x (\eta - \xi)} \, d\eta , $$
và đây là phần 1. Các trung bình và độ phân tán trong phần 2 được suy ra từ đó, vì $|g_{x, \xi}(t)| = |g(t - x)|$ và $|\hat g_{x, \xi}(\eta)| = |\hat g(\eta - \xi)|$. Cận của diện tích là @eq:uncp-heisenberg-spread, và @prop:uncp-equality cho trường hợp đẳng thức. Với phần 3, bất đẳng thức Cauchy-Schwarz cho
$$ |V_g f(x, \xi)|^2 \le \lVert f \rVert^2 \int_{|s| \ge r} |g(s)|^2 \, ds \le \lVert f \rVert^2 \int_{|s| \ge r} \frac{s^2}{r^2} |g(s)|^2 \, ds \le \lVert f \rVert^2 \, \frac{\Delta(g)^2}{r^2} . $$
Cận thứ hai được suy ra theo cùng cách từ phần 1.
:::

Vậy phổ đồ tại $(x, \xi)$ cho thấy $f$ qua một hộp quanh $(x, \xi)$. Ta có thể chọn hình dạng của hộp nhưng không thể làm cho diện tích của nó nhỏ hơn $\frac1\pi$.

Sẽ tiện hơn nếu ta cho cửa sổ Gauss bằng độ phân tán của nó. Với $\sigma > 0$ đặt
$$ g_\sigma(t) = (2\pi\sigma^2)^{-1/4} \, e^{-t^2/(4\sigma^2)} , \qquad \Delta(g_\sigma) = \sigma , \qquad \Delta(\hat g_\sigma) = \frac{1}{4\pi\sigma} . $$ {#eq:tfrq-gauss}
Ở đây $|g_\sigma|^2$ là mật độ chuẩn với kỳ vọng $0$ và độ lệch chuẩn $\sigma$, và $|\hat g_\sigma|^2$ là mật độ chuẩn với độ lệch chuẩn $\frac{1}{4\pi\sigma}$.

::: example ex:tfrq-tones-clicks (Hai âm thuần và hai tiếng tách)
Cho $f(t) = e^{2\pi i \nu_1 t} + e^{2\pi i \nu_2 t}$ với $\nu_1 < \nu_2$. Hàm này không nằm trong $L^2(\mathbb{R})$, nhưng tích phân @eq:tfrq-stft hội tụ, và
$$ |V_{g_\sigma} f(x, \xi)|^2 = \big| \hat g_\sigma(\xi - \nu_1) + e^{2\pi i x (\nu_2 - \nu_1)} \hat g_\sigma(\xi - \nu_2) \big|^2 . $$
Trung bình trên một chu kỳ của $x$ là $|\hat g_\sigma(\xi - \nu_1)|^2 + |\hat g_\sigma(\xi - \nu_2)|^2$, tổng của hai mật độ chuẩn có độ lệch chuẩn $s = \frac{1}{4\pi\sigma}$ và cách nhau một khoảng $d = \nu_2 - \nu_1$. Tại điểm giữa, đạo hàm cấp hai của tổng có dấu của $\frac{d^2}{4 s^2} - 1$. Vậy có một chỗ lõm giữa hai âm thuần khi $d > 2s$, tức là
$$ \sigma > \frac{1}{2\pi d} . $$ {#eq:tfrq-tones}
Một tiếng tách tại thời điểm $t_1$ là một xung ngắn đến mức cửa sổ không đổi trên nó. Hai tiếng tách có cùng độ lớn, cách nhau một khoảng $\tau$, sau khi lấy trung bình theo các tần số, cho một tổng của hai mật độ chuẩn có độ lệch chuẩn $\sigma$. Giữa chúng có một chỗ lõm khi $\sigma < \frac\tau2$.

Với $d = 20$ Hz ta cần $\sigma > 7.96$ ms, và với $\tau = 10$ ms ta cần $\sigma < 5$ ms. Không cửa sổ Gauss nào làm được cả hai. Tổng quát, một cửa sổ Gauss chỉ có thể tách cả hai cặp nếu $\tau d > \frac1\pi$. Đây là một dạng khác của cận Heisenberg cho diện tích của một hộp. @fig:tfrq-windows cho thấy phổ đồ với $\sigma = 24$ ms và với $\sigma = 2$ ms.
:::

::: figure fig:tfrq-windows {fig=c6-tfrq-windows width=0.95}
Tổng của hai âm thuần ở $100$ và $120$ Hz và hai tiếng tách tại $\pm 5$ ms, nhìn qua hai cửa sổ. Bên trái: với $\sigma = 24$ ms, các âm thuần là hai đường và các tiếng tách là một vệt nhòe, mờ đi rồi hiện lại với chu kỳ $100$ Hz. Bên phải: với $\sigma = 2$ ms, các tiếng tách là hai đường, và hai âm thuần hòa vào một dải có phách với chu kỳ $50$ ms. Hộp ở mỗi góc là hộp của cửa sổ.
:::

Ở bên phải, dải của các âm thuần mạnh lên rồi mờ đi. Cửa sổ ngắn cho thấy hai âm thuần gần nhau như một âm thuần có cường độ thay đổi.

::: check chk:tfrq-stft
1. Cho $\lVert f \rVert = 2$ và cho $g$ là một cửa sổ có chuẩn $1$. Tìm $\iint |V_g f|^2 \, dx \, d\xi$.
2. Hai cửa sổ $g$, $h$ nào có chuẩn $1$ không thể dùng cùng nhau trong @eq:tfrq-inversion?
3. Một cửa sổ Gauss có độ phân tán $5$ ms. Độ phân tán của biến đổi của nó là bao nhiêu héc?
:::
