---
title: "Không gian Gauss"
source: content/D9-boolean-functions/09-invariance-principle/02-gsip-space.md
source_hash: "3b6d6722"
translator: agent
reviewed_by: ""
---

Phía Gauss của @sec:gsip-opening cần một không gian riêng. Trên hình lập phương, ta có độ đo đều, tích trong $\mathbb{E}[f g]$ và toán tử nhiễu $T_\rho$. Mục này xây dựng ba thứ đó trên $\mathbb{R}^n$.

Cho $\gamma_n$ là độ đo Gauss chuẩn tắc trên $\mathbb{R}^n$, tức là phân phối của một vectơ $G = (G_1, \dots, G_n)$ có các tọa độ chuẩn tắc độc lập. Độ đo này có mật độ $(2 \pi)^{-n/2} e^{-\lvert z \rvert^2/2}$. Trên đường thẳng, ta viết $\Phi$ cho hàm phân phối của $\gamma_1$ (@def:standard-normal-cdf) và $\Phi'$ cho mật độ của nó. Với $1 \le p < \infty$, không gian $L^p(\gamma_n)$ gồm các hàm đo được $f : \mathbb{R}^n \to \mathbb{R}$ với $\lVert f \rVert_p = \mathbb{E}[\lvert f(G) \rvert^p]^{1/p} < \infty$, trong đó các hàm bằng nhau hầu khắp nơi được tính là một phần tử (@def:lsp-norm). Không gian $L^\infty(\gamma_n)$ gồm các hàm đo được bị chặn ở ngoài một tập có độ đo không. Không gian $L^2(\gamma_n)$ với tích trong $\langle f, g \rangle = \mathbb{E}[f(G) g(G)]$ là **không gian Gauss**. Ta cũng viết $\langle f, g \rangle$ cho các hàm $f$ và $g$ khác khi $f(G) g(G)$ có trung bình hữu hạn. Vì $\gamma_n$ là một độ đo xác suất, $L^q(\gamma_n) \subseteq L^p(\gamma_n)$ với $p \le q$ và $\lVert f \rVert_p \le \lVert f \rVert_q$ (@prop:lsp-inclusions).

## Các vectơ tương quan và toán tử nhiễu

Trên hình lập phương, một cặp tương quan với hệ số $\rho$ giữ lại mỗi bit với xác suất $\frac{1 + \rho}{2}$ (@def:nstb-correlated). Trong không gian Gauss, cặp đó là một vectơ Gauss có ma trận hiệp phương sai cố định.

::: definition def:gsip-correlated (Các vectơ Gauss tương quan) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Cho $n \ge 1$ và $-1 \le \rho \le 1$. Một cặp $(G, G')$ các vectơ ngẫu nhiên trong $\mathbb{R}^n$ là một cặp Gauss tương quan với hệ số $\rho$ khi vectơ $(G, G')$ trong $\mathbb{R}^{2n}$ là một vectơ Gauss (@def:lind-gaussian-vector) với trung bình $0$ và ma trận hiệp phương sai
$$ \begin{pmatrix} I_n & \rho I_n \\ \rho I_n & I_n \end{pmatrix} . $$
:::

Các cặp như vậy tồn tại. Cho $G$ và $W$ độc lập, có phân phối $\gamma_n$, và đặt $s = \sqrt{1 - \rho^2}$. Theo phần 1 và phần 2 của @prop:lind-gaussian-linear, vectơ $(G, \rho G + s W)$ là một vectơ Gauss, và ma trận hiệp phương sai của nó là ma trận ở trên, vì $\rho^2 + s^2 = 1$. Phân phối của một vectơ Gauss được xác định bởi trung bình và ma trận hiệp phương sai của nó. Vậy mọi cặp tương quan với hệ số $\rho$ đều có phân phối của $(G, \rho G + s W)$, và ta luôn có thể giả sử $G' = \rho G + s W$. Ngay từ đó, ta được bốn sự kiện. Cả $G$ lẫn $G'$ đều có phân phối $\gamma_n$. Cặp đổi chỗ $(G', G)$ lại tương quan với hệ số $\rho$, vì ma trận không đổi. $n$ cặp $(G_i, G'_i)$ độc lập với nhau. Với $\lvert \rho \rvert < 1$, mỗi cặp này có phân phối chuẩn hai chiều tiêu chuẩn với hệ số tương quan $\rho$ (@def:bivariate-normal), vì hàm đặc trưng của $(G, G')$ là một tích theo $i$ (@prop:chf-vector-uniqueness). Với $\rho = 1$, cặp đó là $(G, G)$, và với $\rho = 0$, hai vectơ độc lập.

::: definition def:gsip-noise (Toán tử nhiễu Gauss) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Cho $-1 \le \rho \le 1$, $s = \sqrt{1 - \rho^2}$, và cho $W$ có phân phối $\gamma_n$. Với $f \in L^1(\gamma_n)$, hàm $U_\rho f$ là
$$ U_\rho f(z) = \mathbb{E}\big[ f(\rho z + s W) \big] \qquad (z \in \mathbb{R}^n) , $$ {#eq:gsip-noise}
tại mỗi $z$ mà ở đó trung bình hội tụ tuyệt đối. Toán tử $U_\rho$ là **toán tử nhiễu Gauss**.
:::

Định nghĩa này có nghĩa. Theo định lý Tonelli (@thm:fub-tonelli), $\mathbb{E}\big[ \lvert f(\rho G + s W) \rvert \big] = \mathbb{E}[\lvert f(G) \rvert] < \infty$, vì $\rho G + s W$ có phân phối $\gamma_n$. Vậy trung bình trong @eq:gsip-noise hội tụ với hầu hết $z$, và $U_\rho f$ đo được theo định lý Fubini (@thm:fub-fubini). Nếu $f = \tilde{f}$ hầu khắp nơi, thì $\mathbb{E} \lvert f - \tilde{f} \rvert(\rho G + s W) = 0$, nên $U_\rho f = U_\rho \tilde{f}$ hầu khắp nơi. Nói bằng lời, $U_\rho f(z)$ là trung bình của $f$ tại một bản sao của điểm $z$ tương quan với hệ số $\rho$. Họ $P_t = U_{e^{-t}}$, $t \ge 0$, là nửa nhóm của quá trình Ornstein-Uhlenbeck, một quá trình theo thời gian mà P4 nghiên cứu.

::: proposition prop:gsip-noise (Các tính chất của toán tử nhiễu) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Cho $-1 \le \rho, \sigma \le 1$ và $1 \le p < \infty$. Cho $p'$ thỏa mãn $\frac{1}{p} + \frac{1}{p'} = 1$, với $p' = \infty$ khi $p = 1$.

1. Với $f \in L^p(\gamma_n)$, $\mathbb{E}[U_\rho f(G)] = \mathbb{E}[f(G)]$ và $\lVert U_\rho f \rVert_p \le \lVert f \rVert_p$.
2. Với $f \in L^p(\gamma_n)$, $g \in L^{p'}(\gamma_n)$ và một cặp $(G, G')$ tương quan với hệ số $\rho$, $\langle U_\rho f, g \rangle = \mathbb{E}[f(G') g(G)] = \langle f, U_\rho g \rangle$.
3. Với $f \in L^1(\gamma_n)$, $U_\rho U_\sigma f = U_{\rho \sigma} f$ hầu khắp nơi, $U_1 f = f$ và $U_0 f = \mathbb{E}[f(G)]$. Vậy $P_0 f = f$ và $P_t P_u f = P_{t + u} f$ với $t, u \ge 0$.
4. Nếu $f$ bị chặn và liên tục, thì $U_\rho f$ cũng vậy. Nếu $\lvert \rho \rvert < 1$ và $f \in L^1(\gamma_n)$, thì $U_\rho f(z)$ được xác định tại mọi $z$. Giá trị này không đổi khi $f$ thay đổi trên một tập có độ đo không, và hàm $U_\rho f$ có các đạo hàm riêng liên tục mọi cấp.
:::

::: proof
Viết $s = \sqrt{1 - \rho^2}$, và cho $G$ và $W$ độc lập, có phân phối $\gamma_n$.

Phần 1. Vectơ $\rho G + s W$ có phân phối $\gamma_n$. Theo định lý Fubini, $\mathbb{E}[U_\rho f(G)] = \mathbb{E}[f(\rho G + s W)] = \mathbb{E}[f(G)]$. Hàm $t \mapsto \lvert t \rvert^p$ lồi, nên bất đẳng thức Jensen (@thm:jensen) cho phân phối của $W$ cho ta $\lvert U_\rho f(z) \rvert^p \le \mathbb{E}\big[ \lvert f(\rho z + s W) \rvert^p \big]$ tại mỗi $z$ mà ở đó $U_\rho f(z)$ được xác định. Lấy trung bình theo $z = G$ và dùng định lý Tonelli, ta được $\mathbb{E}[\lvert U_\rho f(G) \rvert^p] \le \mathbb{E}[\lvert f(\rho G + s W) \rvert^p] = \lVert f \rVert_p^p$.

Phần 2. Lấy $G' = \rho G + s W$. Theo bất đẳng thức Hölder (@thm:lsp-holder), $\mathbb{E}\lvert f(G') g(G) \rvert \le \lVert f \rVert_p \lVert g \rVert_{p'}$, vì $G$ và $G'$ đều có phân phối $\gamma_n$. Vậy định lý Fubini áp dụng được, và trung bình bên trong theo $W$ cho $\mathbb{E}[f(G') g(G)] = \mathbb{E}[U_\rho f(G) \, g(G)]$. Cặp đổi chỗ $(G', G)$ cũng tương quan với hệ số $\rho$, nên cùng lập luận đó, với $f$ và $g$ đổi chỗ cho nhau, cho $\mathbb{E}[g(G') f(G)] = \langle f, U_\rho g \rangle$, và hai trung bình bằng nhau.

Phần 3. Cho $W_1, W_2$ độc lập, có phân phối $\gamma_n$, và $s' = \sqrt{1 - \sigma^2}$. Tại hầu hết $z$, định lý Fubini cho $U_\rho U_\sigma f(z) = \mathbb{E}\big[ f(\sigma \rho z + \sigma s W_1 + s' W_2) \big]$. Vectơ $\sigma s W_1 + s' W_2$ là một vectơ Gauss với ma trận hiệp phương sai $(\sigma^2 (1 - \rho^2) + 1 - \sigma^2) I_n = (1 - \rho^2 \sigma^2) I_n$, nên nó có phân phối của $\sqrt{1 - \rho^2 \sigma^2} \, W$, và vế phải là $U_{\rho \sigma} f(z)$. Với $\rho = 1$, ta có $s = 0$ và $U_1 f(z) = f(z)$. Với $\rho = 0$, ta có $U_0 f(z) = \mathbb{E}[f(W)]$. Cuối cùng, $e^{-t} e^{-u} = e^{-(t + u)}$.

Phần 4. Nếu $f$ bị chặn và liên tục và $z_m \to z$, thì $f(\rho z_m + s W) \to f(\rho z + s W)$ tại mỗi điểm, và các giá trị bị chặn bởi $\sup \lvert f \rvert$. Định lý hội tụ bị trội (@thm:mct-dominated) cho $U_\rho f(z_m) \to U_\rho f(z)$. Bây giờ cho $\lvert \rho \rvert < 1$, nên $s > 0$. Vectơ $\rho z + s W$ có mật độ $(2 \pi s^2)^{-n/2} e^{-\lvert y - \rho z \rvert^2/(2 s^2)}$, và chia cho mật độ của $\gamma_n$, ta được
$$ \begin{aligned} U_\rho f(z) &= \mathbb{E}\big[ f(G) \, K_\rho(z, G) \big] , \\ K_\rho(z, y) &= s^{-n} \exp\Big( - \frac{\rho^2 \lvert z \rvert^2 - 2 \rho \langle z, y \rangle + \rho^2 \lvert y \rvert^2}{2 s^2} \Big) . \end{aligned} $$ {#eq:gsip-mehler}
Với $\lvert z \rvert \le R$, ta có $2 \rho \langle z, y \rangle - \rho^2 \lvert y \rvert^2 \le 2 \lvert \rho \rvert R \lvert y \rvert - \rho^2 \lvert y \rvert^2 \le R^2$, nên $K_\rho(z, y) \le s^{-n} e^{R^2/(2 s^2)}$ với mọi $y$. Do đó trung bình trong @eq:gsip-mehler hội tụ tại mọi $z$, và nó chỉ phụ thuộc vào lớp của $f$. Mỗi đạo hàm riêng $\partial_z^\beta K_\rho(z, y)$ là $K_\rho(z, y)$ nhân với một đa thức theo $z$ và $y$. Với $\lvert z \rvert \le R$ và $\rho \ne 0$, đạo hàm này không vượt quá một hằng số nhân với $(1 + \lvert y \rvert)^{\lvert \beta \rvert} e^{\lvert \rho \rvert R \lvert y \rvert/s^2 - \rho^2 \lvert y \rvert^2/(2 s^2)}$, một hàm bị chặn theo $y$. Với $\rho = 0$, nhân $K_\rho$ bằng $1$. Vậy $\lvert f(y) \rvert$ nhân với một hằng số trội mọi đạo hàm trên hình cầu. Phép lấy đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative), lần lượt theo từng tọa độ, cho mọi đạo hàm riêng, và định lý hội tụ bị trội chỉ ra rằng chúng liên tục.
:::

Nhân $K_\rho$ của @eq:gsip-mehler đối xứng theo $z$ và $y$, và điều này lại cho phần 2. Nhân này mang tên Mehler [@mehler1866].

::: example ex:gsip-halfspace (Một nửa không gian dưới tác động của nhiễu)
Cho $\theta \in \mathbb{R}$ và $f(z) = \mathbf{1}\{z_1 \le \theta\}$, hàm chỉ thị của một nửa không gian. Với $\lvert \rho \rvert < 1$,
$$ U_\rho f(z) = \Pr[\rho z_1 + s W_1 \le \theta] = \Phi\Big( \frac{\theta - \rho z_1}{\sqrt{1 - \rho^2}} \Big) . $$
Đây là một hàm trơn theo $z_1$, có giá trị nằm ngặt giữa $0$ và $1$. Khi $\rho \to 1$, hàm này dần tới $f(z)$ tại mỗi $z$ có $z_1 \ne \theta$, và dần tới $\frac{1}{2}$ trên biên. @fig:gsip-smoothing cho thấy hàm này với $\theta = 0$. @exr:gsip-halfspace-stab tìm độ ổn định với nhiễu của nó.
:::

::: figure fig:gsip-smoothing {fig=d9-gsip-smoothing width=0.75}
Hàm chỉ thị $\mathbf{1}\{z \le 0\}$ trên đường thẳng và các hàm $U_\rho \mathbf{1}\{z \le 0\} = \Phi(-\rho z/\sqrt{1 - \rho^2})$ với $\rho = 0.5$, $0.8$ và $0.95$. Nhiễu càng nhiều thì $\rho$ càng nhỏ và đường cong càng phẳng.
:::

## Một lớp trù mật

Nhiều chứng minh trong chương này trước tiên xét các hàm liên tục bị chặn, rồi chuyển sang toàn bộ $L^p(\gamma_n)$. Bước chuyển này dùng bổ đề sau.

::: lemma lem:gsip-dense (Các hàm liên tục trù mật) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Cho $1 \le p < \infty$. Các hàm liên tục có giá compact trù mật trong $L^p(\gamma_n)$. Các hàm liên tục bị chặn cũng vậy.
:::

::: proof
Cho $f \in L^p(\gamma_n)$ và $\varepsilon > 0$. Với $R > 0$, đặt $f_R = f \cdot \mathbf{1}\{\lvert f \rvert \le R, \ \lvert z \rvert \le R\}$. Khi đó $\lvert f - f_R \rvert^p \le \lvert f \rvert^p$, và $f_R \to f$ tại mỗi điểm khi $R \to \infty$. Theo định lý hội tụ bị trội, có một $R$ với $\lVert f - f_R \rVert_p < \varepsilon/2$. Hàm $f_R$ bị chặn bởi $R$ và bằng $0$ ở ngoài hình cầu bán kính $R$, nên nó thuộc $L^p(\mathbb{R}^n)$ đối với độ đo Lebesgue $m$. Theo phần 2 của @thm:lsp-dense, có một hàm liên tục $g$ có giá compact với $\int \lvert g - f_R \rvert^p \, dm < (2 \pi)^{n/2} (\varepsilon/2)^p$. Mật độ của $\gamma_n$ không vượt quá $(2 \pi)^{-n/2}$, nên $\lVert g - f_R \rVert_p < \varepsilon/2$ trong $L^p(\gamma_n)$. Bất đẳng thức Minkowski (@thm:lsp-minkowski) cho $\lVert f - g \rVert_p < \varepsilon$. Một hàm liên tục có giá compact thì bị chặn.
:::

::: check chk:gsip-space

1. Tính $U_\rho f$ với $f(z) = z_1$ và với $f(z) = \lvert z \rvert^2$ trên $\mathbb{R}^n$.
2. Vì sao khẳng định thứ hai của phần 4 trong @prop:gsip-noise cần $\lvert \rho \rvert < 1$?
3. Cho $(G, G')$ tương quan với hệ số $\rho$ trong $\mathbb{R}^1$. Tìm $\mathbb{E}[(G - G')^2]$.
:::
