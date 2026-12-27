---
title: "Định lý Krein"
source: content/N24-integral-equations/09-wiener-hopf/04-whop-krein.md
source_hash: "bbe5bfce"
translator: agent
reviewed_by: ""
---

Nếu $\kappa = 0$, các nhân tử giải được phương trình trên nửa đường thẳng. Với các giá trị $\kappa$ khác, có các hằng số tự do hoặc các điều kiện đối với vế phải, như trong Chương 8. Mục này đếm chúng, và đếm cùng một lúc cho mọi không gian $L^p(0, \infty)$ với $1 \le p \le \infty$.

## Tích của các toán tử Wiener-Hopf

Với $\tau = \alpha + \hat f$ thuộc $\mathcal{W}$, đặt
$$ W_\tau u(x) = \alpha u(x) + \int_0^\infty f(x - y) \, u(y) \, dy , \qquad x > 0 . $$ {#eq:whop-general-operator}
Khi đó $\lVert W_\tau u \rVert_p \le \lVert \tau \rVert \lVert u \rVert_p$ như trước. Trên cả đường thẳng, ta có $C_{\sigma\tau} = C_\sigma C_\tau$. Trên nửa đường thẳng, nói chung quy tắc này sai: trong tích $W_\sigma W_\tau$, hàm $C_\tau u$ bị cắt tại 0 trước khi $C_\sigma$ tác động lên nó.

::: lemma lem:whop-product (Quy tắc cho tích) {lean="none: dựa trên eq:whop-general-operator"}
Cho $\sigma, \tau \in \mathcal{W}$ và $1 \le p \le \infty$. Nếu $\sigma \in \mathcal{W}_-$ hoặc $\tau \in \mathcal{W}_+$, thì $W_{\sigma\tau} = W_\sigma W_\tau$ trên $L^p(0, \infty)$.
:::

::: proof
Gọi $E \colon L^p(0, \infty) \to L^p(\mathbb{R})$ là phép mở rộng bằng 0, gọi $R$ là phép thu hẹp lên $(0, \infty)$, và gọi $Q$ là phép nhân với hàm chỉ thị của $(-\infty, 0)$. Khi đó $W_\sigma = R C_\sigma E$, và $ER + Q = I$ trên $L^p(\mathbb{R})$. Vậy
$$ W_{\sigma\tau} = R C_\sigma C_\tau E = R C_\sigma (ER + Q) C_\tau E = W_\sigma W_\tau + R C_\sigma Q C_\tau E . $$ {#eq:whop-defect}
Nếu $\tau \in \mathcal{W}_+$, thì $C_\tau E u$ bằng 0 trên $(-\infty, 0)$, vì tích chập của hai hàm trên $(0, \infty)$ bằng 0 ở đó. Vậy $Q C_\tau E = 0$. Nếu $\sigma \in \mathcal{W}_-$, thì $C_\sigma$ biến một hàm bằng 0 trên $(0, \infty)$ thành một hàm cũng bằng 0 trên $(0, \infty)$. Vậy $R C_\sigma Q = 0$.
:::

Nếu $\sigma_+$ và $\frac{1}{\sigma_+}$ thuộc $\mathcal{W}_+$, thì bổ đề cho $W_{1/\sigma_+} W_{\sigma_+} = W_{\sigma_+} W_{1/\sigma_+} = I$. Điều tương tự đúng với $\sigma_-$. Vậy các toán tử ứng với hai nhân tử là khả nghịch, và thứ tự trong $W_\sigma = W_{\sigma_-} W_{\sigma_+}$ là quan trọng.

Ta cũng cần toán tử chuyển vị. Với $u \in L^p(0, \infty)$ và $w \in L^q(0, \infty)$, trong đó $\frac1p + \frac1q = 1$, định lý Fubini cho
$$ \int_0^\infty (W_\tau u) \, w \, dx = \int_0^\infty u \, (W_{\tilde\tau} w) \, dx , \qquad \tilde\tau(\omega) = \tau(-\omega) . $$ {#eq:whop-transpose}

## Các lũy thừa của t

Đặt $S = W_t$ và $S' = W_{1/t}$ với hàm $t = \frac{\omega - i}{\omega + i}$. Từ $t = 1 - \frac{2i}{\omega + i}$, $\frac1t = 1 + \frac{2i}{\omega - i}$ và @eq:whop-two-transforms, ta được
$$ S u(x) = u(x) - 2 \int_0^x e^{-(x - y)} \, u(y) \, dy , \qquad S' u(x) = u(x) - 2 \int_x^\infty e^{x - y} \, u(y) \, dy . $$ {#eq:whop-shifts}
Ở đây $t \in \mathcal{W}_+$ và $\frac1t \in \mathcal{W}_-$. Vậy $S^n = W_{t^n}$ và $S'^n = W_{t^{-n}}$ theo @lem:whop-product. Với $n \ge 1$, đặt
$$ N_n = \{ P(x) \, e^{-x} : P \text{ là một đa thức bậc nhỏ hơn } n \} , $$ {#eq:whop-null-space}
một không gian con có số chiều $n$ của mọi $L^p(0, \infty)$.

::: lemma lem:whop-shifts (Các toán tử S và S') {lean="none: dựa trên eq:whop-shifts"}
Cho $1 \le p \le \infty$ và $n \ge 1$. Trên $L^p(0, \infty)$, các khẳng định sau đúng.

1. Ta có $S'^n S^n = I$. Vậy $S^n$ là đơn ánh, và $S'^n$ là toàn ánh.
2. Hạt nhân của $S'^n$ là $N_n$.
3. Ảnh của $S^n$ là tập mọi $g$ với $\int_0^\infty g(y) \, y^j e^{-y} \, dy = 0$ khi $0 \le j < n$. Với $g$ như vậy, nghiệm của $S^n u = g$ là $u = S'^n g$.
:::

::: proof
*Phần 1.* Đây là @lem:whop-product với $\sigma = t^{-n} \in \mathcal{W}_-$ và $\tau = t^n$.

*Phần 2.* Trước hết cho $n = 1$. Nếu $S'u = 0$, thì $u(x) = 2e^x \int_x^\infty e^{-y} u(y) \, dy$. Vậy $u$ liên tục, do đó khả vi, và $u' = u - 2u = -u$. Từ đó $u = ce^{-x}$, và các hàm này thỏa mãn $S'u = 0$. Bây giờ
$$ S'(x^j e^{-x}) = x^j e^{-x} - 2e^x \int_x^\infty y^j e^{-2y} \, dy . $$
Tích phân từng phần cho $\int_x^\infty y^j e^{-2y} \, dy = e^{-2x} \big( \frac12 x^j + P(x) \big)$ với một đa thức $P$ có bậc nhỏ hơn $j$. Vậy $S'$ biến $N_n$ vào $N_{n-1}$, trong đó $N_0 = \{0\}$. Hạt nhân của $S'$ trên $N_n$ có số chiều 1, nên ảnh có số chiều $n - 1$, và $S' N_n = N_{n-1}$. Từ đó suy ra $S'^n N_n = \{0\}$. Ngược lại, cho $S'^n u = 0$ với $n \ge 2$. Theo giả thiết quy nạp, $S'u \in N_{n-1}$, nên $S'u = S'w$ với một $w \in N_n$. Khi đó $u - w \in N_1$, và $u \in N_n$.

*Phần 3.* Cho $g = S^n u$ và $w \in N_n$. Theo @eq:whop-transpose, toán tử chuyển vị của $S$ là $S'$, nên $\int g w \, dx = \int u \, (S'^n w) \, dx = 0$. Đây là các điều kiện. Ngược lại, giả sử $g$ thỏa mãn các điều kiện này, và đặt $h = g - S^n S'^n g$. Khi đó $S'^n h = S'^n g - S'^n g = 0$ theo phần 1, nên $h \in N_n$. Hàm $h$ cũng thỏa mãn các điều kiện, vì $g$ và $S^n S'^n g$ thỏa mãn chúng. Với $\bar h \in N_n$, ta được $\int |h|^2 \, dx = 0$. Vậy $h = 0$ và $g = S^n (S'^n g)$.
:::

Toán tử $S$ giống như toán tử dịch phải trên các dãy, và $S'$ giống như toán tử dịch trái. Trong @sec:tplz-toeplitz, các toán tử có ký hiệu $z$ và $z^{-1}$ trên không gian Hardy chính là các toán tử dịch này.

## Định lý

Kết quả tiếp theo là **định lý Krein trên nửa đường thẳng**. Định lý này mạnh hơn một phép đếm số chiều, vì mọi hàm trong đó đều như nhau với mọi $p$.

::: theorem thm:whop-krein (Định lý Krein trên nửa đường thẳng) {lean="none: dựa trên thm:whop-factorization"}
Giả sử $\sigma = 1 - \hat k$ với $k \in L^1(\mathbb{R})$ không có không điểm trên $\mathbb{R}$. Gọi $\kappa$ là số vòng quấn của $\sigma$, gọi $\sigma = \sigma_- t^\kappa \sigma_+$ là phân tích @eq:whop-general-factorization, và cho $1 \le p \le \infty$. Xét $W_\sigma$ trên $L^p(0, \infty)$.

1. Nếu $\kappa = 0$, thì $W_\sigma$ là song ánh, và $W_\sigma^{-1} = W_{1/\sigma_+} W_{1/\sigma_-}$.
2. Nếu $\kappa < 0$, thì $W_\sigma$ là toàn ánh. Hạt nhân của toán tử này là $W_{1/\sigma_+} N_{|\kappa|}$. Hạt nhân có số chiều $|\kappa|$, và các hàm trong đó thuộc $L^1 \cap L^\infty$.
3. Nếu $\kappa > 0$, thì $W_\sigma$ là đơn ánh. Phương trình $W_\sigma u = g$ có nghiệm khi và chỉ khi
$$ \int_0^\infty g(x) \, w_j(x) \, dx = 0 \qquad (0 \le j < \kappa) , \qquad w_j = W_\tau (x^j e^{-x}) , \quad \tau(\omega) = \frac{1}{\sigma_-(-\omega)} . $$ {#eq:whop-conditions}
Các hàm $w_j$ độc lập tuyến tính và thuộc $L^1 \cap L^\infty$. Nghiệm là $u = W_{1/\sigma_+} S'^\kappa W_{1/\sigma_-} g$.

Trong mọi trường hợp, $W_\sigma$ là một toán tử Fredholm, và chỉ số của toán tử này là $-\kappa$ với mỗi $p$.
:::

::: proof
Kế hoạch có bốn bước. Thứ nhất, phân tích của $\sigma$ cho một phân tích của $W_\sigma$ thành ba toán tử, trong đó hai toán tử khả nghịch. Thứ hai, toán tử ở giữa là $S^\kappa$ hoặc $S'^{|\kappa|}$, và ta biết hạt nhân và ảnh của nó. Thứ ba, ta chuyển hạt nhân và ảnh này sang $W_\sigma$. Thứ tư, một phép chuyển vị đưa các điều kiện về dạng các tích phân của $g$.

*Bước 1.* Vì $\sigma_+ \in \mathcal{W}_+$ và $\sigma_- \in \mathcal{W}_-$, @lem:whop-product cho
$$ W_\sigma = W_{\sigma_- t^\kappa} W_{\sigma_+} = W_{\sigma_-} W_{t^\kappa} W_{\sigma_+} . $$ {#eq:whop-three-factors}
Các toán tử $W_{\sigma_-}$ và $W_{\sigma_+}$ khả nghịch, với các nghịch đảo $W_{1/\sigma_-}$ và $W_{1/\sigma_+}$.

*Bước 2.* Với $\kappa = 0$, nhân tử ở giữa là $I$, và phần 1 được chứng minh. Với $\kappa < 0$, nhân tử đó là $S'^{|\kappa|}$, một toàn ánh có hạt nhân $N_{|\kappa|}$ (@lem:whop-shifts). Với $\kappa > 0$, nhân tử đó là $S^\kappa$, một đơn ánh.

*Bước 3.* Cho $\kappa < 0$. Khi đó $W_\sigma$ là toàn ánh, vì là tích của các toàn ánh. Ta có $W_\sigma u = 0$ khi và chỉ khi $W_{\sigma_+} u \in N_{|\kappa|}$, tức là $u \in W_{1/\sigma_+} N_{|\kappa|}$. Toán tử $W_{1/\sigma_+}$ là đơn ánh, biến $L^1$ vào $L^1$ và biến $L^\infty$ vào $L^\infty$. Từ đó suy ra số chiều, và các hàm thuộc cả hai không gian.

*Bước 4.* Cho $\kappa > 0$. Khi đó $W_\sigma$ là đơn ánh, vì là tích của các đơn ánh. Phương trình $W_\sigma u = g$ có nghĩa là $S^\kappa W_{\sigma_+} u = W_{1/\sigma_-} g$. Theo phần 3 của @lem:whop-shifts, phương trình này có nghiệm khi và chỉ khi
$$ \int_0^\infty (W_{1/\sigma_-} g)(x) \, x^j e^{-x} \, dx = 0 \qquad (0 \le j < \kappa) , $$
và khi đó $W_{\sigma_+} u = S'^\kappa W_{1/\sigma_-} g$. Theo @eq:whop-transpose, các tích phân này là $\int g w_j \, dx$. Ở đây $\tau \in \mathcal{W}_+$, và nghịch đảo của $\tau$ cũng thuộc $\mathcal{W}_+$, nên $W_\tau$ khả nghịch trên $L^1$ và trên $L^\infty$. Vậy các $w_j$ độc lập tuyến tính và thuộc $L^1 \cap L^\infty$.

Theo bất đẳng thức Hölder, $g \mapsto \int g w_j \, dx$ là một phiếm hàm bị chặn trên $L^p$ với mỗi $p$. Vậy với $\kappa > 0$, ảnh là đóng và có đối chiều $\kappa$. Trong mọi trường hợp, số chiều của hạt nhân trừ đi đối chiều của ảnh bằng $-\kappa$ (@def:fred-operator, @def:fred-index).
:::

::: remark rem:whop-index-sign (Dấu của chỉ số)
Chỉ số của $W_\sigma$ là *trừ* số vòng quấn của $\sigma$. Toán tử $S$ cho thấy vì sao: $t$ có số vòng quấn 1, còn $S$ là đơn ánh với một điều kiện. Toán tử Toeplitz có ký hiệu $z$ trong @sec:tplz-toeplitz cũng có các tính chất này, và Chương 11 tìm thấy cùng dấu ấy cho mọi toán tử Toeplitz. Trong @sec:rhpr-dominant, chỉ số của $aI + bS$ lại mang dấu *cộng*: nó bằng chỉ số của hệ số $\frac{a - b}{a + b}$. Lý do là cách chọn thương này. Với $\frac{a + b}{a - b}$, dấu ở đó cũng sẽ là trừ.
:::

Các hàm cơ sở và các hàm $w_j$ có dạng đơn giản khi $\sigma = t^\kappa$, vì cả hai nhân tử đều bằng 1. @fig:whop-krein cho thấy các hàm này.

::: figure fig:whop-krein {fig=n24-whop-krein width=0.95}
Nội dung của @thm:whop-krein khi $\sigma = t^\kappa$. Bên trái phần giữa: các hàm trong một cơ sở của hạt nhân, với $\kappa = -2$ và $\kappa = -1$. Ở giữa, với $\kappa = 0$, toán tử là song ánh. Bên phải phần giữa: các hàm $w_j$ của các điều kiện $\int g w_j \, dx = 0$, với $\kappa = 1$ và $\kappa = 2$.
:::

::: example ex:whop-mobius (Một điều kiện và một hằng số tự do)
*Ký hiệu $\frac{\omega - i}{\omega + i}$.* Ở đây $k(x) = 2e^{-x}$ với $x > 0$ và $k(x) = 0$ với $x < 0$. Số vòng quấn là $\kappa = 1$, và phương trình $W_\sigma u = g$ là
$$ u(x) - 2 \int_0^x e^{-(x - y)} \, u(y) \, dy = g(x) . $$
Đây là một phương trình Volterra, nên phương trình có đúng một nghiệm $u$ khả tích trên mỗi khoảng bị chặn. Nhưng nghiệm $u$ này chỉ thuộc $L^p(0, \infty)$ nếu $\int_0^\infty g(y) e^{-y} \, dy = 0$. Với $g = (1 - 2x)e^{-x}$, tích phân là $\frac12 - \frac12 = 0$, và $u = e^{-x}$. Với $g = e^{-x}$, tích phân là $\frac12$. Nghiệm của phương trình Volterra là $u = e^{-x} + 2 \int_0^x e^{x - y} e^{-y} \, dy = e^x$, và nghiệm này không thuộc $L^p(0, \infty)$ nào.

*Ký hiệu $\frac{\omega + i}{\omega - i}$.* Bây giờ $k(x) = 0$ với $x > 0$ và $k(x) = 2e^x$ với $x < 0$, và $\kappa = -1$. Phương trình là
$$ u(x) - 2 \int_x^\infty e^{x - y} \, u(y) \, dy = g(x) . $$
Phương trình thuần nhất có nghiệm $e^{-x}$. Với $g = e^{-x}$, một nghiệm là $Sg = (1 - 2x)e^{-x}$ theo phần 1 của @lem:whop-shifts, và mọi nghiệm đều có dạng $u = (1 - 2x)e^{-x} + ce^{-x}$.
:::

## Nhân giải

Với $\kappa = 0$, ta viết nghịch đảo của các nhân tử bằng các hàm trên $(0, \infty)$:
$$ \frac{1}{\sigma_+(\omega)} = 1 + \int_0^\infty \gamma_+(x) \, e^{i\omega x} \, dx , \qquad \frac{1}{\sigma_-(\omega)} = 1 + \int_0^\infty \gamma_-(x) \, e^{-i\omega x} \, dx . $$ {#eq:whop-gamma}
Ta đặt $\gamma_+(x) = \gamma_-(x) = 0$ với $x < 0$. Với một nhân chẵn, $\gamma_- = \gamma_+$ theo @cor:whop-even.

::: corollary cor:whop-resolvent (Nhân giải) {lean="none: dựa trên thm:whop-krein"}
Cho $\kappa = 0$. Nghiệm của $W_\sigma u = g$ trong $L^p(0, \infty)$ là $u(x) = g(x) + \int_0^\infty r(x, y) \, g(y) \, dy$ với
$$ r(x, y) = \gamma_+(x - y) + \gamma_-(y - x) + \int_0^{\min(x, y)} \gamma_+(x - z) \, \gamma_-(y - z) \, dz . $$ {#eq:whop-resolvent}
:::

::: proof
Theo @thm:whop-krein, $u = W_{1/\sigma_+} v$ với $v = W_{1/\sigma_-} g$. Hai hàm này là
$$ v(z) = g(z) + \int_z^\infty \gamma_-(y - z) \, g(y) \, dy , \qquad u(x) = v(x) + \int_0^x \gamma_+(x - z) \, v(z) \, dz . $$
Thay công thức thứ nhất vào công thức thứ hai. Theo định lý Fubini, tích phân kép là $\int_0^\infty g(y) \int_0^{\min(x, y)} \gamma_+(x - z) \gamma_-(y - z) \, dz \, dy$. Định lý Fubini áp dụng được với hầu khắp $x$, vì cùng các công thức ấy với $|\gamma_+|$, $|\gamma_-|$ và $|g|$ cho một hàm thuộc $L^p$.
:::

Trên cả đường thẳng, nhân giải chỉ phụ thuộc vào $x - y$. Ở đây, số hạng thứ ba còn phụ thuộc vào khoảng cách từ các điểm đến mép.

Với vế phải 1, các nhân tử cho câu trả lời mà không cần đến nhân $r$. Kết quả này giải thích giá trị tại mép trong @sec:whop-opening.

::: proposition prop:whop-constant (Vế phải 1) {lean="none: dựa trên thm:whop-krein"}
Cho $\kappa = 0$. Nghiệm của $W_\sigma u = 1$ trong $L^\infty(0, \infty)$ là
$$ u(x) = \frac{1}{\sigma_-(0)} \Big( 1 + \int_0^x \gamma_+(y) \, dy \Big) . $$ {#eq:whop-constant}
Nghiệm này liên tục, có giá trị $\frac{1}{\sigma_-(0)}$ tại 0 và có giới hạn $\frac{1}{\sigma(0)}$ tại $\infty$. Nếu $k$ là hàm thực và chẵn, thì $u(0) = \frac{1}{\sqrt{\sigma(0)}}$.
:::

::: proof
Hàm $W_{1/\sigma_-} 1 = 1 + \int_0^\infty \gamma_-(s) \, ds = \frac{1}{\sigma_-(0)}$ là hằng số. Áp dụng $W_{1/\sigma_+}$ để được @eq:whop-constant. Giới hạn là $\frac{1}{\sigma_-(0)} \cdot \frac{1}{\sigma_+(0)}$. Khẳng định cuối là @cor:whop-even.
:::

Với $k(x) = \lambda e^{-|x|}$ và $\lambda < \frac12$, ta có $\sigma(0) = 1 - 2\lambda = b^2$. Vậy $u(0) = \frac1b$ và $u(\infty) = \frac{1}{b^2}$, như trong @eq:whop-opening-solution.

::: check chk:whop-krein
1. Cho $\sigma(\omega) = \frac{\omega - 2i}{\omega + i}$. Tìm $\kappa$ và điều kiện đối với $g$.
2. Phương trình $W_\sigma u = 0$ có bao nhiêu nghiệm trong $L^2(0, \infty)$ khi $\sigma = t^{-2}$? Nêu một cơ sở.
3. Cho $\kappa = 0$ và $g \in L^1 \cap L^\infty$. Vì sao nghiệm trong $L^1(0, \infty)$ là cùng một hàm với nghiệm trong $L^\infty(0, \infty)$?
:::
