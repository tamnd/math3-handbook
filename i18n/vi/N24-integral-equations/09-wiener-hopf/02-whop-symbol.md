---
title: "Ký hiệu"
source: content/N24-integral-equations/09-wiener-hopf/02-whop-symbol.md
source_hash: "c2b1fcdd"
translator: agent
reviewed_by: ""
---

Trong chương này, với một hàm $f \in L^1(\mathbb{R})$, ta viết
$$ \hat f(\omega) = \int_{-\infty}^\infty f(x) \, e^{i\omega x} \, dx , \qquad \omega \in \mathbb{R} . $$ {#eq:whop-transform}

::: remark rem:whop-transform (Biến đổi của chương này và biến đổi của N8)
Trong N8, biến đổi là $\int f(x) e^{-2\pi i x \xi} \, dx$. Biến đổi đó nhận giá trị $\hat f(\omega)$ của @eq:whop-transform tại $\xi = -\frac{\omega}{2\pi}$. Vậy mỗi kết quả của N8 đều đúng ở đây sau phép đổi biến này:

- hàm $\hat f$ liên tục, $|\hat f(\omega)| \le \lVert f \rVert_1$, và $\hat f(\omega) \to 0$ khi $\omega \to \pm\infty$ (@thm:ftr-riemann-lebesgue);
- ta có $\widehat{f * g} = \hat f \, \hat g$ (@thm:ftr-convolution), và $\hat f = 0$ chỉ khi $f = 0$ hầu khắp nơi (@cor:ftr-injective);
- nếu $\hat f \in L^1$, thì $f(x) = \frac{1}{2\pi} \int \hat f(\omega) \, e^{-i\omega x} \, d\omega$ hầu khắp nơi (@thm:ftr-inversion);
- với $f \in L^2$ ta có $\int |f|^2 \, dx = \frac{1}{2\pi} \int |\hat f|^2 \, d\omega$ (@thm:plch-plancherel).

Có một lý do để chọn dấu như trong $e^{i\omega x}$. Nếu $f(x) = 0$ với $x < 0$, thì $\hat f$ thác triển được thành một hàm chỉnh hình trong nửa mặt phẳng *trên*.
:::

Có hai biến đổi mà ta sẽ gặp lại nhiều lần. Với $\operatorname{Re} a > 0$,
$$ f(x) = \begin{cases} e^{-ax} & (x > 0) \\ 0 & (x < 0) \end{cases} \ \text{ có } \ \hat f(\omega) = \frac{i}{\omega + ia} , \qquad f(x) = e^{-a|x|} \ \text{ có } \ \hat f(\omega) = \frac{2a}{\omega^2 + a^2} . $$ {#eq:whop-two-transforms}

## Toán tử và ký hiệu của nó

Khi cần xét một hàm trên nửa đường thẳng $(0, \infty)$ như một hàm trên cả đường thẳng, ta mở rộng hàm đó bằng 0 ra $\mathbb{R}$.

::: definition def:whop-operator (Toán tử Wiener-Hopf và ký hiệu) {lean="none: Mathlib có tích chập, nhưng không có toán tử thu được khi thu hẹp tích chập lên nửa đường thẳng"}
Cho $k \in L^1(\mathbb{R})$ và $1 \le p \le \infty$. **Toán tử Wiener-Hopf** với nhân $k$ là toán tử trên $L^p(0, \infty)$ xác định bởi
$$ W_\sigma u(x) = u(x) - \int_0^\infty k(x - y) \, u(y) \, dy , \qquad x > 0 . $$ {#eq:whop-operator}
Hàm
$$ \sigma(\omega) = 1 - \hat k(\omega) = 1 - \int_{-\infty}^\infty k(x) \, e^{i\omega x} \, dx $$ {#eq:whop-symbol}
được gọi là **ký hiệu của toán tử Wiener-Hopf**, ở đây là của $W_\sigma$. Phương trình $W_\sigma u = g$ là một *phương trình Wiener-Hopf*.
:::

Tích phân hội tụ với hầu khắp $x$, và $\lVert W_\sigma u \rVert_p \le (1 + \lVert k \rVert_1) \lVert u \rVert_p$ theo bất đẳng thức Young (@prop:lsp-young-convolution). Ký hiệu là một hàm liên tục, và $\sigma(\omega) \to 1$ khi $\omega \to \pm\infty$. Ta đặt $\sigma(\pm\infty) = 1$. Theo @cor:ftr-injective, ký hiệu xác định $k$, nên cách viết $W_\sigma$ không gây nhầm lẫn.

Trên cả đường thẳng, cùng công thức ấy định nghĩa một toán tử trên $L^p(\mathbb{R})$, gọi là *toán tử tích chập*
$$ C_\sigma u = u - k * u . $$ {#eq:whop-convolution-operator}
Toán tử này đơn giản hơn $W_\sigma$ nhiều, vì $\widehat{C_\sigma u} = \sigma \hat u$ với $u \in L^1(\mathbb{R})$. Vậy ta nghiên cứu nó trước.

## Đại số các ký hiệu

Gọi $\mathcal{W}$ là tập các hàm $\alpha + \hat f$ trên $\mathbb{R}$ với $\alpha \in \mathbb{C}$ và $f \in L^1(\mathbb{R})$. Số $\alpha$ là giới hạn tại $\pm\infty$, và sau đó $\hat f$ xác định $f$. Vậy chuẩn
$$ \lVert \alpha + \hat f \rVert = |\alpha| + \lVert f \rVert_1 $$ {#eq:whop-norm}
được định nghĩa đúng đắn. Với chuẩn này, $\mathcal{W}$ là đầy đủ. Tích của hai phần tử thuộc $\mathcal{W}$, vì $\hat f \hat g = \widehat{f * g}$, và chuẩn của tích không vượt quá tích các chuẩn. Vậy $\mathcal{W}$ là một [[banach-algebra|đại số Banach]] giao hoán có đơn vị 1. Như trong @sec:volt-paley-wiener, ta cũng có thể viết đại số này dưới dạng $\mathbb{C}\delta \oplus L^1(\mathbb{R})$. Ngoài ra $|\tau(\omega)| \le \lVert \tau \rVert$ với $\tau \in \mathcal{W}$ và mọi $\omega$.

Với $\tau = \alpha + \hat f$ thuộc $\mathcal{W}$, đặt $C_\tau u = \alpha u + f * u$ trên $L^p(\mathbb{R})$. Theo bất đẳng thức Young và định lý Fubini,
$$ \lVert C_\tau u \rVert_p \le \lVert \tau \rVert \, \lVert u \rVert_p , \qquad C_{\sigma\tau} = C_\sigma C_\tau . $$ {#eq:whop-convolution-product}

Nếu $\sigma \in \mathcal{W}$ có một không điểm, thì $\frac1\sigma$ không phải là hàm bị chặn. Định lý sau nói rằng đây là trở ngại duy nhất đối với việc có nghịch đảo trong $\mathcal{W}$. Với chuỗi Fourier, điều tương tự đúng theo bổ đề Wiener (@thm:gelf-wiener). Chứng minh cần danh sách mọi đặc trưng.

::: lemma lem:whop-characters (Các đặc trưng) {lean="none: Mathlib không có đại số này"}
Các đặc trưng của $\mathcal{W}$ là các ánh xạ $\tau \mapsto \tau(\omega)$ với $\omega \in \mathbb{R}$, và ánh xạ $\alpha + \hat f \mapsto \alpha$, tức là giá trị tại $\pm\infty$.
:::

::: proof
Các ánh xạ này là đặc trưng. Cho $\varphi$ là một đặc trưng bất kỳ. Các phần tử $\alpha + \hat f$ với $f = 0$ trên $(-\infty, 0)$ tạo thành một đại số. Đó là đại số $\mathcal{A}$ của @sec:volt-paley-wiener, và $\varphi$ là một đặc trưng trên đại số này. Theo @lem:volt-characters, có hai khả năng đối với các $f$ như vậy. Hoặc $\varphi(\hat f) = 0$ với mọi $f$, hoặc có một số $z$ với $\operatorname{Re} z \ge 0$ sao cho
$$ \varphi(\hat f) = \int_0^\infty f(x) \, e^{-zx} \, dx \quad \text{với mọi } f . $$
Tương tự, với các $f$ bằng 0 trên $(0, \infty)$, hoặc $\varphi(\hat f) = 0$, hoặc có một số $z'$ với $\operatorname{Re} z' \ge 0$ sao cho $\varphi(\hat f) = \int_{-\infty}^0 f(x) \, e^{z' x} \, dx$.

Bây giờ ta nối hai phía với nhau. Đặt $g(x) = e^{-x}$ với $x > 0$ và $h(x) = e^x$ với $x < 0$, và cho cả hai hàm bằng 0 ở các điểm còn lại. Theo @eq:whop-two-transforms,
$$ \hat g(\omega) \, \hat h(\omega) = \frac{i}{\omega + i} \cdot \frac{-i}{\omega - i} = \frac{1}{\omega^2 + 1} = \tfrac12 \big( \hat g(\omega) + \hat h(\omega) \big) . $$
Vậy các số $G = \varphi(\hat g)$ và $H = \varphi(\hat h)$ thỏa mãn $GH = \frac12 (G + H)$. Nếu một trong hai số bằng 0, thì số kia cũng bằng 0. Nhưng $G$ bằng 0 hoặc bằng $\frac{1}{1 + z} \ne 0$, và $H$ bằng 0 hoặc bằng $\frac{1}{1 + z'} \ne 0$. Vậy $G = H = 0$ ứng với khả năng thứ nhất ở cả hai phía, và khi đó $\varphi(\alpha + \hat f) = \alpha$. Trong trường hợp còn lại, ta chia cho $GH$ và được $2 = \frac1G + \frac1H = 2 + z + z'$. Vì cả hai phần thực đều $\ge 0$, cả hai đều bằng 0, và $z = -i\omega$, $z' = i\omega$ với một số thực $\omega$. Khi đó $\varphi(\hat f) = \int f(x) \, e^{i\omega x} \, dx$ với mọi $f \in L^1(\mathbb{R})$.
:::

::: theorem thm:whop-wiener (Định lý Wiener trên đường thẳng) {lean="none: Mathlib không có đại số này"}
Cho $\alpha \ne 0$ và $f \in L^1(\mathbb{R})$, và giả sử $\sigma = \alpha + \hat f$ không có không điểm trên $\mathbb{R}$. Khi đó có một hàm $r \in L^1(\mathbb{R})$ sao cho
$$ \frac{1}{\sigma(\omega)} = \frac1\alpha + \hat r(\omega) \qquad (\omega \in \mathbb{R}) . $$ {#eq:whop-wiener}
:::

::: proof
Theo @lem:whop-characters, không có đặc trưng nào của $\mathcal{W}$ bằng 0 tại $\sigma$. Vậy $\sigma$ khả nghịch trong $\mathcal{W}$ (@prop:gelf-maximal). Nghịch đảo là một hàm $\beta + \hat r$ với $\sigma \cdot (\beta + \hat r) = 1$, và giới hạn tại $\infty$ cho $\alpha\beta = 1$.
:::

Định lý không cho công thức nào của $r$ và cũng không cho cận nào của $\lVert r \rVert_1$. Với một ký hiệu hữu tỉ, phép phân tích thành phân thức đơn giản cho ta $r$.

::: example ex:whop-whole-line (Cả đường thẳng khi λ = 3/8)
Cho $k(x) = \frac38 e^{-|x|}$. Theo @eq:whop-two-transforms, $\hat k(\omega) = \frac{3/4}{\omega^2 + 1}$, nên
$$ \sigma(\omega) = \frac{\omega^2 + \frac14}{\omega^2 + 1} , \qquad \frac{1}{\sigma(\omega)} = 1 + \frac{\frac34}{\omega^2 + \frac14} , \qquad r(x) = \tfrac34 e^{-|x|/2} . $$
Nghiệm của $u - k * u = g$ trên cả đường thẳng là
$$ u(x) = g(x) + \tfrac34 \int_{-\infty}^\infty e^{-|x-y|/2} \, g(y) \, dy . $$
Với $g = 1$, nghiệm này là $1 + \frac34 \cdot 4 = 4$. Với $g = 1$ trên $(0, \infty)$ và $g = 0$ trên $(-\infty, 0)$, nghiệm là $4 - \frac32 e^{-x/2}$ khi $x > 0$. Đây không phải là nghiệm $4 - 2e^{-x/2}$ trên nửa đường thẳng. Trên cả đường thẳng, hạt có thể đi đến các điểm $x < 0$ rồi quay lại.
:::

## Phương trình trên cả đường thẳng

Điều gì xảy ra tại một không điểm $\omega_0$ của $\sigma$? Sóng $e^{-i\omega_0 x}$ bị chặn, và $C_\sigma$ biến nó thành $\sigma(\omega_0) e^{-i\omega_0 x} = 0$. Với $p < \infty$, sóng này không thuộc $L^p(\mathbb{R})$. Vì vậy ta làm cho nó tắt dần thật chậm.

::: lemma lem:whop-almost-null (Các nghiệm gần đúng của phương trình thuần nhất) {lean="none: dựa trên def:whop-operator"}
Cho $\sigma(\omega_0) = 0$, cho $\varphi \ne 0$ là một hàm liên tục có giá compact, và cho $1 \le p \le \infty$. Với $n \ge 1$, đặt
$$ v_n(x) = n^{-1/p} \, e^{-i\omega_0 x} \, \varphi \big( \tfrac xn \big) , $$
trong đó $n^{-1/\infty} = 1$. Khi đó $\lVert v_n \rVert_p = \lVert \varphi \rVert_p$ với mọi $n$, và $\lVert C_\sigma v_n \rVert_p \to 0$.
:::

::: proof
Phép đổi biến $x = ns$ cho chuẩn. Vì $\int k(y) \, e^{i\omega_0 y} \, dy = 1$, ta có
$$ C_\sigma v_n(x) = n^{-1/p} \, e^{-i\omega_0 x} \int_{-\infty}^\infty k(y) \, e^{i\omega_0 y} \Big( \varphi \big( \tfrac xn \big) - \varphi \big( \tfrac{x - y}{n} \big) \Big) \, dy . $$
Đặt $\tau_h \varphi(s) = \varphi(s - h)$, và cho $w \in L^q(\mathbb{R})$ với $\frac1p + \frac1q = 1$. Theo định lý Tonelli, bất đẳng thức Hölder và cùng phép đổi biến ấy,
$$ \int |C_\sigma v_n| \, |w| \, dx \le \int |k(y)| \, \lVert \varphi - \tau_{y/n} \varphi \rVert_p \, dy \cdot \lVert w \rVert_q . $$
Vậy nhân tử thứ nhất ở vế phải là một cận của $\lVert C_\sigma v_n \rVert_p$ (@prop:refl-holder-norm). Chuẩn dưới dấu tích phân không vượt quá $2 \lVert \varphi \rVert_p$, và với mỗi $y$, chuẩn này tiến tới 0. Với $p < \infty$, đây là @prop:lsp-translation, còn với $p = \infty$, điều này đúng vì $\varphi$ liên tục đều. Định lý hội tụ bị trội cho khẳng định.
:::

::: proposition prop:whop-line (Tính giải được trên cả đường thẳng) {lean="none: dựa trên thm:whop-wiener"}
Cho $1 \le p \le \infty$ và $k \in L^1(\mathbb{R})$.

1. Nếu $\sigma$ không có không điểm, thì $C_\sigma$ là một song ánh từ $L^p(\mathbb{R})$ lên chính nó. Nghịch đảo của toán tử này là $C_{1/\sigma}$, tức là $u = g + r * g$ với hàm $r$ của @eq:whop-wiener.
2. Nếu $\sigma$ có một không điểm, thì $C_\sigma$ không là toàn ánh. Có một hàm $g \in L^p(\mathbb{R})$ sao cho $u - k * u = g$ không có nghiệm trong $L^p(\mathbb{R})$.
:::

::: proof
*Phần 1.* Theo @thm:whop-wiener, $\frac1\sigma \in \mathcal{W}$, và theo @eq:whop-convolution-product, $C_\sigma C_{1/\sigma} = C_{1/\sigma} C_\sigma = I$.

*Phần 2.* Giả sử $C_\sigma$ là toàn ánh. Theo định lý ánh xạ mở (@thm:omap-open-mapping), có một hằng số $c$ sao cho mỗi $g \in L^p(\mathbb{R})$ có dạng $C_\sigma u$ với $\lVert u \rVert_p \le c \lVert g \rVert_p$. Gọi $q$ là số mũ liên hợp, $\frac1p + \frac1q = 1$, và cho $v \in L^q(\mathbb{R})$. Định lý Fubini cho
$$ \int g v \, dx = \int (C_\sigma u) \, v \, dx = \int u \, (C_{\tilde\sigma} v) \, dx , \qquad \tilde\sigma(\omega) = \sigma(-\omega) , $$
vì $\int \int k(x - y) \, u(y) \, v(x) \, dy \, dx = \int u(y) \int k(-(y - x)) \, v(x) \, dx \, dy$, và nhân $k(-x)$ có biến đổi $\hat k(-\omega)$. Vậy $\big| \int g v \, dx \big| \le c \lVert g \rVert_p \lVert C_{\tilde\sigma} v \rVert_q$ với mọi $g$. Theo @prop:refl-holder-norm, từ đó suy ra $\lVert v \rVert_q \le c \lVert C_{\tilde\sigma} v \rVert_q$ với mỗi $v \in L^q(\mathbb{R})$.

Nhưng nếu $\sigma(\omega_0) = 0$, thì $\tilde\sigma(-\omega_0) = 0$. Theo @lem:whop-almost-null, có các hàm $v_n$ có chuẩn cố định trong $L^q$ và $\lVert C_{\tilde\sigma} v_n \rVert_q \to 0$. Đây là một mâu thuẫn.
:::

Vậy trên cả đường thẳng chỉ có một câu hỏi, “$\sigma$ có không điểm hay không?”, và câu trả lời như nhau với mọi $p$. Trên nửa đường thẳng, câu hỏi này vẫn là câu hỏi đầu tiên. @exr:whop-closed-range cho thấy điều gì không còn đúng tại một không điểm. Nhưng nếu $\sigma$ không có không điểm, thì xuất hiện câu hỏi thứ hai, và câu hỏi này cần đến đường cong của $\sigma$.

::: check chk:whop-symbol
1. Cho $c$ là một số thực, và cho $k = c$ trên $(0, 1)$ và $k = 0$ ở các điểm còn lại. Với những $c$ nào thì phương trình trên cả đường thẳng giải được với mỗi $g \in L^p(\mathbb{R})$?
2. Nhân nào có ký hiệu $\frac{\omega - 2i}{\omega + i}$?
3. Cho $\lVert k \rVert_1 < 1$. Chứng minh phần 1 của @prop:whop-line mà không dùng định lý Wiener, và viết $r$ dưới dạng một chuỗi.
:::
