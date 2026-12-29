---
title: "Hàm đa số là ổn định nhất"
source: content/D9-boolean-functions/10-majority-is-stablest/05-mjst-theorem.md
source_hash: "cf71bf32"
translator: agent
reviewed_by: ""
---

Bây giờ ta trở lại hình lập phương. Cho $f \colon \{-1, 1\}^n \to [0, 1]$ có các độ ảnh hưởng nhỏ. Ta thay các biến Gauss vào dạng đa tuyến tính của $f$, và định lý Borell chặn độ ổn định của kết quả. Khi đó, các giá trị có thể ra khỏi $[0, 1]$. Một chút nhiễu và @prop:gsip-bounded kiểm soát điều này.

::: definition def:mjst-low-degree (Độ ảnh hưởng bậc thấp) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \mathbb{R}$, $i \in [n]$ và $k \ge 0$. **Độ ảnh hưởng bậc thấp** của tọa độ $i$ ở bậc $k$ là
$$ \operatorname{Inf}_i^{\le k}[f] = \sum_{S \ni i, \ \lvert S \rvert \le k} \hat{f}(S)^2 . $$
Với $0 < \varepsilon < 1$, ta đặt $k(\varepsilon) = \lfloor \ln(1/\varepsilon)/\ln 81 \rfloor$.
:::

Theo @prop:infl-fourier, $\operatorname{Inf}_i^{\le k}[f]$ là độ ảnh hưởng của $i$ lên phần bậc không quá $k$ của $f$, và nó không vượt quá $\operatorname{Inf}_i[f]$. Bậc $k(\varepsilon)$ là bậc trong @prop:gsip-bounded. Với $\varepsilon = 10^{-6}$, bậc này bằng $3$.

::: theorem thm:mjst-majority-stablest (Hàm đa số là ổn định nhất) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Cho $0 \le \rho < 1$ và $0 < \varepsilon \le e^{-e}$, và đặt
$$ \psi(\varepsilon) = \frac{\ln \ln(1/\varepsilon)}{\ln(1/\varepsilon)} , \qquad C_\rho = 9 + \frac{3}{1 - \rho} . $$ {#eq:mjst-rate}
Cho $f \colon \{-1, 1\}^n \to [0, 1]$ có trung bình $\mu$ và $\operatorname{Inf}_i[f] \le \varepsilon$ với $i = 1, \dots, n$. Khi đó
$$ \operatorname{Stab}_\rho[f] \le \Lambda_\rho(\mu, \mu) + C_\rho \, \psi(\varepsilon) . $$ {#eq:mjst-main}
:::

Khi $\varepsilon$ giảm từ $e^{-e}$ về $0$, $\psi(\varepsilon)$ giảm từ $1/e$ về $0$. Với $\mu = \frac{1}{2}$, theo phần 3 của @prop:mjst-lambda, số hạng chính bằng $\frac{1}{4} + \frac{\arcsin \rho}{2\pi}$, và theo @thm:nstb-majority, đây là giới hạn của độ ổn định của $\frac{1}{2}(1 + \mathrm{Maj}_n)$. Từ đó có tên gọi **định lý "hàm đa số là ổn định nhất"**.

::: proof
Ta chứng minh một kết quả mạnh hơn. Cho $g \colon \{-1, 1\}^n \to [0, 1]$ là một hàm thứ hai, có trung bình $\nu$ và có mọi $\operatorname{Inf}_i[g] \le \varepsilon$. Cho $(x, y)$ là một cặp tương quan với hệ số $\rho$. Ta chỉ ra rằng
$$ \mathbb{E}[f(x) g(y)] \le \Lambda_\rho(\mu, \nu) + C_\rho \, \psi(\varepsilon) . $$ {#eq:mjst-two}
Với $g = f$, đây là @eq:mjst-main. Đặt $L = \ln(1/\varepsilon) \ge e$, khi đó $\psi(\varepsilon) = \ln L/L$.

Nếu $6 \psi(\varepsilon) > \frac{1}{2}$, thì $C_\rho \psi(\varepsilon) > 12/12 = 1$, vì $C_\rho \ge 12$. Vế trái của @eq:mjst-two không vượt quá $1$ và $\Lambda_\rho \ge 0$, nên @eq:mjst-two đúng. Từ đây trở đi, $\gamma = 6 \psi(\varepsilon) \le \frac{1}{2}$. Đặt $F = T_{1 - \gamma} f$ và $H = T_{1 - \gamma} g$. Theo @def:nstb-noise-operator, các giá trị của hai hàm này nằm trong $[0, 1]$.

*Bước 1: một chút nhiễu.* Theo @prop:nstb-stability và @prop:nstb-noise-operator,
$$ \mathbb{E}[f(x) g(y)] - \mathbb{E}[F(x) H(y)] = \sum_{S \ne \emptyset} \rho^{\lvert S \rvert} \big( 1 - (1 - \gamma)^{2 \lvert S \rvert} \big) \hat{f}(S) \hat{g}(S) . $$
Với $s \ge 1$, bất đẳng thức Bernoulli cho $1 - (1 - \gamma)^{2s} \le 2 \gamma s$, và $s \rho^s \le \rho + \rho^2 + \dots + \rho^s \le \rho/(1 - \rho)$. Một hàm $h$ có giá trị trong $[0, 1]$ thỏa mãn $\operatorname{Var}(h) \le \mathbb{E}[(h - \frac{1}{2})^2] \le \frac{1}{4}$. Vậy bất đẳng thức Cauchy-Schwarz và @thm:wcub-parseval cho $\sum_{S \ne \emptyset} \lvert \hat{f}(S) \hat{g}(S) \rvert \le \frac{1}{4}$, và
$$ \mathbb{E}[f(x) g(y)] \le \mathbb{E}[F(x) H(y)] + \frac{\gamma \rho}{2 (1 - \rho)} . $$ {#eq:mjst-step-noise}
Cận này không phụ thuộc vào $n$.

*Bước 2: không gian Gauss.* Ta cũng dùng $F$ và $H$ để ký hiệu các đa thức đa tuyến tính $\sum_S \hat{F}(S) x^S$ và $\sum_S \hat{H}(S) x^S$ trên $\mathbb{R}^n$, và cho $(G, G')$ là một cặp Gauss tương quan với hệ số $\rho$. Phần 2 của @prop:gsip-noise và @eq:gsip-multilinear cho $\mathbb{E}[F(G) H(G')] = \mathbb{E}[F(G) \, (T_\rho H)(G)]$. Theo @thm:gsip-hermite-basis, các tích $G^S$ trực chuẩn trong $L^2(\gamma_n)$. Vậy trung bình này là $\sum_S \rho^{\lvert S \rvert} \hat{F}(S) \hat{H}(S) = \mathbb{E}[F(x) H(y)]$, không có sai số.

*Bước 3: xén giá trị.* Đặt $c(s) = \min(\max(s, 0), 1)$ là điểm của $[0, 1]$ gần $s$ nhất, và đặt $\tilde{F} = c \circ F$ và $\tilde{H} = c \circ H$. Đây là các hàm đo được trên $\mathbb{R}^n$ có giá trị trong $[0, 1]$. Vì $\operatorname{Inf}_i^{\le k}[f] \le \operatorname{Inf}_i[f] \le \varepsilon$, @prop:gsip-bounded áp dụng được cho $f$ với $[a, b] = [0, 1]$, $k = k(\varepsilon)$ và $\gamma$ của ta. Mệnh đề này cho $\lVert F - \tilde{F} \rVert_2 \le \eta$ trong $L^2(\gamma_n)$, với $\eta = \sqrt{5} \, \varepsilon^{\gamma/6}$. Tương tự, $\lVert H - \tilde{H} \rVert_2 \le \eta$. Bây giờ
$$ \mathbb{E}[F(G) H(G')] - \mathbb{E}[\tilde{F}(G) \tilde{H}(G')] = \mathbb{E}[(F - \tilde{F})(G) \, H(G')] + \mathbb{E}[\tilde{F}(G) \, (H - \tilde{H})(G')] . $$
Ở đây $G'$ có phân phối $\gamma_n$, theo tính trực chuẩn ta có $\lVert H \rVert_2^2 = \sum_S \hat{H}(S)^2 = \mathbb{E}[H(x)^2] \le 1$, và $0 \le \tilde{F} \le 1$. Theo bất đẳng thức Cauchy-Schwarz, vế phải không vượt quá $2 \eta$.

*Bước 4: định lý Borell và các trung bình.* Cho $\tilde{\mu}$ và $\tilde{\nu}$ là trung bình của $\tilde{F}(G)$ và của $\tilde{H}(G)$. Phần 1 của @cor:mjst-borell-stability cho $\mathbb{E}[\tilde{F}(G) \tilde{H}(G')] \le \Lambda_\rho(\tilde{\mu}, \tilde{\nu})$. Trung bình của $F(G)$ là $\hat{F}(\emptyset) = \hat{f}(\emptyset) = \mu$, nên $\lvert \tilde{\mu} - \mu \rvert \le \mathbb{E} \lvert \tilde{F} - F \rvert(G) \le \eta$, và tương tự $\lvert \tilde{\nu} - \nu \rvert \le \eta$. Theo cận Lipschitz trong phần 4 của @prop:mjst-lambda, $\Lambda_\rho(\tilde{\mu}, \tilde{\nu}) \le \Lambda_\rho(\mu, \nu) + 2 \eta$.

*Bước 5: cách chọn $\gamma$.* Các Bước 1 đến 4 cho
$$ \mathbb{E}[f(x) g(y)] \le \Lambda_\rho(\mu, \nu) + \frac{\gamma \rho}{2 (1 - \rho)} + 4 \sqrt{5} \, \varepsilon^{\gamma/6} . $$ {#eq:mjst-error}
Với $\gamma = 6 \ln L/L$, ta được $\varepsilon^{\gamma/6} = e^{-\ln L} = 1/L$, và $1/L = \psi(\varepsilon)/\ln L \le \psi(\varepsilon)$ vì $L \ge e$. Với $4 \sqrt{5} = 8.944 < 9$, sai số không vượt quá $(3\rho/(1 - \rho) + 9) \psi(\varepsilon) = (6 + 3/(1 - \rho)) \psi(\varepsilon) \le C_\rho \psi(\varepsilon)$.
:::

Cách chọn $\gamma$ cân bằng hai sai số của @eq:mjst-error: nhiều nhiễu hơn làm cho việc xén giá trị rẻ hơn và làm cho Bước 1 đắt hơn. Khi $\rho \to 1$, hằng số $C_\rho$ tăng như $3/(1 - \rho)$ do Bước 1, dù số hạng chính dần tới $\mu$ (@exr:mjst-lambda-ends).

Cặp $(x, y)$ chỉ có mặt ở Bước 1 và Bước 2, và hai bước này chỉ dùng các hệ số Fourier. Bước bất biến, @prop:gsip-bounded, được áp dụng riêng cho $f$ và riêng cho $g$. Vậy với hai hàm, ta không cần một nguyên lý bất biến cho các cặp.

::: corollary cor:mjst-low-degree (Các độ ảnh hưởng bậc thấp là đủ) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Cho $0 \le \rho < 1$ và $0 < \varepsilon \le e^{-e}$. Cho $f, g \colon \{-1, 1\}^n \to [0, 1]$ có các trung bình $\mu$ và $\nu$, với $\operatorname{Inf}_i^{\le k(\varepsilon)}[f] \le \varepsilon$ và $\operatorname{Inf}_i^{\le k(\varepsilon)}[g] \le \varepsilon$ với mọi $i$. Khi đó @eq:mjst-two đúng với mỗi cặp $(x, y)$ tương quan với hệ số $\rho$.
:::

::: proof
Chứng minh của @eq:mjst-two chỉ dùng các độ ảnh hưởng ở Bước 3, qua giả thiết của @prop:gsip-bounded. Giả thiết đó là cận cho $\operatorname{Inf}_t[f^{\le k}]$ với $k = k(\varepsilon)$, và theo @prop:infl-fourier, đại lượng này bằng $\operatorname{Inf}_t^{\le k(\varepsilon)}[f]$.
:::

Việc giả thiết yếu hơn là quan trọng. Hàm chẵn lẻ $\frac{1}{2}(1 + x_1 x_2 \cdots x_n)$ với $n > k(\varepsilon)$ có mọi $\operatorname{Inf}_i^{\le k(\varepsilon)} = 0$, nhưng mỗi $\operatorname{Inf}_i = \frac{1}{4}$.

::: example ex:mjst-dictator (Chứng minh hỏng ở đâu với một hàm độc tài)
Cho $f = \frac{1}{2}(1 + x_1)$, với $\mu = \frac{1}{2}$. Theo @prop:nstb-stability, $\operatorname{Stab}_{1/2}[f] = \frac{3}{8}$, lớn hơn $\Lambda_{1/2}(\frac{1}{2}, \frac{1}{2}) = \frac{1}{3}$. Các Bước 1, 2 và 4 đúng với mọi hàm, nên chứng minh hỏng ở Bước 3. Ở đây $F(G) = \frac{1}{2}(1 + (1 - \gamma) G_1)$ ra khỏi $[0, 1]$ khi $\lvert G_1 \rvert > 1/(1 - \gamma)$. Với $\gamma = 0.1$, ta được $\lVert F - \tilde{F} \rVert_2 = 0.154$, và một $\gamma$ nhỏ hơn làm cho chuẩn này lớn hơn. Với $\varepsilon \le \frac{1}{81}$, giả thiết của @prop:gsip-bounded không thỏa mãn, vì $\operatorname{Inf}_1^{\le 1}[f] = \frac{1}{4}$.
:::

Số hạng sai số lớn. Với $\varepsilon = 10^{-6}$, ta có $\psi(\varepsilon) = 0.19006$, và cận $C_{1/2} \psi(\varepsilon) = 2.851$ không cho biết gì, vì một độ ổn định không vượt quá $1$. Để có $C_{1/2} \psi(\varepsilon) \le \frac{1}{100}$, ta cần $\ln(1/\varepsilon) \ge 14358$, nên $\varepsilon < 10^{-6235}$. Chương trình `examples/D9/stablest` kiểm tra các số này.

Chứng minh của ta theo dàn ý của O'Donnell, với sai số là một hằng số nhân với $\psi(\varepsilon)/(1 - \rho)$ [@odonnell2014, Section 11.7]. Mossel, O'Donnell và Oleszkiewicz là những người đầu tiên chứng minh định lý này [@mosselodonnelloleszkiewicz2010].

## Tương quan âm

Với $\rho < 0$, bất đẳng thức đổi chiều. Chứng minh dùng phép phản xạ của @eq:mjst-reflection, như trong phần 2 của @cor:mjst-borell-stability.

::: corollary cor:mjst-negative (Tương quan âm) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Cho $-1 < \rho < 0$ và $0 < \varepsilon \le e^{-e}$, và đặt $C'_\rho = C_{\lvert \rho \rvert} = 9 + 3/(1 + \rho)$.

1. Nếu $f \colon \{-1, 1\}^n \to [0, 1]$ có trung bình $\mu$ và $\operatorname{Inf}_i^{\le k(\varepsilon)}[f] \le \varepsilon$ với mọi $i$, thì $\operatorname{Stab}_\rho[f] \ge \Lambda_\rho(\mu, \mu) - C'_\rho \psi(\varepsilon)$.
2. Nếu $f \colon \{-1, 1\}^n \to \{-1, 1\}$ có $\operatorname{Inf}_i^{\le k(\varepsilon)}[f] \le 4 \varepsilon$ với mọi $i$, thì $\operatorname{Stab}_\rho[f] \ge \frac{2}{\pi} \arcsin \rho - 4 C'_\rho \psi(\varepsilon)$.
:::

::: proof
*Phần 1.* Đặt $h(z) = 1 - f(-z)$, với giá trị trong $[0, 1]$ và trung bình $1 - \mu$. Với $S \ne \emptyset$, ta có $\hat{h}(S) = -(-1)^{\lvert S \rvert} \hat{f}(S)$, nên $h$ và $f$ có cùng các độ ảnh hưởng bậc thấp. Cho $(x, y)$ tương quan với hệ số $\rho$. Theo @eq:nstb-correlated, $(x, -y)$ tương quan với hệ số $\lvert \rho \rvert$. Vì $f(x) f(y) = f(x) - f(x) h(-y)$, @cor:mjst-low-degree với $\lvert \rho \rvert$ cho
$$ \operatorname{Stab}_\rho[f] \ge \mu - \Lambda_{\lvert \rho \rvert}(\mu, 1 - \mu) - C_{\lvert \rho \rvert} \psi(\varepsilon) = \Lambda_\rho(\mu, \mu) - C'_\rho \psi(\varepsilon) , $$
theo @eq:mjst-reflection.

*Phần 2.* Đặt $F = \frac{1}{2}(1 + f)$, với giá trị trong $\{0, 1\}$ và trung bình $\mu = \Pr[f = 1]$. Với $S \ne \emptyset$, $\hat{F}(S) = \frac{1}{2} \hat{f}(S)$, nên $\operatorname{Inf}_i^{\le k(\varepsilon)}[F] \le \varepsilon$. Khai triển $f = 2F - 1$:
$$ \operatorname{Stab}_\rho[f] = 4 \operatorname{Stab}_\rho[F] - 4 \mu + 1 \ge q(\mu) - 4 C'_\rho \psi(\varepsilon) , \qquad q(\mu) = 4 \Lambda_\rho(\mu, \mu) - 4 \mu + 1 , $$
theo phần 1. Còn phải chỉ ra rằng $q(\mu) \ge q(\frac{1}{2}) = \frac{2}{\pi} \arcsin \rho$, trong đó giá trị tại $\frac{1}{2}$ suy ra từ phần 3 của @prop:mjst-lambda. Theo phần 4 của @prop:mjst-lambda, hàm $q$ liên tục trên $[0, 1]$. Với $0 < \mu < 1$, đặt $s = \Phi^{-1}(\mu)$. Theo @eq:mjst-derivatives và tính đối xứng của $\Lambda_\rho$, với $\sigma = \sqrt{1 - \rho^2}$,
$$ q'(\mu) = 8 \, \Phi\Big( \frac{s - \rho s}{\sigma} \Big) - 4 = 8 \, \Phi\Big( s \sqrt{\frac{1 - \rho}{1 + \rho}} \Big) - 4 . $$
Đạo hàm này âm với $\mu < \frac{1}{2}$ và dương với $\mu > \frac{1}{2}$. Vậy theo định lý giá trị trung bình, $q$ giảm trên $[0, \frac{1}{2}]$ và tăng trên $[\frac{1}{2}, 1]$.
:::

Tại hai đầu mút, $q(0) = q(1) = 1$, tức là độ ổn định của một hàm hằng. @sec:mjst-elections và @sec:mjst-max-cut dùng phần 2.

::: check chk:mjst-theorem

1. Cho $f = \frac{1}{2}(1 + \mathrm{Maj}_3)$. Hãy tính $\operatorname{Inf}_1^{\le 1}[f]$ và $\operatorname{Inf}_1[f]$.
2. Những bước nào của chứng minh @eq:mjst-two dùng $\rho \ge 0$?
:::
