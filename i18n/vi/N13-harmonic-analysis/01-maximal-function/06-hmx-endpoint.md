---
title: "Điểm cuối và hai hàm trọng"
source: content/N13-harmonic-analysis/01-maximal-function/06-hmx-endpoint.md
source_hash: "0218809e"
translator: agent
reviewed_by: ""
---

Với $f \ne 0$ hàm cực đại chỉ giảm như $|x|^{-n}$ ở vô cực, nên nó không bao giờ khả tích trên $\mathbb{R}^n$. Ví dụ sau cho thấy đây không phải là lý do duy nhất.

Cho $f(x) = \frac{1}{x \log^2 x}$ trên $(0, \frac12)$ và $f = 0$ ở chỗ khác. Một nguyên hàm của $f$ là $\frac{1}{|\log x|}$, nên $\lVert f \rVert_1 = \frac{1}{\log 2}$. Theo @exr:ldiff-maximal-log, $Mf(x) \ge \frac{1}{2x \, |\log x|}$ với $0 < x < \frac14$, và tích phân của hàm này trên $(0, \frac14)$ là vô hạn. Vậy $Mf$ không khả tích ở gần $0$, dù $f$ khả tích. Cái còn thiếu là một lôgarit: tích phân của $f \log f$ ở gần $0$ cũng vô hạn.

## Tính khả tích trên một hình cầu

Viết $\log^+ t = \max(\log t, 0)$ với $t > 0$, và $0 \cdot \log^+ 0 = 0$.

::: theorem thm:hmx-llogl ($L \log L$ và hàm cực đại) {lean="none: Mathlib không có hàm cực đại Hardy-Littlewood"}
Cho $f \in L^1(\mathbb{R}^n)$ bằng $0$ ngoài một hình cầu $B$. Khi đó $Mf$ khả tích trên $B$ khi và chỉ khi $|f| \log^+ |f|$ khả tích.
:::

Ở một chiều, ta cộng các cận yếu theo mọi độ cao. Tổng hội tụ vì cận ở độ cao $\alpha$ chỉ cần phần của $f$ lớn hơn $\frac\alpha2$, như trong @eq:hmx-cut-bound. Chiều kia cần cận yếu theo hướng ngược lại. Trên một hình lập phương dừng, trung bình của $|f|$ không quá $2^n \alpha$, và điều này cho
$$ \int_{\{|f| > \alpha\}} |f| \, dx \le 2^n \alpha \, |\{M_d f > \alpha\}| \qquad (f \in L^1(\mathbb{R}^n), \; \alpha > 0) . $$ {#eq:hmx-reverse}
@exr:hmx-llogl-converse chứng minh bất đẳng thức ngược này.

::: proof
*Nếu $|f| \log^+ |f|$ khả tích.* Với độ đo Lebesgue, phép cắt ở $\frac\alpha2$ và hằng số $3^n$ của N6 cho $|\{Mf > \alpha\}| \le \frac{2 \cdot 3^n}{\alpha} \int_{\{|f| > \alpha/2\}} |f| \, dx$. Với các độ cao nhỏ hơn $1$ ta dùng cận $|B|$. Vậy theo @prop:fub-layer-cake và định lý Tonelli
$$ \begin{aligned} \int_B Mf \, dx &\le |B| + \int_1^\infty |\{Mf > \alpha\}| \, d\alpha \le |B| + 2 \cdot 3^n \int |f| \int_{\{1 < \alpha < 2|f|\}} \frac{d\alpha}{\alpha} \, dx \\ &= |B| + 2 \cdot 3^n \int |f| \log^+(2|f|) \, dx . \end{aligned} $$
Vì $\log^+(2t) \le \log 2 + \log^+ t$, tích phân cuối hữu hạn.

*Nếu $Mf$ khả tích trên $B$.* Ta có thể giả sử $B = B_R(0)$. Bất đẳng thức ngược nói về $M_d f$ trên cả $\mathbb{R}^n$, nên trước hết ta chặn $M_d f$ bởi $Mf$, rồi chặn $Mf$ ở ngoài $B$ bởi $Mf$ ở trong $B$.

Một hình lập phương nhị phân $Q \ni x$ cạnh $\ell$ nằm trong hình cầu đóng có tâm $x$ và bán kính $\ell \sqrt n$. Vậy $M_d f \le c Mf$ với $c = \max(1, \omega_n n^{n/2})$.

Với $|x| > 2R$, một hình cầu $B_r(x)$ gặp $B$ có $r > R$, nên $Mf(x) \le \beta_0 := \frac{\lVert f \rVert_1}{\omega_n R^n}$. Với $R < |x| \le 2R$ cho $x^* = R^2 x / |x|^2$, một điểm của $B$. Các điểm $y$ với $|y - x^*| \le |y - x|$ tạo thành một nửa không gian. Nó chứa $B$, vì biên của nó gặp đường thẳng qua $0$ và $x$ ở khoảng cách $\frac12 \big( |x| + \frac{R^2}{|x|} \big) \ge R$ từ $0$, về phía $x$. Vậy $B_r(x) \cap B \subseteq B_r(x^*) \cap B$ với mỗi $r$, và $Mf(x) \le Mf(x^*)$.

Ánh xạ $y \mapsto R^2 y / |y|^2$ đưa các điểm $x^*$ trở lại $x$. Đạo hàm của nó tại $y$ là $\frac{R^2}{|y|^2}$ nhân với một phép phản xạ, nên giá trị tuyệt đối của định thức của nó là $\big( \frac{R}{|y|} \big)^{2n}$. Số này không quá $4^n$, vì $|x^*| \ge \frac R2$. Theo @thm:cvar-change-of-variables, với $\beta \ge \beta_0$
$$ |\{Mf > \beta\}| \le (1 + 4^n) \, |\{x \in B : Mf(x) > \beta\}| . $$ {#eq:hmx-inside-outside}
Mặt cầu $|x| = R$ có độ đo $0$ và không ảnh hưởng gì.

Bây giờ cho $\alpha_0 = \max(1, c\beta_0)$. Theo định lý Tonelli và @eq:hmx-reverse
$$ \begin{aligned} \int |f| \log^+ \frac{|f|}{\alpha_0} \, dx &= \int_{\alpha_0}^\infty \frac1\alpha \int_{\{|f| > \alpha\}} |f| \, dx \, d\alpha \le 2^n \int_{\alpha_0}^\infty |\{M_d f > \alpha\}| \, d\alpha \\ &\le 2^n \int_{\alpha_0}^\infty \Big| \Big\{ Mf > \frac\alpha c \Big\} \Big| \, d\alpha \le 2^n c \, (1 + 4^n) \int_B Mf \, dx . \end{aligned} $$
Ở bước cuối ta đặt $\alpha = c\beta$ và dùng @eq:hmx-inside-outside. Vế phải hữu hạn. Vì $\log^+ t \le \log^+ \frac{t}{\alpha_0} + \log \alpha_0$, hàm $|f| \log^+ |f|$ khả tích.
:::

## Một cận có trọng

Một hàm trọng là một hàm $w \ge 0$ trong $L^1_{\mathrm{loc}}(\mathbb{R}^n)$. Ta viết $w(E) = \int_E w \, dx$. Chương 9 tìm các hàm trọng mà với chúng $M$ bị chặn trên $L^p$ của độ đo $w \, dx$. Nếu cho phép một hàm trọng khác ở vế phải, ta không cần điều kiện nào về $w$.

::: theorem thm:hmx-weighted (Bất đẳng thức Fefferman-Stein) {lean="none: Mathlib không có hàm cực đại Hardy-Littlewood"}
Có một hằng số $C$ chỉ phụ thuộc vào $n$ sao cho với mỗi hàm trọng $w$, mỗi hàm đo được $f$ và mỗi $\alpha > 0$
$$ w(\{Mf > \alpha\}) \le \frac{C}{\alpha} \int |f| \, Mw \, dx , $$ {#eq:hmx-weighted-weak}
và với $1 < p < \infty$
$$ \int (Mf)^p \, w \, dx \le 2^p C p' \int |f|^p \, Mw \, dx . $$ {#eq:hmx-weighted-strong}
:::

::: proof
Nếu $w = 0$ hầu khắp nơi, thì không có gì để chứng minh. Trong trường hợp còn lại, $Mw(x) > 0$ với mỗi $x$. Hàm $Mw$ nửa liên tục dưới, vì nó là cận trên đúng của các hàm liên tục $x \mapsto |B_r|^{-1} \int_{B_r(x)} w$. Vậy nó có một giá trị nhỏ nhất dương trên mỗi tập compact. Ta có thể giả sử vế phải hữu hạn, và khi đó $f$ khả tích trên mỗi tập bị chặn.

*Cận yếu.* Trước hết giả sử $f \in L^1(\mathbb{R}^n)$. Cho $Q_j$ là các hình lập phương dừng của $f$ ở độ cao $\alpha$. Theo @prop:hmx-compare tập $\{M_c f > 4^n \alpha\}$ nằm trong hợp của các hình lập phương $2Q_j$. Cho $y \in Q_j$. Hình lập phương $2Q_j$ nằm trong hình cầu đóng có tâm $y$ và bán kính $\frac32 \sqrt n \, \ell(Q_j)$, nên $w(2Q_j) \le c \, |2Q_j| \, Mw(y)$ với $c = \omega_n \big( \frac{3\sqrt n}{4} \big)^n$.

Trung bình của $|f|$ trên $Q_j$ lớn hơn $\alpha$. Ta viết $w(2Q_j)$ thành một hằng số nhân với $|Q_j|$, thay $|Q_j|$ bằng $\frac1\alpha \int_{Q_j} |f|$, và đưa hằng số vào trong tích phân:
$$ w(2Q_j) = 2^n |Q_j| \, \frac{w(2Q_j)}{|2Q_j|} \le \frac{2^n}{\alpha} \int_{Q_j} |f(y)| \, \frac{w(2Q_j)}{|2Q_j|} \, dy \le \frac{2^n c}{\alpha} \int_{Q_j} |f| \, Mw \, dy . $$
Các $Q_j$ rời nhau, nên $w(\{M_c f > 4^n \alpha\}) \le \frac{2^n c}{\alpha} \int |f| \, Mw \, dx$. Theo @eq:hmx-balls-cubes, $Mf \le \frac{2^n}{\omega_n} M_c f$. Điều này cho @eq:hmx-weighted-weak với $C = \frac{16^n c}{\omega_n} = (12 \sqrt n)^n$.

Với một $f$ tổng quát có vế phải hữu hạn, cho $f_i = |f| \, 1_{B_i(0)}$, là một hàm trong $L^1$. Khi đó $Mf_i$ tăng tới $Mf$, và định lý hội tụ đơn điệu cho cận với $f$.

*Cận mạnh.* Phần 3 của chứng minh @thm:hmx-radon, với phép cắt ở độ cao $\frac\alpha2$, cũng dùng được ở đây. Ta đặt $w \, dx$ thay cho $\mu$ ở vế trái, $Mw \, dx$ ở vế phải, và $C$ thay cho $N_n$. Điều này cho @eq:hmx-weighted-strong.
:::

@fig:hmx-weights cho thấy một hàm trọng và hàm cực đại của nó. Bước từ $w$ sang $Mw$ là cái giá phải trả cho hình lập phương $2Q_j$, vì nó có thể chứa khối lượng của $w$ mà $Q_j$ không chứa.

::: figure fig:hmx-weights {fig=n13-hmx-weights width=0.95}
Hàm trọng $w$ có giá trị $1$ trên $[0, 1]$ và $2$ trên $[2, 2.5]$, được tô, và $Mw$. Trong khoảng trống tại $x = 1.75$ hàm trọng là $0$ và $Mw$ là $\frac{2}{3}$. Khoảng có tâm $x$ và bán kính $\frac34$ cho trung bình này.
:::

Nếu $Mw \le C_1 w$ hầu khắp nơi, thì @thm:hmx-weighted cho các cận với cùng một hàm trọng ở cả hai vế. Những hàm trọng như vậy tạo thành lớp $A_1$ của Chương 9.

::: check chk:hmx-endpoint
1. Hàm $M(|x|^{-1/2} 1_{[-1, 1]})$ có khả tích trên $[-1, 1]$ không? Dùng @thm:hmx-llogl.
2. Tìm $Mw$ với $w = 1$. Khi đó @thm:hmx-weighted nói gì?
3. Trong chứng minh của @thm:hmx-weighted, tính chất nào của các hình lập phương dừng làm cho tổng theo $j$ thực hiện được? Vì sao biết $w(Q_j)$ là không đủ?
:::
