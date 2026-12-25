---
title: "Tần số tại một thời điểm"
source: content/C6-signal-processing/06-time-frequency/08-tfrq-chirp.md
source_hash: "80ad51a5"
translator: agent
reviewed_by: ""
---

Tiếng huýt sáo đi lên có tần số $500 + 1000 t$ tại thời điểm $t$. Phổ đồ cho thấy điều này như một đường gờ. Ta có thể cho cụm từ "tần số tại thời điểm $t$" một ý nghĩa mà không cần cửa sổ không?

## Tín hiệu giải tích

Với một tín hiệu phức $A(t) e^{i\theta(t)}$ có $A > 0$, tốc độ của pha, $\frac{\theta'(t)}{2\pi}$, là một ứng viên tự nhiên. Một tín hiệu thực $f$ không có dạng $A \cos \theta$ duy nhất. Nhưng biến đổi của một tín hiệu thực thỏa mãn $\hat f(-\xi) = \overline{\hat f(\xi)}$, nên các tần số dương xác định nó. Ta chỉ giữ lại các tần số này.

::: definition def:tfrq-analytic-signal (Tín hiệu giải tích) {lean="none: Mathlib has no Hilbert transform on L^2 of the line, so the analytic signal has no definition there"}
**Tín hiệu giải tích** của một hàm thực $f \in L^2(\mathbb{R})$ là $f_+ = f + i H f$, trong đó $H$ là biến đổi Hilbert (@def:plch-hilbert).
:::

Biến đổi của $H f$ là $-i \operatorname{sgn}(\xi) \hat f(\xi)$, nên biến đổi của $f_+$ là $(1 + \operatorname{sgn} \xi) \hat f(\xi)$. Nó bằng $2 \hat f(\xi)$ với $\xi > 0$ và bằng $0$ với $\xi < 0$. Vì $H f$ là thực, $f = \operatorname{Re} f_+$, và $\lVert f_+ \rVert^2 = 2 \lVert f \rVert^2$. Theo cùng nghĩa đó, tín hiệu giải tích của âm thuần $\cos 2\pi\nu t$, $\nu > 0$, là $e^{2\pi i \nu t}$, và của $\sin 2\pi\nu t$ là $-i e^{2\pi i \nu t}$.

Nếu $f_+$ khả vi tại $t$ và $f_+(t) \ne 0$, ta viết $f_+ = A e^{i\theta}$ gần $t$, với $A > 0$. **Tần số tức thời** của $f$ tại $t$ là
$$ \nu_f(t) = \frac{\theta'(t)}{2\pi} = \frac{1}{2\pi} \operatorname{Im} \frac{f_+'(t)}{f_+(t)} . $$ {#eq:tfrq-instantaneous}

Với một âm thuần có đường bao biến đổi chậm, đây là tần số của âm thuần đó (@exr:tfrq-envelope). Với hai âm thuần, nó có thể gây hiểu lầm.

::: example ex:tfrq-two-tones (Hai âm thuần cùng lúc)
Cho $f(t) = \cos(2\pi \cdot 440 \, t) + r \cos(2\pi \cdot 450 \, t)$ với $0 < r < 1$. Khi đó $f_+ = e^{2\pi i \cdot 440 t} (1 + r e^{i\alpha})$ với $\alpha = 20\pi t$, và
$$ \nu_f(t) = 440 + 10 \, \frac{r^2 + r \cos\alpha}{1 + r^2 + 2r \cos\alpha} . $$
Với $r = \frac12$ giá trị này chạy giữa $440 + \frac{10}{3} = 443.3$ Hz, nơi hai âm thuần tăng cường nhau, và $440 - 10 = 430$ Hz, nơi chúng chống lại nhau. Vậy tần số tức thời ra khỏi khoảng từ $440$ đến $450$ Hz, dù $f$ không chứa tần số nào khác.
:::

Tần số tức thời mô tả một tín hiệu mà mỗi lúc chỉ có một tần số.

## Tín hiệu chirp

Một **tín hiệu chirp** là một tín hiệu có tần số thay đổi đều. Mô hình là $f(t) = e^{\pi i c t^2}$ với $c \in \mathbb{R}$, $c \neq 0$. Pha của nó là $\theta(t) = \pi c t^2$, nên tần số của nó tại $t$ là $\frac{\theta'(t)}{2\pi} = ct$. Số $c$ là tốc độ thay đổi tính bằng héc trên giây. Hàm $f$ này không nằm trong $L^2(\mathbb{R})$, nhưng tích phân @eq:tfrq-stft hội tụ với mỗi cửa sổ khả tích.

::: proposition prop:tfrq-chirp (Đường gờ của một tín hiệu chirp)
Cho $f(t) = e^{\pi i c t^2}$.

1. Với $g \in L^1(\mathbb{R})$, giá trị $|V_g f(x, \xi)|$ chỉ phụ thuộc vào $\xi - cx$.
2. Với cửa sổ Gauss $g_\sigma$ và $x$ cố định, hàm $\xi \mapsto |V_{g_\sigma} f(x, \xi)|^2$ là mật độ chuẩn với kỳ vọng $cx$ và phương sai
$$ \frac{1}{16\pi^2\sigma^2} + c^2 \sigma^2 . $$ {#eq:tfrq-ridge}
:::

::: lean prop:tfrq-chirp
:::

Vậy với một cửa sổ Gauss, giá trị lớn nhất tại mỗi thời điểm nằm trên đường thẳng $\xi = cx$ của tần số của tín hiệu chirp. Đây là lý do của phần 1. Với $t = x + s$ số mũ trở thành $\pi c t^2 - 2\pi t \xi = (\pi c x^2 - 2\pi x \xi) + \pi c s^2 - 2\pi s (\xi - cx)$, nên
$$ |V_g f(x, \xi)| = \Big| \int_{\mathbb{R}} e^{\pi i c s^2} \, \overline{g(s)} \, e^{-2\pi i s (\xi - cx)} \, ds \Big| . $$ {#eq:tfrq-chirp-stft}
@exr:tfrq-chirp yêu cầu chứng minh phần 2, với biến đổi của một hàm Gauss phức.

Phương sai có hai số hạng. Số hạng thứ nhất là bình phương của độ phân tán của cửa sổ theo tần số, và nó nhỏ đi khi cửa sổ dài ra. Số hạng thứ hai là bình phương của quãng $|c| \sigma$ mà tín hiệu chirp đi được trong khoảng thời gian bằng độ phân tán $\sigma$ của cửa sổ. Tích của chúng là $\frac{c^2}{16\pi^2}$, nên tổng nhỏ nhất khi hai số hạng bằng nhau:
$$ \sigma^2 = \frac{1}{4\pi |c|} , \qquad \text{và khi đó phương sai là } \frac{|c|}{2\pi} . $$ {#eq:tfrq-best-window}

::: example ex:tfrq-chirp (Cửa sổ tốt nhất cho tiếng huýt sáo)
Tiếng huýt sáo ở phần mở đầu có $c = 1000$ héc trên giây. Cửa sổ Gauss tốt nhất có $\sigma = \frac{1}{\sqrt{4000\pi}} = 8.92$ ms, và đường gờ có độ lệch chuẩn $\sqrt{\frac{1000}{2\pi}} = 12.6$ Hz. Một cửa sổ có $\sigma = 2.82$ ms hoặc $28.2$ ms, tức nhỏ hơn hoặc lớn hơn $\sqrt{10}$ lần, cho $28.4$ Hz.
:::

## Phân bố Wigner

Phổ đồ phụ thuộc vào cửa sổ. Chính tín hiệu có thể làm cửa sổ cho nó.

::: definition def:tfrq-wigner (Phân bố Wigner)
**Phân bố Wigner** của $f \in L^2(\mathbb{R})$ là
$$ W_f(x, \xi) = \int_{\mathbb{R}} f\big( x + \tfrac s2 \big) \, \overline{f\big( x - \tfrac s2 \big)} \, e^{-2\pi i s \xi} \, ds . $$ {#eq:tfrq-wigner}
:::

::: lean def:tfrq-wigner
:::

Theo bất đẳng thức Cauchy-Schwarz tích phân hội tụ, và $|W_f(x, \xi)| \le 2 \lVert f \rVert^2$. Phép thế $s \to -s$ cho số phức liên hợp, nên $W_f$ là thực. Với tín hiệu chirp, xét một cách hình thức, tích dưới dấu tích phân là $e^{2\pi i c x s}$, và $W_f$ là hàm delta trên đường thẳng $\xi = cx$. Kết quả này hoàn toàn sắc nét, mà không cần cửa sổ nào.

::: proposition prop:tfrq-wigner (Phân phối biên và số hạng chéo) {lean="none: the marginals of the Wigner distribution need Fourier inversion for Schwartz functions inside a double integral, which Mathlib does not give as a short proof"}
1. Với $f \in \mathcal{S}(\mathbb{R})$ và mọi $x, \xi \in \mathbb{R}$,
$$ \int_{\mathbb{R}} W_f(x, \eta) \, d\eta = |f(x)|^2 , \qquad \int_{\mathbb{R}} W_f(y, \xi) \, dy = |\hat f(\xi)|^2 . $$ {#eq:tfrq-marginals}
2. Cho $h(t) = 2^{1/4} e^{-\pi t^2}$, $d > 0$ và $f(t) = h(t - d) + h(t + d)$. Khi đó $W_h(x, \xi) = 2 e^{-2\pi (x^2 + \xi^2)}$ và
$$ W_f(x, \xi) = W_h(x - d, \xi) + W_h(x + d, \xi) + 2 \cos(4\pi d \xi) \, W_h(x, \xi) . $$ {#eq:tfrq-cross}
:::

::: proof
@exr:tfrq-marginals yêu cầu chứng minh phần 1. Trong phần 2, $h(x + \frac s2) h(x - \frac s2) = \sqrt2 \, e^{-2\pi x^2} e^{-\pi s^2/2}$, và biến đổi của $e^{-\pi s^2/2}$ là $\sqrt2 \, e^{-2\pi \xi^2}$. Từ đó ta có $W_h$. Tích trong @eq:tfrq-wigner ứng với $f$ có bốn số hạng. Hai số hạng bình phương cho $W_h(x \mp d, \xi)$. Trong số hạng $h(x + \frac s2 - d) \, h(x - \frac s2 + d)$ ta đặt $s = r + 2d$, và nó cho $e^{-4\pi i d \xi} \, W_h(x, \xi)$. Số hạng cuối là liên hợp của số hạng này, và hai số hạng cộng lại bằng $2 \cos(4\pi d \xi) W_h(x, \xi)$.
:::

Số hạng thứ ba trong @eq:tfrq-cross là một *số hạng chéo*. Nó đứng tại $x = 0$, ở chính giữa hai xung, nơi tín hiệu gần như bằng $0$. Nếu $d$ không nhỏ, nó cao gấp đôi các xung: gần gốc tọa độ $W_f \approx 4$, và tại các xung $W_f \approx 2$ (@fig:tfrq-wigner). Nó âm tại $\xi = \frac{1}{4d}$. Tích phân của nó theo $\xi$ tại $x = 0$ là $2\sqrt2 \, e^{-2\pi d^2}$, một số rất nhỏ, như phân phối biên thứ nhất đòi hỏi. Một tổng gồm nhiều phần có một số hạng chéo giữa mỗi cặp, và điều này làm cho hình khó đọc.

::: figure fig:tfrq-wigner {fig=c6-tfrq-wigner width=0.8}
Phân bố Wigner của hai xung tại $x = \pm \frac32$. Các miền tối là dương, và các miền gạch chéo có biên đứt nét là âm. Giữa hai xung là số hạng chéo, với các sóng có chu kỳ $\frac{1}{2d} = \frac13$ theo $\xi$.
:::

Một mật độ xác suất trên mặt phẳng không bao giờ âm. Khi nào $W_f$ là một mật độ như vậy? Định lý Hudson nói rằng với $f \neq 0$ trong $L^2(\mathbb{R})$, $W_f \ge 0$ khắp nơi đúng khi $f(t) = e^{-\alpha t^2 + \beta t + \gamma}$ với $\operatorname{Re} \alpha > 0$ [@hudson1974]. Đó là các hàm Gauss đã dời và tích của chúng với các tín hiệu chirp. Mọi tín hiệu khác đều có giá trị âm ở đâu đó.

Phổ đồ không bao giờ có giá trị âm, và nó là một phân bố Wigner đã bị làm nhòe:
$$ |V_g f(x, \xi)|^2 = \iint W_f(y, \eta) \, W_g(y - x, \eta - \xi) \, dy \, d\eta $$ {#eq:tfrq-smoothing}
[@grochenig2001, Chapter 4]. Với cửa sổ Gauss, $W_g$ là một bướu có diện tích bằng diện tích hộp Heisenberg. Phép làm nhòe loại bỏ các sóng của các số hạng chéo, và nó cũng làm nhòe các đường gờ.

::: check chk:tfrq-chirp
1. Tìm tín hiệu giải tích của $f(t) = \cos(2\pi \cdot 5t) \cos(2\pi \cdot 100 t)$, và tần số tức thời của nó ở những nơi nó được xác định.
2. Với cửa sổ Gauss nào thì đường gờ của một tín hiệu chirp có $c = 100$ héc trên giây hẹp nhất?
3. Chứng tỏ rằng $W_u(x, \xi) = W_f(x - x_0, \xi - \xi_0)$ với $u(t) = e^{2\pi i \xi_0 t} f(t - x_0)$.
:::
