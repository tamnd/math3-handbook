---
title: "Một đánh giá với hai trọng"
source: content/N15-several-complex-variables/12-ohsawa-takegoshi/04-otex-two-weights.md
source_hash: "7cbcf8fb"
translator: agent
reviewed_by: ""
---

Định lý Hörmander có một trọng. Bây giờ ta chứng minh một đánh giá có thêm một hàm thứ hai $\psi$. Hàm này không nhất thiết đa điều hòa dưới. Chỉ có độ lớn của $\bar\partial \psi$ là quan trọng, được đo bằng dạng Levi của trọng thứ nhất như trong @eq:dbar-levi-norm.

Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở. Trong mục này, $\psi$ là một hàm thực liên tục, bị chặn trên $\Omega$, có các đạo hàm $\bar\partial_j \psi$ theo nghĩa phân bố là các hàm bị chặn địa phương. Một ví dụ là $\psi = g_T(t)$ với hàm $g_T$ của @lem:otex-tail và một hàm trơn $t > t_0 > 0$ trên $\Omega$, nếu tập $\{ t = T \}$ có độ đo 0. Ta thấy điều này khi thay $g_T$ bằng các hàm đã làm trơn $\gamma_\varepsilon$. Các hàm này hội tụ đều đến $g_T$ trên $[t_0, \infty)$. Trên tập đó, các đạo hàm của chúng bị chặn bởi một số chung và hội tụ đến $g_T'$ tại mọi điểm khác $T$. Vậy qua giới hạn, $\bar\partial \psi = g_T'(t) \, \bar\partial t$ hầu khắp nơi.

::: lemma lem:otex-product (Quy tắc tích) {lean="none: thư viện không có bổ đề này"}
Cho $\psi$ là một hàm như trên. Cho $u \in L^2_{\mathrm{loc}}(\Omega)$ có các đạo hàm $\bar\partial_j u = \alpha_j \in L^2_{\mathrm{loc}}(\Omega)$ theo nghĩa phân bố. Khi đó
$$ \bar\partial_j (u e^\psi) = e^\psi \bigl( \alpha_j + u \, \bar\partial_j \psi \bigr) , \qquad j = 1, \ldots, n . $$ {#eq:otex-product}
:::

::: proof
Cho $\beta \in C^\infty_c(\Omega)$, và gọi $\psi_\varepsilon = \psi * \kappa_\varepsilon$ là các hàm đã làm trơn. Với $\varepsilon$ đủ nhỏ, các hàm này trơn ở gần giá của $\beta$. Vậy $e^{\psi_\varepsilon} \beta$ là một hàm thử, và phương trình đối với $u$ cho ta
$$ \int_\Omega u \, e^{\psi_\varepsilon} \, \bar\partial_j \beta \, d\lambda = - \int_\Omega e^{\psi_\varepsilon} \bigl( \alpha_j + u \, \bar\partial_j \psi_\varepsilon \bigr) \beta \, d\lambda . $$
Trên giá của $\beta$, ta có $\psi_\varepsilon \to \psi$ đều. Cũng trên giá này, $\bar\partial_j \psi_\varepsilon = (\bar\partial_j \psi) * \kappa_\varepsilon$ hội tụ đến $\bar\partial_j \psi$ trong $L^2$, theo @prop:lsp-mollify. Vậy ta có thể cho $\varepsilon \to 0$ ở cả hai vế.
:::

::: theorem thm:otex-two-weight (Đánh giá với hai trọng) {lean="none: thư viện không có định lý này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở giả lồi, và cho $\varphi \in C^\infty(\Omega)$ là một hàm thực có dạng Levi xác định dương tại mỗi điểm. Cho $\psi$ là một hàm như trên, thỏa mãn $\lvert \bar\partial \psi \rvert_\varphi^2 < 1$ hầu khắp nơi. Cho $\alpha$ là một dạng kiểu $(0, 1)$ có hệ số đo được sao cho

- ta có $\int_\Omega \lvert \alpha \rvert_\varphi^2 \, e^{2\psi - \varphi} \, d\lambda < \infty$, và $\bar\partial \alpha = 0$ theo nghĩa phân bố;
- ta có $\bar\partial \psi = 0$ tại hầu hết mọi điểm có $\alpha \ne 0$.

Khi đó tồn tại $u \in L^2(\Omega, \varphi)$ sao cho $\bar\partial u = \alpha$ và
$$ \int_\Omega \lvert u \rvert^2 \bigl( 1 - \lvert \bar\partial \psi \rvert_\varphi^2 \bigr) e^{2\psi - \varphi} \, d\lambda \le \int_\Omega \lvert \alpha \rvert_\varphi^2 \, e^{2\psi - \varphi} \, d\lambda . $$ {#eq:otex-two-weight}
:::

Với $\psi = 0$, đây là @thm:dbar-hormander. Kế hoạch là lấy một nghiệm $u$ có chuẩn nhỏ nhất đối với một trọng, rồi nhận thấy rằng $u e^\psi$ có chuẩn nhỏ nhất đối với một trọng khác. Khi đó cận của Hörmander đúng cho $u e^\psi$ và đạo hàm của chính hàm này.

::: proof
*Một nghiệm.* Gọi $M$ là vế phải của @eq:otex-two-weight. Vì $\psi$ bị chặn nên $\int_\Omega \lvert \alpha \rvert_\varphi^2 e^{-\varphi} \, d\lambda < \infty$. Theo @thm:dbar-hormander, phương trình $\bar\partial u = \alpha$ có một nghiệm trong $L^2(\Omega, \varphi)$. Các không gian $L^2(\Omega, \varphi)$ và $L^2(\Omega, \varphi - \psi)$ gồm cùng các hàm, cũng vì $\psi$ bị chặn. Gọi $u$ là nghiệm có chuẩn nhỏ nhất đối với trọng $\varphi - \psi$ (@def:dbar-minimal). Vậy
$$ \int_\Omega \overline{w} \, u \, e^{\psi - \varphi} \, d\lambda = 0 \qquad \text{với mọi } w \in \mathcal{O}(\Omega) \cap L^2(\Omega, \varphi) . $$ {#eq:otex-orthogonal}

*Hàm mới.* Đặt $v = u e^\psi \in L^2(\Omega, \varphi)$. Theo @eq:otex-orthogonal, trong $L^2(\Omega, \varphi)$ hàm $v$ trực giao với mọi hàm chỉnh hình của không gian này. Theo @lem:otex-product, $\bar\partial v = \beta$ với $\beta = e^\psi (\alpha + u \, \bar\partial \psi)$. Vậy $v$ là nghiệm có chuẩn nhỏ nhất của $\bar\partial v = \beta$ đối với trọng $\varphi$, và $\bar\partial \beta = 0$ vì $\beta$ là một đạo hàm.

*Độ lớn của đạo hàm.* Tại hầu hết mọi điểm, ta có $\alpha = 0$ hoặc $\bar\partial \psi = 0$. Vậy
$$ \lvert \beta \rvert_\varphi^2 = e^{2\psi} \bigl( \lvert \alpha \rvert_\varphi^2 + \lvert u \rvert^2 \, \lvert \bar\partial \psi \rvert_\varphi^2 \bigr) $$
hầu khắp nơi. Vì $\lvert \bar\partial \psi \rvert_\varphi^2 < 1$ nên
$$ N = \int_\Omega \lvert u \rvert^2 \, \lvert \bar\partial \psi \rvert_\varphi^2 \, e^{2\psi - \varphi} \, d\lambda \le \int_\Omega \lvert u \rvert^2 e^{2\psi - \varphi} \, d\lambda < \infty , $$
và $\int_\Omega \lvert \beta \rvert_\varphi^2 e^{-\varphi} \, d\lambda = M + N$ hữu hạn.

*Cận của Hörmander.* Theo @thm:dbar-hormander, có một nghiệm của $\bar\partial v = \beta$ với bình phương chuẩn không vượt quá $M + N$ trong $L^2(\Omega, \varphi)$. Nghiệm có chuẩn nhỏ nhất là $v$, nên
$$ \int_\Omega \lvert u \rvert^2 e^{2 \psi - \varphi} \, d\lambda = \int_\Omega \lvert v \rvert^2 e^{-\varphi} \, d\lambda \le M + N . $$
Trừ đi số hữu hạn $N$ ở hai vế, ta được @eq:otex-two-weight.
:::

Cái ta thu được là một thừa số tùy chọn $e^{2\psi}$ trong cả hai tích phân. Nếu $\psi$ lớn ở một nơi thì $u$ nhỏ ở nơi đó. Cái giá phải trả là thừa số $1 - \lvert \bar\partial \psi \rvert_\varphi^2$, và @lem:otex-ode cho biết cách trả cái giá này: thừa số đó và các trọng khử nhau.

::: example ex:otex-two-weight (Trường hợp một biến)
Cho $n = 1$. Khi đó $\lvert \bar\partial \psi \rvert_\varphi^2 = \lvert \psi_{\bar z} \rvert^2 / \varphi_{z \bar z}$. Cho $\varphi = -\log(1 - \lvert z \rvert^2)$ trên $\Delta$. Hàm này có $\varphi_{z \bar z} = (1 - \lvert z \rvert^2)^{-2}$. Với $0 < \delta < 1$ và $0 < \varrho < 1$, lấy $\psi = \delta \min(\varphi, -\log(1 - \varrho^2))$. Hàm $\psi$ bị chặn, và $\lvert \bar\partial \psi \rvert_\varphi^2 = \delta^2 \lvert z \rvert^2 < \delta^2$ với $\lvert z \rvert < \varrho$. Nếu $\alpha = 0$ với $\lvert z \rvert < \varrho$ thì ta được một nghiệm thỏa mãn
$$ (1 - \delta^2) \int_\Delta \lvert u \rvert^2 e^{2 \psi - \varphi} \, d\lambda \le \int_\Delta \lvert \alpha \rvert^2 (1 - \lvert z \rvert^2)^2 \, e^{2\psi - \varphi} \, d\lambda . $$
Trong đĩa $\lvert z \rvert < \varrho$, trọng là $e^{(2\delta - 1)\varphi} = (1 - \lvert z \rvert^2)^{1 - 2\delta}$. Trên phần còn lại của $\Delta$, trọng là $(1 - \varrho^2)^{-2\delta} (1 - \lvert z \rvert^2)$.
:::

::: check chk:otex-two-weights
1. Chứng minh dùng tính bị chặn của $\psi$ ở đâu? Nêu hai chỗ.
2. Trong bước về độ lớn của $\beta$, điều gì sai nếu $\bar\partial \psi \ne 0$ tại những điểm có $\alpha \ne 0$?
3. Cho $\alpha = \bar\partial \chi$ với $\chi \in C^\infty_c(\Omega)$. Hãy biểu diễn nghiệm có chuẩn nhỏ nhất $u$ của $\bar\partial u = \alpha$ trong $L^2(\Omega, \varphi)$ qua $\chi$ và phép chiếu lên các hàm chỉnh hình.
:::
