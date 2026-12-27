---
title: "Nửa đường thẳng"
source: content/N24-integral-equations/11-index-theorems/08-gkrn-half-line.md
source_hash: "e012b06d"
translator: agent
reviewed_by: ""
---

Hàm $t(\omega) = \frac{\omega - i}{\omega + i}$ của @sec:whop-krein ánh xạ đường thẳng thực lên đường tròn bỏ đi điểm 1. Trong Chương 9, nó có vai trò mà $z$ có đối với các toán tử Toeplitz. Mục này cho thấy đây không chỉ là một sự tương tự. Một ánh xạ unita chuyển $H^2$ thành $L^2(0, \infty)$, và nó chuyển mỗi toán tử Toeplitz có ký hiệu liên tục thành một toán tử Wiener-Hopf. Vậy định lý chỉ số đúng trên nửa đường thẳng, với một lớp ký hiệu lớn hơn lớp ký hiệu của Chương 9.

## Từ đường tròn đến đường thẳng

Ánh xạ $t$ chuyển $-\infty, -1, 0, 1, \infty$ thành $1, i, -1, -i, 1$, nên $t(\omega)$ đi một vòng quanh đường tròn theo chiều dương khi $\omega$ chạy từ $-\infty$ đến $\infty$ (@fig:gkrn-cayley). Ánh xạ ngược là $\omega = i \, \frac{1 + z}{1 - z}$. Với $z = e^{i\theta} = t(\omega)$, ta có
$$ dm = \frac{d\theta}{2\pi} = \frac{1}{2\pi} \Big| \frac{dt}{d\omega} \Big| \, d\omega = \frac{d\omega}{\pi (1 + \omega^2)} . $$ {#eq:gkrn-cayley-measure}

::: figure fig:gkrn-cayley {fig=n24-gkrn-cayley width=0.85}
Ánh xạ $t(\omega) = \frac{\omega - i}{\omega + i}$. Bên trái: đường thẳng thực trong mặt phẳng $\omega$ với năm điểm được đánh dấu, và nửa mặt phẳng trên (được tô màu). Bên phải: các ảnh trên đường tròn đơn vị. Nửa mặt phẳng trên biến thành đĩa, và điểm $i$ biến thành 0. Cả hai đầu của đường thẳng đều đến $z = 1$.
:::

Ta dùng biến đổi của Chương 9 với hệ số làm cho nó unita,
$$ (\mathcal{F}u)(\omega) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^\infty u(x) \, e^{i\omega x} \, dx $$ {#eq:gkrn-fourier}
trên $L^2(\mathbb{R})$ (@rem:whop-transform). Ta coi $L^2(0, \infty)$ là không gian các hàm $u \in L^2(\mathbb{R})$ bằng 0 trên $(-\infty, 0)$. Gọi $P_{>}$ là phép chiếu trực giao của $L^2(\mathbb{R})$ lên không gian này, tức là phép nhân với hàm chỉ thị của $(0, \infty)$.

Trong @def:whop-operator, toán tử $W_\sigma$ được định nghĩa với $\sigma = 1 - \hat k$, trong đó $k \in L^1(\mathbb{R})$. Trên $L^2$, ta chỉ cần $\sigma$ bị chặn. Ta nói rằng $\sigma$ *liên tục với hai giới hạn bằng nhau* nếu $\sigma$ liên tục trên $\mathbb{R}$ và có cùng một giới hạn hữu hạn $\sigma(\infty)$ khi $\omega \to -\infty$ và khi $\omega \to \infty$. Nói cách khác, có một $a \in C(\mathbb{T})$ với $\sigma(\omega) = a(t(\omega))$ và $a(1) = \sigma(\infty)$.

::: definition def:gkrn-wiener-hopf (Toán tử Wiener-Hopf có ký hiệu liên tục) {lean="none: dựa trên biến đổi Fourier trên không gian L2 và một phép chiếu; Mathlib không có toán tử Wiener-Hopf"}
Cho $\sigma$ liên tục với hai giới hạn bằng nhau. Toán tử $W_\sigma$ trên $L^2(0, \infty)$ là
$$ W_\sigma u = P_{>} \, \mathcal{F}^{-1} \big( \sigma \cdot \mathcal{F}u \big) . $$ {#eq:gkrn-wiener-hopf}
:::

Với $\sigma = 1 - \hat k$, đây là toán tử của Chương 9. Với $u \in L^1 \cap L^2$, biến đổi của $k * u$ là $\hat k \, \hat u$, nên $\mathcal{F}^{-1}(\sigma \mathcal{F}u) = u - k * u$. Cả hai vế đều là các toán tử bị chặn trên $L^2$, và các hàm $u$ như vậy trù mật. Trong định nghĩa mới, $\lVert W_\sigma \rVert \le \sup |\sigma|$.

::: proposition prop:gkrn-cayley (Toán tử Toeplitz trên nửa đường thẳng) {lean="none: thư viện không có không gian Hardy của đường tròn và không có toán tử Wiener-Hopf"}
Với $f \in L^2(\mathbb{T})$, đặt
$$ (Uf)(\omega) = \frac{1}{\sqrt\pi \, (\omega + i)} \, f\Big( \frac{\omega - i}{\omega + i} \Big) . $$ {#eq:gkrn-cayley}

1. Toán tử $U$ là một toán tử unita từ $L^2(\mathbb{T})$ lên $L^2(\mathbb{R})$, và $U H^2 = \mathcal{F} L^2(0, \infty)$.
2. Đặt $\Phi = \mathcal{F}^{-1} U$, xem như một toán tử từ $H^2$ lên $L^2(0, \infty)$. Nếu $a \in C(\mathbb{T})$ và $\sigma(\omega) = a(t(\omega))$, thì
$$ W_\sigma = \Phi \, T(a) \, \Phi^{-1} . $$ {#eq:gkrn-equivalence}
:::

::: proof
1. Theo @eq:gkrn-cayley-measure, $\int_{\mathbb{R}} |Uf|^2 \, d\omega = \int_{\mathbb{R}} \frac{|f(t(\omega))|^2}{\pi(\omega^2 + 1)} \, d\omega = \int_{\mathbb{T}} |f|^2 \, dm$. Vậy $U$ giữ nguyên chuẩn. Nó là toàn ánh, vì mỗi $h \in L^2(\mathbb{R})$ là $Uf$ với $f(t(\omega)) = \sqrt\pi \, (\omega + i) \, h(\omega)$.

Cho $n \ge 0$. Khi đó
$$ (U z^n)(\omega) = \frac{1}{\sqrt\pi} \, \frac{1}{\omega + i} \, \Big( \frac{\omega - i}{\omega + i} \Big)^n . $$ {#eq:gkrn-laguerre}
Với $n = 0$, đây là một bội của biến đổi của hàm $e^{-x}$ trên $(0, \infty)$, vì $\int_0^\infty e^{-x + i\omega x} \, dx = \frac{1}{1 - i\omega} = \frac{i}{\omega + i}$. Ta có $t(\omega) = 1 - 2 \, \frac{i}{\omega + i}$, và biến đổi của một tích chập là một tích. Vậy với $u \in L^2(0, \infty)$, tích của $t$ và $\mathcal{F}u$ là biến đổi của hàm $u(x) - 2\int_0^x e^{-(x-y)} u(y) \, dy$. Đây là toán tử thứ nhất của @eq:whop-shifts. Hàm mới cũng bằng 0 trên $(-\infty, 0)$. Do đó $U z^n \in \mathcal{F} L^2(0, \infty)$ với mọi $n \ge 0$. Không gian này đóng và các lũy thừa $z^n$, $n \ge 0$, sinh ra $H^2$, nên $U H^2 \subseteq \mathcal{F} L^2(0, \infty)$.

Cho $n \ge 1$. Trên đường thẳng thực,
$$ (U z^{-n})(\omega) = \frac{1}{\sqrt\pi} \, \frac{(\omega + i)^{n-1}}{(\omega - i)^n} = \overline{(U z^{n-1})(\omega)} . $$
Nếu $h = \mathcal{F}u$, thì $\overline{h}$ là biến đổi của $\overline{u(-x)}$. Vậy $U z^{-n} \in \mathcal{F} L^2(-\infty, 0)$, và $U$ ánh xạ phần bù trực giao của $H^2$ vào $\mathcal{F} L^2(-\infty, 0)$. Hai không gian $\mathcal{F} L^2(0, \infty)$ và $\mathcal{F} L^2(-\infty, 0)$ là phần bù trực giao của nhau, và $U$ là toàn ánh. Vậy cả hai bao hàm thức đều là đẳng thức.

2. Từ định nghĩa, $U(af) = \sigma \cdot Uf$. Theo phần 1, $U$ chuyển phép chiếu $P$ lên $H^2$ thành phép chiếu lên $\mathcal{F} L^2(0, \infty)$, và phép chiếu này là $\mathcal{F} P_{>} \mathcal{F}^{-1}$. Vậy với $f \in H^2$ và $u = \Phi f$, tức là $\mathcal{F} u = Uf$,
$$ \Phi \, T(a) f = \mathcal{F}^{-1} U P(af) = P_{>} \mathcal{F}^{-1}(\sigma \cdot Uf) = P_{>} \mathcal{F}^{-1}(\sigma \cdot \mathcal{F}u) = W_\sigma u . $$
:::

Vậy các lũy thừa của $z$ ứng với các hàm trên nửa đường thẳng. Theo @eq:gkrn-laguerre với $n = 0$, hàm $\Phi 1$ là một bội của $e^{-x}$. Hàm $\Phi z^n$ là $e^{-x}$ nhân với một đa thức bậc $n$, vì toán tử có ký hiệu $t$ giữ nguyên dạng này. Các hàm này là một cơ sở trực chuẩn của $L^2(0, \infty)$, và trong cơ sở này, $W_\sigma$ có ma trận Toeplitz của $a$. Các toán tử $W_t$ và $W_{1/t}$ của @eq:whop-shifts là hai toán tử dịch.

## Chỉ số trên nửa đường thẳng

Giả sử $\sigma$ không có không điểm trên $\mathbb{R}$ và $\sigma(\infty) \ne 0$. Như trong Chương 9, $\operatorname{wind} \sigma$ là số vòng mà $\sigma(\omega)$ quay quanh 0 khi $\omega$ chạy từ $-\infty$ đến $\infty$. Đây là số vòng quấn (@def:rhpr-index) của hàm $a$ trên đường tròn với $a(t(\omega)) = \sigma(\omega)$.

::: theorem thm:gkrn-half-line (Chỉ số trên nửa đường thẳng) {lean="none: dựa trên thm:gkrn-gohberg-krein"}
Cho $\sigma$ liên tục với hai giới hạn bằng nhau, và cho $K$ là một toán tử compact trên $L^2(0, \infty)$.

1. Toán tử $W_\sigma + K$ là một toán tử Fredholm trên $L^2(0, \infty)$ khi và chỉ khi $\sigma$ không có không điểm trên $\mathbb{R}$ và $\sigma(\infty) \ne 0$. Trong trường hợp này, $\operatorname{ind}(W_\sigma + K) = -\operatorname{wind} \sigma$.
2. Toán tử $W_\sigma$ khả nghịch khi và chỉ khi, ngoài điều kiện của phần 1, ta còn có $\operatorname{wind} \sigma = 0$. Với $\operatorname{wind} \sigma > 0$, nó là đơn ánh, và với $\operatorname{wind} \sigma < 0$, nó là toàn ánh.
:::

::: proof
Gọi $a \in C(\mathbb{T})$ là hàm với $a(t(\omega)) = \sigma(\omega)$ và $a(1) = \sigma(\infty)$. Theo @prop:gkrn-cayley, $W_\sigma + K = \Phi \big( T(a) + \Phi^{-1} K \Phi \big) \Phi^{-1}$, và $\Phi^{-1} K \Phi$ compact. Vậy $W_\sigma + K$ là một toán tử Fredholm khi và chỉ khi $T(a) + \Phi^{-1} K \Phi$ là một toán tử Fredholm, và hai chỉ số bằng nhau. Hàm $a$ không có không điểm khi và chỉ khi $\sigma$ không có không điểm và $\sigma(\infty) \ne 0$. Vì $t(\omega)$ chạy quanh đường tròn theo chiều dương, $\operatorname{wind} a$ là số vòng của $\sigma(\omega)$ khi $\omega$ đi từ $-\infty$ đến $\infty$. Bây giờ phần 1 là @thm:gkrn-gohberg-krein. Phần 2 là @eq:gkrn-both-dimensions cùng với @thm:gkrn-spectrum.
:::

Với $\sigma - \lambda$ thay cho $\sigma$, ta được phổ của $W_\sigma$: đó là đường cong kín $\sigma(\mathbb{R}) \cup \{\sigma(\infty)\}$ cùng với mọi điểm mà số vòng quấn của đường cong quanh điểm đó khác 0. Với $p = 2$, định lý chứa @prop:whop-critical, trong đó $\sigma(\omega) = \frac{\omega^2 + 1 - 2\lambda}{\omega^2 + 1}$ có một không điểm thực.

::: example ex:gkrn-slow-symbol (Một ký hiệu nằm ngoài Chương 9)
Cho
$$ g(\omega) = \frac{\omega}{(1 + |\omega|) \, \log(e + |\omega|)} , \qquad \sigma(\omega) = \frac{\omega - i}{\omega + i} \, \Big( 1 + \tfrac12 g(\omega) \Big) . $$ {#eq:gkrn-slow-symbol}
Hàm $g$ là hàm thực, lẻ và liên tục, $|g| < 1$, và $g(\omega) \to 0$ khi $\omega \to \pm\infty$, nhưng rất chậm, chỉ với tốc độ của $\frac{1}{\log |\omega|}$. Vậy $\sigma$ liên tục với hai giới hạn bằng nhau, và $\sigma(\infty) = 1$. Nhân tử $1 + \frac12 g$ dương, nên $\operatorname{wind} \sigma = 1$. Theo định lý, $W_\sigma$ là đơn ánh trên $L^2(0, \infty)$ và có một điều kiện.

Điều này không suy ra được từ Chương 9, vì $\sigma - 1$ không phải là biến đổi của một hàm thuộc $L^1(\mathbb{R})$. Trước hết ta chỉ ra điều này cho $g$. Giả sử $g = \hat h$ với $h \in L^1(\mathbb{R})$. Vì $g$ lẻ, ta có thể thay $h(x)$ bằng $\frac12(h(x) - h(-x))$. Khi đó $g(\omega) = 2i \int_0^\infty h(x) \sin(\omega x) \, dx$, và với $R > 1$,
$$ \int_1^R \frac{g(\omega)}{\omega} \, d\omega = 2i \int_0^\infty h(x) \int_x^{Rx} \frac{\sin v}{v} \, dv \, dx . $$
Tích phân bên trong bị chặn với mọi $x$ và $R$, nên vế phải bị chặn. Nhưng vế trái là $\int_1^R \frac{d\omega}{(1 + \omega) \log(e + \omega)}$, và tích phân này tăng không bị chặn, như $\log \log R$. Vậy $g$ không phải là một biến đổi như thế. Nếu $\sigma - 1$ là một biến đổi như thế, thì $\sigma$ và $\frac1t$ sẽ có dạng $\text{hằng số} + \hat k$ với $k \in L^1(\mathbb{R})$. Tích của các hàm có dạng này cũng có dạng này, và $\frac12 g = \frac{\sigma}{t} - 1$ sẽ có dạng này với hằng số 0.
:::

So với @thm:whop-krein, ta được thêm gì và mất gì?

| | @thm:whop-krein | @thm:gkrn-half-line |
| --- | --- | --- |
| các ký hiệu | $\sigma = 1 - \hat k$ với $k \in L^1$ | mọi $\sigma$ liên tục với hai giới hạn bằng nhau |
| các không gian | $L^p(0, \infty)$ với $1 \le p \le \infty$ | chỉ $L^2(0, \infty)$ |
| phương pháp | phân tích $\sigma$ thành nhân tử | biến dạng đường cong |
| kết quả | nghịch đảo, các vectơ của hạt nhân và các điều kiện dưới dạng công thức | các số chiều |
| các số hạng compact | không được xét | được phép |
| các ký hiệu có một không điểm | một ví dụ (@prop:whop-critical) | không bao giờ là toán tử Fredholm |

Trên $L^2$, một toán tử có ký hiệu nhỏ có chuẩn nhỏ, vì $\lVert W_\sigma \rVert \le \sup |\sigma|$. Đó là lý do vì sao tính liên tục là đủ ở đây. Với $p \ne 2$, cận này không đúng.

::: pitfall pit:gkrn-infinity (Điểm ở vô cực)
Một hàm liên tục $\sigma$ trên $\mathbb{R}$ không có không điểm là chưa đủ. Giới hạn $\sigma(\infty)$ cũng là một giá trị của $a$, tại $z = 1$, và nó phải khác 0. Với $\sigma = -\hat k$, tức là với một phương trình loại một trên nửa đường thẳng, ta có $\sigma(\infty) = 0$, và toán tử không bao giờ là một toán tử Fredholm. Nếu các giới hạn tại $-\infty$ và $\infty$ khác nhau, thì $a$ có một bước nhảy tại $z = 1$. @sec:gkrn-systems xét các ký hiệu như vậy.
:::

::: check chk:gkrn-half-line
1. Hàm $a \in C(\mathbb{T})$ nào ứng với $\sigma(\omega) = \frac{\omega^2}{\omega^2 + 1}$? Toán tử $W_\sigma$ có phải là một toán tử Fredholm không?
2. Tìm chỉ số của $W_\sigma$ với $\sigma(\omega) = \Big( \frac{\omega + i}{\omega - i} \Big)^2$, và các lũy thừa của $z$ ứng với các vectơ của hạt nhân.
3. Chỉ ra rằng $W_\sigma^* = W_{\overline{\sigma}}$.
:::
