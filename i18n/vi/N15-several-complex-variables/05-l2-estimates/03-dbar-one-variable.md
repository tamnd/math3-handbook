---
title: "Trường hợp một biến"
source: content/N15-several-complex-variables/05-l2-estimates/03-dbar-one-variable.md
source_hash: "b2d93e90"
translator: agent
reviewed_by: ""
---

Trong mặt phẳng, các hàm thử là đủ, và không nảy sinh câu hỏi nào về miền xác định của các toán tử. Kết quả trả lời câu hỏi thứ nhất của @sec:dbar-opening.

Cho $D \subseteq \mathbb{C}$ là một tập mở và $\varphi \in C^\infty(D)$ là một hàm thực. Trong trường hợp một biến ta viết $\partial = \frac{\partial}{\partial z}$ và $\bar\partial = \frac{\partial}{\partial \bar z}$, và $\varphi_{z \bar z} = \partial \bar\partial \varphi$, tức là $\frac14 \Delta \varphi$. Tích trong với trọng là
$$ (g, f)_\varphi = \int_D \bar g \, f \, e^{-\varphi} \, d\lambda . $$

## Một đồng nhất thức

Với một hàm $\alpha$ thuộc lớp $C^1$, đặt
$$ \delta \alpha = e^{\varphi} \, \partial (e^{-\varphi} \alpha) = \partial \alpha - (\partial \varphi) \, \alpha . $$ {#eq:dbar-delta-one}
Cho $v$ và $\alpha$ là hai hàm thuộc lớp $C^1$ trên $D$, một trong hai hàm có giá compact. Tích phân của $\bar\partial(\bar\alpha \, v \, e^{-\varphi})$ bằng 0, và $\bar\partial(\bar\alpha \, e^{-\varphi})$ là liên hợp phức của $\partial(\alpha e^{-\varphi}) = e^{-\varphi} \delta \alpha$. Vậy
$$ (\alpha, \bar\partial v)_\varphi = - (\delta \alpha, v)_\varphi . $$ {#eq:dbar-parts-one}
Với $\varphi = \lvert z \rvert^2$, ta có $- \delta \alpha = \bar z \alpha - \partial \alpha$. Với $\alpha = 1$ và $v = \bar z$, là các hàm mà tích với trọng giảm đủ nhanh, cả hai vế của @eq:dbar-parts-one đều bằng $\pi$: vế trái là $\int e^{-\lvert z \rvert^2}$, và vế phải là $\int \lvert z \rvert^2 e^{-\lvert z \rvert^2}$.

Các toán tử $\delta$ và $\bar\partial$ không giao hoán. Với $\alpha \in C^2(D)$, quy tắc đạo hàm của tích cho ta
$$ \delta \bar\partial \alpha - \bar\partial \delta \alpha = - (\partial \varphi) \, \bar\partial \alpha + \bar\partial \big( (\partial \varphi) \, \alpha \big) = \varphi_{z \bar z} \, \alpha . $$ {#eq:dbar-commutator-one}

::: lemma lem:dbar-identity-one (Đồng nhất thức trong trường hợp một biến) {lean="none: thư viện không có bổ đề này"}
Với mọi $\alpha \in C^2(D)$ có giá compact, ta có
$$ \int_D \lvert \delta \alpha \rvert^2 e^{-\varphi} \, d\lambda = \int_D \lvert \bar\partial \alpha \rvert^2 e^{-\varphi} \, d\lambda + \int_D \varphi_{z \bar z} \, \lvert \alpha \rvert^2 e^{-\varphi} \, d\lambda . $$ {#eq:dbar-identity-one}
:::

::: proof
Theo @eq:dbar-parts-one với $v = \delta \alpha$, rồi theo @eq:dbar-commutator-one, vế trái bằng
$$ (\delta \alpha, \delta \alpha)_\varphi = - (\alpha, \bar\partial \delta \alpha)_\varphi = - (\alpha, \delta \bar\partial \alpha)_\varphi + (\alpha, \varphi_{z \bar z} \, \alpha)_\varphi . $$
Lấy liên hợp phức của @eq:dbar-parts-one, với $\bar\partial \alpha$ thay cho $\alpha$ và với $v = \alpha$, ta được $(\bar\partial \alpha, \bar\partial \alpha)_\varphi = - (\alpha, \delta \bar\partial \alpha)_\varphi$.
:::

Nếu $\varphi_{z \bar z} > 0$ thì cả hai số hạng ở vế phải đều $\ge 0$.

## Định lý

Cho $f$ là một hàm đo được trên $D$ và khả tích trên các tập compact. Ta nói rằng một hàm $u \in L^1_{\mathrm{loc}}(D)$ giải phương trình $\bar\partial u = f$ nếu đẳng thức này đúng đối với các phân bố (@def:lcvx-derivative), tức là
$$ - \int_D u \, \bar\partial \beta \, d\lambda = \int_D f \, \beta \, d\lambda \qquad \text{với mọi } \beta \in C^\infty_c(D) . $$ {#eq:dbar-weak-one}
Với $u \in C^1(D)$, đây chính là nghĩa cũ, nhờ tích phân từng phần.

::: theorem thm:dbar-one-variable (Đánh giá có trọng trong mặt phẳng) {lean="none: thư viện không có định lý này"}
Cho $D \subseteq \mathbb{C}$ là một tập mở, và cho $\varphi \in C^\infty(D)$ là một hàm thực thỏa mãn $\varphi_{z \bar z} > 0$ trên $D$. Cho $f$ là một hàm đo được trên $D$ thỏa mãn
$$ N^2 = \int_D \frac{\lvert f \rvert^2}{\varphi_{z \bar z}} \, e^{-\varphi} \, d\lambda < \infty . $$
Khi đó tồn tại một hàm đo được $u$ trên $D$ sao cho $\bar\partial u = f$ theo nghĩa phân bố và
$$ \int_D \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le \int_D \frac{\lvert f \rvert^2}{\varphi_{z \bar z}} \, e^{-\varphi} \, d\lambda . $$ {#eq:dbar-one-bound}
:::

::: proof
Trên một tập compact $K \subset D$, hàm $e^{-\varphi} / \varphi_{z \bar z}$ có giá trị nhỏ nhất dương. Vậy $f \in L^2(K)$, và $f$ khả tích trên $K$ theo bất đẳng thức Cauchy-Schwarz. Tương tự, mỗi hàm $u$ có vế trái của @eq:dbar-one-bound hữu hạn đều khả tích trên các tập compact.

*Bất đẳng thức đối ngẫu.* Với $\alpha \in C^\infty_c(D)$, bất đẳng thức Cauchy-Schwarz và @lem:dbar-identity-one cho ta
$$ \lvert (f, \alpha)_\varphi \rvert^2 = \left\lvert \int_D \frac{\bar f}{\sqrt{\varphi_{z \bar z}}} \, \sqrt{\varphi_{z \bar z}} \, \alpha \, e^{-\varphi} \, d\lambda \right\rvert^2 \le N^2 \int_D \varphi_{z \bar z} \, \lvert \alpha \rvert^2 e^{-\varphi} \, d\lambda \le N^2 \, \lVert \delta \alpha \rVert_\varphi^2 . $$

*Phiếm hàm.* Gọi $V$ là không gian tất cả các hàm $- \delta \alpha$ với $\alpha \in C^\infty_c(D)$, trong không gian Hilbert $H$ (@thm:lsp-riesz-fischer) gồm các hàm đo được $u$ thỏa mãn $\int \lvert u \rvert^2 e^{-\varphi} d\lambda < \infty$. Theo bất đẳng thức đối ngẫu, công thức $\ell(- \delta \alpha) = (f, \alpha)_\varphi$ xác định đúng đắn một phiếm hàm tuyến tính trên $V$ thỏa mãn $\lvert \ell(h) \rvert \le N \, \lVert h \rVert_\varphi$. Phiếm hàm này mở rộng được lên bao đóng của $V$. Theo @thm:hilb-riesz-frechet, tồn tại $u \in H$ sao cho $\lVert u \rVert_\varphi \le N$ và $(u, - \delta \alpha)_\varphi = (f, \alpha)_\varphi$ với mọi $\alpha$.

*Phương trình.* Cho trước $\beta \in C^\infty_c(D)$. Ta đặt $\alpha = \bar\beta \, e^{\varphi}$. Khi đó $\bar\alpha \, e^{-\varphi} = \beta$, và liên hợp phức của $e^{-\varphi} \delta \alpha = \partial \bar\beta$ là $\bar\partial \beta$. Liên hợp phức của đẳng thức cuối cùng ở trên là $(- \delta \alpha, u)_\varphi = (\alpha, f)_\varphi$, và đây chính là @eq:dbar-weak-one.
:::

Ví dụ trong @sec:dbar-opening cho thấy rằng trong @eq:dbar-one-bound không thể có một hằng số nào nhỏ hơn 1. Với $D = \mathbb{C}$, $\varphi = \lvert z \rvert^2$ và $f = 1$, vế phải bằng $\pi$. Theo @lem:dbar-weyl ở dưới, mỗi nghiệm có dạng $\bar z + h$ với $h$ là hàm nguyên, và theo @eq:dbar-pythagoras, bình phương chuẩn của nghiệm đó không nhỏ hơn $\pi$.

::: example ex:dbar-powers (Một vế phải thứ hai)
Cho $f = \bar z$ trên $\mathbb{C}$ với $\varphi = \lvert z \rvert^2$. Vế phải của @eq:dbar-one-bound bằng $\pi$, như trong @eq:dbar-pi-pi. Hàm $u = \frac12 \bar z^2$ giải phương trình, và
$$ \int_{\mathbb{C}} \tfrac14 \lvert z \rvert^4 e^{-\lvert z \rvert^2} \, d\lambda = \frac{2\pi}{4} \int_0^\infty r^5 e^{-r^2} \, dr = \frac{2\pi}{4} \cdot 1 = \frac{\pi}{2} . $$
Hàm $u$ này trực giao với các hàm nguyên, vì $z^2 h(z)$ có trung bình bằng 0 trên các đường tròn. Vậy đó là nghiệm có chuẩn nhỏ nhất, và đánh giá không chặt trong trường hợp này.
:::

::: example ex:dbar-disc (Trọng tốt nhất cho đĩa)
Bây giờ cho $D = \Delta$ và $f = 1$, và ta tìm một nghiệm mà tích phân $\int_\Delta \lvert u \rvert^2 d\lambda$, không có trọng, là nhỏ. Định lý cần một trọng thỏa mãn $\varphi_{z \bar z} > 0$. Ta lấy $\varphi = t \lvert z \rvert^2$ và dùng $e^{-t} \le e^{-\varphi} \le 1$ trên $\Delta$:
$$ \int_\Delta \lvert u \rvert^2 \, d\lambda \le e^t \int_\Delta \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le e^t \int_\Delta \frac{e^{-t \lvert z \rvert^2}}{t} \, d\lambda = \frac{(e^t - 1) \, \pi}{t^2} . $$ {#eq:dbar-disc-bound}
@fig:dbar-constant cho thấy vế phải. Giá trị nhỏ nhất là $4.851$, đạt tại $t = 1.594$. Nghiệm có chuẩn nhỏ nhất vẫn là $\bar z$, với tích phân $\frac{\pi}{2} = 1.571$. Cận lớn gấp khoảng 3 lần giá trị này. Với mỗi $f$, cách chọn $t = 1$ cho ta $\int_\Delta \lvert u \rvert^2 d\lambda \le e \int_\Delta \lvert f \rvert^2 d\lambda$.
:::

::: figure fig:dbar-constant {fig=n15-dbar-constant width=0.7}
Cận $(e^t - 1) \pi / t^2$ của @eq:dbar-disc-bound như một hàm của $t$, với giá trị nhỏ nhất tại $t = 1.594$, và đường thẳng ở độ cao $\frac{\pi}{2}$ của nghiệm có chuẩn nhỏ nhất.
:::

## Những gì thay đổi trong trường hợp nhiều biến

Tập $D$ ở trên là một tập mở bất kỳ. Với $n \ge 2$, một định lý có dạng này là sai. Theo @prop:hart-punctured, có những miền mà trên đó một dạng trơn $f$ thỏa mãn $\bar\partial f = 0$, nhưng $\bar\partial u = f$ không có nghiệm. (Xem @ex:dbar-shell.)

Chứng minh không còn đúng ở chỗ dùng đồng nhất thức. Đối với một dạng $\alpha$ kiểu $(0, 1)$ của nhiều biến, vế phải của đồng nhất thức có thêm số hạng $- \int \lvert \bar\partial \alpha \rvert^2 e^{-\varphi}$ mang dấu bất lợi (@prop:dbar-identity). Số hạng này bằng 0 chỉ khi $\bar\partial \alpha = 0$. Vì vậy ta phải chiếu các dạng thử lên hạt nhân của $\bar\partial$, như trong @lem:dbar-functional. Hình chiếu không nhất thiết có giá compact. Vì lý do này ta cần các toán tử với miền xác định chính xác của chúng.

::: check chk:dbar-one-variable
1. Tính $\delta \alpha$ với $\varphi = \lvert z \rvert^2$ và $\alpha = \bar z$, và kiểm tra @eq:dbar-commutator-one cho hàm $\alpha$ này.
2. Chứng minh của @thm:dbar-one-variable dùng giả thiết $\varphi_{z \bar z} > 0$ ở chỗ nào?
3. Cho $f = 1$ trên đĩa bán kính $R$. Giá trị nhỏ nhất của cận trong @ex:dbar-disc thay đổi thế nào?
:::
