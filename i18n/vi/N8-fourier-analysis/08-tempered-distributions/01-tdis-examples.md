---
title: "Những biến đổi không phải là hàm"
source: content/N8-fourier-analysis/08-tempered-distributions/01-tdis-examples.md
source_hash: "7a4fb8cb"
translator: agent
reviewed_by: ""
---

Hàm hằng $1$ trên $\mathbb{R}$ không có biến đổi dưới dạng một tích phân. Các tích phân bị cắt
$$ \int_{-R}^{R} e^{-2\pi i x \xi} \, dx = \frac{\sin 2\pi R \xi}{\pi \xi} $$
không có giới hạn khi $R \to \infty$, với bất kỳ $\xi$ nào. Với $\xi \ne 0$ chúng dao động, và với $\xi = 0$ chúng bằng $2R$. Ta tìm biến đổi của $1$ theo một cách khác.

## Hằng số 1

Ta làm tắt dần hằng số bằng một hàm Gauss. Theo @thm:ftr-gaussian, hàm $e^{-\pi \delta x^2}$ có biến đổi $G_\delta(\xi) = \delta^{-1/2} e^{-\pi \xi^2 / \delta}$. Khi $\delta \to 0$, hàm này dần tới $1$, trong khi $G_\delta(\xi) \to 0$ với $\xi \ne 0$ và $G_\delta(0) \to \infty$. Vậy các biến đổi không có giới hạn nào là một hàm hữu ích. Nhưng các tích phân của chúng với một hàm cố định thì có giới hạn. Cho $\varphi \in \mathcal{S}(\mathbb{R})$. Phép đổi biến $\xi = \sqrt\delta \, t$ và định lý hội tụ bị trội (@thm:mct-dominated) cho
$$ \int G_\delta(\xi) \, \varphi(\xi) \, d\xi = \int e^{-\pi t^2} \varphi(\sqrt\delta \, t) \, dt \to \varphi(0) . $$ {#eq:tdis-gauss-limit}
Với $\varphi(\xi) = e^{-\pi \xi^2}$, tích phân bằng $(1 + \delta)^{-1/2}$. Nó là $0.7071$, $0.8944$ và $0.9701$ với $\delta = 1, \frac14, \frac1{16}$, và giới hạn là $\varphi(0) = 1$.

Vậy biến đổi của $1$ hẳn phải là quy tắc đưa $\varphi$ tới $\varphi(0)$. Quy tắc này không phải là một hàm, nhưng nó là một phiếm hàm tuyến tính: nó nhận một hàm $\varphi$ và trả về một số. N7 gọi nó là delta Dirac $\delta$ tại $0$.

Có một cách thứ hai dẫn tới cùng quy tắc đó. Công thức nhân (@thm:ftr-multiplication) nói rằng $\int \hat f \, \varphi = \int f \, \hat \varphi$ với $f$ và $\varphi$ khả tích. Vế phải có nghĩa với $f = 1$ và $\varphi \in \mathcal{S}(\mathbb{R})$. Theo phép nghịch đảo (@thm:ftr-inversion), nó là
$$ \int 1 \cdot \hat \varphi(x) \, dx = \varphi(0) . $$ {#eq:tdis-one}
Công thức cho giá trị mà “$\int \hat 1 \, \varphi$” phải có, không cần chọn giới hạn nào.

## Một sóng và một hàm sin

Cho $a \in \mathbb{R}$ và $f(x) = e^{2\pi i a x}$. Phép nghịch đảo lại cho $\int e^{2\pi i a x} \, \hat \varphi(x) \, dx = \varphi(a)$. Vậy biến đổi của sóng thuần túy có tần số $a$ hẳn phải là delta tại $a$. Toàn bộ sóng nằm ở một tần số.

Cho $f(x) = \frac{\sin x}{x}$. Hàm này không khả tích, nhưng nó nằm trong $L^2(\mathbb{R})$, nên Chương 6 cho nó một biến đổi. Đặt $s(x) = \frac{\sin \pi x}{\pi x}$, khi đó $\mathcal{F} s = \mathbf{1}_{[-1/2, 1/2]}$ theo Mục 6.3. Vì $f(x) = s(x/\pi)$, phép co giãn cho
$$ \mathcal{F} f(\xi) = \pi \, \mathcal{F} s(\pi \xi) = \pi \, \mathbf{1}_{[-1/(2\pi), \, 1/(2\pi)]}(\xi) . $$
Biến đổi này thỏa mãn cùng công thức. Định lý Plancherel (@thm:plch-plancherel) cho $\int (\mathcal{F} f) \varphi = \int f \hat \varphi$ với mọi $f \in L^2(\mathbb{R})$ và $\varphi \in \mathcal{S}(\mathbb{R})$. Ta chứng minh điều này trong Mục 8.4. Vậy chỉ một công thức bao quát $L^1$, $L^2$ và các ví dụ không có biến đổi ở đó.

## Kế hoạch

Các ví dụ gợi ý ba bước.

1. Thay hàm $f$ bằng phiếm hàm $\varphi \mapsto \int f \varphi$ trên $\mathcal{S}(\mathbb{R}^n)$. Mọi hàm có độ tăng đa thức cho một phiếm hàm như vậy, và các delta cũng thế.
2. Định nghĩa biến đổi của một phiếm hàm $T$ bởi $\hat T(\varphi) = T(\hat \varphi)$. Điều này có nghĩa vì $\hat \varphi$ lại nằm trong $\mathcal{S}(\mathbb{R}^n)$.
3. Chuyển các định lý của các Chương 5 và 6 từ các hàm thử sang các phiếm hàm.

Bước 2 là lý do phải có không gian Schwartz. Biến đổi của một hàm thử có giá compact không bao giờ có giá compact, trừ khi hàm đó là $0$. Vậy các phiếm hàm trên $C_c^\infty(\mathbb{R}^n)$, tức các phân bố của N7 (@def:lcvx-distribution), là quá nhiều cho bước 2. Ta phải lấy những phiếm hàm mở rộng được lên $\mathcal{S}(\mathbb{R}^n)$.

::: check chk:tdis-examples
1. Công thức $\int \hat f \, \varphi = \int f \, \hat \varphi$ gán số nào cho $f = 1$ và $\varphi(x) = e^{-\pi (x - 1)^2}$?
2. Phiếm hàm nào hẳn phải là biến đổi của $f(x) = \cos 2\pi x$?
3. Vì sao $\int e^x \, \hat \varphi(x) \, dx$ không xác định với mọi $\varphi \in \mathcal{S}(\mathbb{R})$?
:::
